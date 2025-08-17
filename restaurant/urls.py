# food_express/restaurant/urls.py

from django.urls import path
from django.contrib.auth import views as auth_views # Import Django's built-in auth views
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register_view, name='register'),
    path('add_restaurant/', views.add_restaurant, name='add_restaurant'),
    path('restaurant/<int:restaurant_id>/menu/', views.restaurant_menu, name='restaurant_menu'),
    path('restaurant/<int:restaurant_id>/add_menu_item/', views.add_menu_item, name='add_menu_item'),
    path('order/<int:item_id>/place/', views.place_order, name='place_order'), 
    path('order/<int:order_id>/bill/', views.order_bill, name='order_bill'),
    path('order/<int:order_id>/download/', views.download_bill, name='download_bill'),
    path('restaurant/', views.restaurant_list, name='restaurant_list'),
    path('bill/<int:order_id>/', views.generate_bill, name='generate_bill'),
    # NEW: Paths for login and logout using Django's built-in views
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
     path('logout/', views.logout_view, name='logout'),
]