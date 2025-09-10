from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User

@admin.register(User)
class UserAdmin(BaseUserAdmin):
    # Add Role, Region, Phone, and Address fields in the form
    fieldsets = BaseUserAdmin.fieldsets + (
        ('Role & Region', {'fields': ('role','region')}),
        ('Contact Info', {'fields': ('phone_number', 'address')}),
    )
    
    # Show in admin list view
    list_display = ('username','email','role','region','phone_number','address','is_staff','is_superuser',)
    list_filter = ('role','is_staff','is_superuser')
