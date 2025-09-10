
from django.contrib.auth.decorators import login_required, user_passes_test
from django.db.models import Count, Avg, Min, Max
from django.shortcuts import render
from buyers.models import ProductSubmission, Approval

def manager_only(user): 
    return user.is_manager() or user.is_admin() or user.is_superuser

@login_required
@user_passes_test(manager_only, login_url='/accounts/login/')
def reports(request):
    # Participation by region
    region_participation = ProductSubmission.objects.values('location').annotate(total=Count('id'), farmers=Count('farmer', distinct=True)).order_by('-total')
    # Approved prices by subcategory
    approved = Approval.objects.filter(is_active=True).select_related('submission__subcategory')
    approved_stats = ProductSubmission.objects.values('subcategory__name').annotate(
        min_price=Min('price_per_unit'),
        max_price=Max('price_per_unit'),
        avg_price=Avg('price_per_unit'),
        total=Count('id')
    ).order_by('subcategory__name')
    # Comparison submitted vs approved (counts)
    approved_set = set(a.submission_id for a in approved)
    submitted_total = ProductSubmission.objects.count()
    data = {
        'region_participation': list(region_participation),
        'approved_count': len(approved_set),
        'submitted_total': submitted_total,
        'approved_stats': list(approved_stats),
    }
    return render(request, 'managers/reports.html', data)
