# food_express/restaurant/views.py

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from .forms import RegisterForm, RestaurantForm, MenuItemForm, OrderForm
from .models import Restaurant, MenuItem, Order
from django.http import HttpResponse
from django.shortcuts import redirect
from django.contrib import messages
from .models import Order, MenuItem


# View for the home page
def home(request):
    restaurants = Restaurant.objects.all()
    return render(request, 'home.html', {'restaurants': restaurants})
    
# View for user registration
def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = RegisterForm()
    return render(request, 'register.html', {'form': form})
    
# View for user login
def login_view(request):
    if request.method == 'POST':
        # The authenticate() function validates the user credentials
        user = authenticate(username=request.POST.get('username'), password=request.POST.get('password'))
        if user is not None:
            # If the user is found, log them in
            login(request, user)
            return redirect('home')
        else:
            # If authentication fails, display an error message
            # For a real application, you might want to render a form with errors
            return render(request, 'login.html', {'error_message': 'Invalid username or password.'})
    else:
        # For GET request, display the empty login form
        return render(request, 'login.html')
def logout_view(request):
    """
    Log out the current user and redirect to the home page.
    """
    logout(request)
    return redirect('list_restaurants') 
# View for adding a new restaurant (login required)
@login_required
def add_restaurant(request):
    if request.method == 'POST':
        form = RestaurantForm(request.POST)
        if form.is_valid():
            restaurant = form.save(commit=False)
            restaurant.owner = request.user 
            restaurant.save()
            return redirect('home')
    else:
        form = RestaurantForm()
    return render(request, 'add_restaurant.html', {'form': form})

# View to display a restaurant's menu
def restaurant_menu(request, restaurant_id):
    restaurant = get_object_or_404(Restaurant, pk=restaurant_id)
    menu_items = MenuItem.objects.filter(restaurant=restaurant)
    return render(request, 'restaurant_menu.html', {'restaurant': restaurant, 'menu_items': menu_items})

# View to add a new menu item
@login_required
def add_menu_item(request, restaurant_id):
    restaurant = get_object_or_404(Restaurant, pk=restaurant_id)
    if request.method == 'POST':
        form = MenuItemForm(request.POST)
        if form.is_valid():
            menu_item = form.save(commit=False)
            menu_item.restaurant = restaurant
            menu_item.save()
            return redirect('restaurant_menu', restaurant_id=restaurant.id)
    else:
        form = MenuItemForm()
    return render(request, 'add_menu_item.html', {'form': form, 'restaurant': restaurant})
    
# View to place an order

def place_order(request, item_id):
    if request.method == 'POST':
        menu_item = get_object_or_404(MenuItem, pk=item_id)

        # Create the order object
        order = Order.objects.create(
            user=request.user,   # Make sure your Order model has a 'user' ForeignKey
            menu_item=menu_item  # Make sure your Order model has a 'menu_item' ForeignKey
        )
        
        # Redirect to bill generation view with the order's ID
        return redirect('generate_bill', order_id=order.id)
    
    # For GET requests or others
    return redirect('home')

@login_required
def order_bill(request, order_id):
    order = get_object_or_404(Order, pk=order_id)
    return render(request, 'bill.html', {'order': order})

# View to download the bill
@login_required
def download_bill(request, order_id):
    return HttpResponse("Download bill logic here.")
def restaurant_list(request):
    """
    Renders a list of all restaurants.
    """
    restaurants = Restaurant.objects.all()
    return render(request, 'restaurant_list.html', {'restaurants': restaurants})
from django.shortcuts import render, get_object_or_404
from .models import Order

def generate_bill(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    
    # Calculate the total amount
    subtotal = order.menu_item.price  # Assuming a single item per order
    tax_rate = 0.08  # 8% tax
    tax_amount = subtotal * tax_rate
    delivery_fee = 2.50
    total_amount = subtotal + tax_amount + delivery_fee
    
    context = {
        'order': order,
        'subtotal': subtotal,
        'tax_amount': tax_amount,
        'delivery_fee': delivery_fee,
        'total_amount': total_amount,
    }
    return render(request, 'bill.html', context)