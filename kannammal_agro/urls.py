
from django.contrib import admin
from django.urls import path, include
from django.views.generic import TemplateView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls')),
    path('farmers/', include('farmers.urls')),
    path('buyers/', include('buyers.urls')),
    path('managers/', include('managers.urls')),
    path('products/', include('products.urls')),
    path('', TemplateView.as_view(template_name='home.html'), name='home'),
]
