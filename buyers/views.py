from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Min
from django.http import HttpResponse
from .forms import SubmissionForm
from .models import ProductSubmission, Approval
from accounts.models import User
import csv
from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import render, redirect, get_object_or_404
from .models import ProductSubmission, Approval
from .forms import SubmissionForm

# Role decorator
def role_required(role_name):
    def check(user):
        return getattr(user, f'is_{role_name.lower()}')() or user.is_superuser
    return user_passes_test(check, login_url='/accounts/login/')

# Farmer views
@login_required
@role_required('FARMER')
def submit_price(request):
    if request.method == 'POST':
        form = SubmissionForm(request.POST)
        if form.is_valid():
            sub = form.save(commit=False)
            sub.farmer = request.user
            if not sub.location:
                sub.location = request.user.region or 'Unknown'
            sub.save()
            return redirect('farmer_submissions')
    else:
        form = SubmissionForm()
    return render(request, 'farmers/submit.html', {'form': form})

@login_required
@role_required('FARMER')
def farmer_submissions(request):
    qs = ProductSubmission.objects.filter(farmer=request.user).order_by('-created_at')
    return render(request, 'farmers/my_submissions.html', {'submissions': qs})

# Buyer Head views
@login_required
@role_required('BUYER_HEAD')
def head_dashboard(request):
    # Compute min price per (subcategory, location)
    mins = ProductSubmission.objects.values('subcategory_id','location').annotate(min_price=Min('price_per_unit'))
    min_map = {(m['subcategory_id'], m['location']): m['min_price'] for m in mins}

    # Fetch all submissions
    submissions = ProductSubmission.objects.select_related('subcategory','farmer').order_by(
        'subcategory__category__name','subcategory__name','location','price_per_unit'
    )

    # Fetch active approvals
    approvals_qs = Approval.objects.filter(is_active=True)
    approvals = {a.submission_id: True for a in approvals_qs}

    # Add extra attributes to each submission
    for s in submissions:
        key = (s.subcategory.id, s.location)
        s.min_price = min_map.get(key)
        s.approved = approvals.get(s.id, False)

    return render(request, 'buyers/head_dashboard.html', {'submissions': submissions})

@login_required
@role_required('BUYER_HEAD')
def head_bulk_approve(request):
    if request.method == 'POST':
        approved_ids = request.POST.getlist('approved_ids')

        # First, deactivate all existing approvals
        Approval.objects.filter(is_active=True).update(is_active=False)

        # Approve the selected submissions
        for sub_id in approved_ids:
            sub = ProductSubmission.objects.get(id=sub_id)
            Approval.objects.update_or_create(
                submission=sub,
                defaults={
                    'approved_by': request.user,
                    'is_active': True
                }
            )

    return redirect('buyers:buyer_head_dashboard')

@login_required
@role_required('BUYER_HEAD')
def approve_submission(request, pk):
    sub = get_object_or_404(ProductSubmission, pk=pk)
    # Deactivate previous approvals for same (subcategory, location)
    Approval.objects.filter(submission__subcategory=sub.subcategory, submission__location=sub.location, is_active=True).update(is_active=False)
    # Approve this one
    Approval.objects.update_or_create(submission=sub, defaults={'approved_by': request.user, 'is_active': True})
    return redirect('buyers:head_dashboard')

# Buyer view
@login_required
@role_required('BUYER')
def buyer_dashboard(request):
    active = Approval.objects.filter(is_active=True).select_related('submission__subcategory','submission__farmer')
    return render(request, 'buyers/buyer_dashboard.html', {'approvals': active})

# CSV export
@login_required
@user_passes_test(lambda u: u.is_manager() or u.is_admin() or u.is_superuser)
def export_approved_csv(request):
    resp = HttpResponse(content_type='text/csv')
    resp['Content-Disposition'] = 'attachment; filename=approved_prices.csv'
    writer = csv.writer(resp)
    writer.writerow(['Category','SubCategory','Price','Quantity','Location','Farmer','Approved By','Approved At'])
    for a in Approval.objects.filter(is_active=True).select_related('submission__subcategory','approved_by','submission__farmer'):
        s = a.submission
        writer.writerow([s.subcategory.category.name, s.subcategory.name, s.price_per_unit, s.quantity_available, s.location, s.farmer.username, getattr(a.approved_by,'username', ''), a.approved_at])
    return resp

@login_required
@user_passes_test(lambda u: u.is_manager() or u.is_admin() or u.is_buyer() or u.is_superuser)
def farmer_detail(request, pk):
    farmer = get_object_or_404(User, pk=pk, role=User.Roles.FARMER)
    submissions = ProductSubmission.objects.filter(farmer=farmer).order_by('-created_at')
    return render(request, 'farmers/farmer_detail.html', {
        'farmer': farmer,
        'submissions': submissions
    })
