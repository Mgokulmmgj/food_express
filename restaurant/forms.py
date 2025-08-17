# restaurant/forms.py
from django import forms
from django.contrib.auth.models import User
from .models import Restaurant, MenuItem, Order

class RegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ['username', 'email', 'password']

class RestaurantForm(forms.ModelForm):
    class Meta:
        model = Restaurant
        fields = ['name', 'address']

class MenuItemForm(forms.ModelForm):
    class Meta:
        model = MenuItem
        fields = ['name', 'price', 'description']

class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['quantity']
