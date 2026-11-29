from django.urls import path
from . import views

urlpatterns = [
    # Mandatory Connected Content Pages
    path('', views.home, name='home'),
    path('services/', views.services_list, name='services'),
    path('services/<slug:slug>/', views.ride_detail, name='ride_detail'),
    path('about/', views.about, name='about'),
    path('book/', views.book_ride, name='book_ride'),

    # Authentication Pages
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
]
