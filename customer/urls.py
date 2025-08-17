from django.urls import path
from . import views

urlpatterns = [
    path('order/', views.place_order),
    
]

# --- customer/admin.py ---
from django.contrib import admin
from .models import Customer, Order, OrderItem

admin.site.register(Customer)
admin.site.register(Order)
admin.site.register(OrderItem)