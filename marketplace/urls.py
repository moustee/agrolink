from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('listings/<int:pk>/', views.listing_detail, name='listing_detail'),
    path('listings/<int:listing_pk>/order/', views.place_order, name='place_order'),
    path('farmer/dashboard/', views.farmer_dashboard, name='farmer_dashboard'),
]
