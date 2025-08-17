from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from .models import Customer, Order, OrderItem
from restaurant.models import MenuItem
from django.contrib.auth.models import User

@csrf_exempt
def place_order(request):
    if request.method == "POST":
        data = json.loads(request.body)
        user = User.objects.get(username=data['username'])
        customer = Customer.objects.get(user=user)

        order = Order.objects.create(customer=customer)

        for item in data['items']:
            menu_item = MenuItem.objects.get(id=item['menu_item_id'])
            OrderItem.objects.create(order=order, menu_item=menu_item, quantity=item['quantity'])

        return JsonResponse({"message": "Order placed successfully!"})