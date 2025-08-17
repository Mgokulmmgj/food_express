from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views

urlpatterns = [
    # Admin site URL
    path('admin/', admin.site.urls),
    
    # Login and Logout URLs using Django's built-in views
    path('login/', auth_views.LoginView.as_view(template_name='restaurant/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),

    # Include all URLs from your 'restaurant' app
    path('', include('restaurant.urls')),
]