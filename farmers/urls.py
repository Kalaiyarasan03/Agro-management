
from django.urls import path
from buyers import views as bviews

urlpatterns = [
    path('submit/', bviews.submit_price, name='submit_price'),
    path('my/', bviews.farmer_submissions, name='farmer_submissions'),
    
]
