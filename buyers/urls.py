from django.urls import path
from . import views

app_name = 'buyers'

urlpatterns = [
    # Farmer
    path('submit/', views.submit_price, name='submit_price'),
    path('my/', views.farmer_submissions, name='farmer_submissions'),

    # Buyer Head
    path('head/dashboard/', views.head_dashboard, name='buyer_head_dashboard'),
    path('head/approve/<int:pk>/', views.approve_submission, name='approve_submission'),
    path('head/bulk-approve/', views.head_bulk_approve, name='head_bulk_approve'),

    # Buyer
    path('dashboard/', views.buyer_dashboard, name='buyer_dashboard'),

    # Export CSV
    path('export/approved.csv', views.export_approved_csv, name='export_approved_csv'),
    path('farmers/<int:pk>/', views.farmer_detail, name='farmer_detail'),
    
]
