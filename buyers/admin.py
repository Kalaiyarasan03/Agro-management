
from django.contrib import admin
from .models import ProductSubmission, Approval

@admin.register(ProductSubmission)
class ProductSubmissionAdmin(admin.ModelAdmin):
    list_display = ('subcategory','category','price_per_unit','quantity_available','location','farmer','created_at')
    list_filter = ('category','subcategory','location')
    search_fields = ('subcategory__name','location','farmer__username')

@admin.register(Approval)
class ApprovalAdmin(admin.ModelAdmin):
    list_display = ('submission','approved_by','is_active','approved_at')
    list_filter = ('is_active','submission__subcategory','submission__location')
