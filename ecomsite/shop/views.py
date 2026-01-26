from urllib import request
from django.shortcuts import render
from .models import Products, Order
from django.core.paginator import Paginator

def index(request):
    product_objects = Products.objects.all()
    item_name = request.GET.get('item_name')
    if item_name !='' and item_name is not None:
        product_objects = product_objects.filter(title__icontains=item_name)

# Pagination
    paginator = Paginator(product_objects, 4)
    page = request.GET.get('page') 
    product_objects = paginator.get_page(page)

    return render(request, 'shop/index.html', {
        'product_objects': product_objects
        })

def detail(request, id):
    product_object = Products.objects.get(id=id)
    return render(request, 'shop/detail.html', {
        'product_object': product_object
    })
import json
from decimal import Decimal
from django.shortcuts import render
from .models import Order

def checkout(request):
    if request.method == 'POST':
        items = request.POST.get('items', '{}')  # JSON string of cart items
        name = request.POST.get('name', '')
        email = request.POST.get('email', '')
        address = request.POST.get('address', '')
        address2 = request.POST.get('address2', '')
        city = request.POST.get('city', '')
        state = request.POST.get('state', '')
        zip_code = request.POST.get('zip_code', '')

        # Parse cart items JSON string into dictionary
        cart = json.loads(items)

        # Calculate total price from cart items
        total_price = Decimal('0.00')
        for key, value in cart.items():
            quantity = value[0]
            price = Decimal(str(value[2]))  # convert price to Decimal
            total_price += quantity * price

        # Create Order and save with total
        order = Order(
            items=items,
            name=name,
            email=email,
            address=address,
            address2=address2,
            city=city,
            state=state,
            zip_code=zip_code,
            total=str(total_price)  # save total as string, or change model to DecimalField
        )
        order.save()

    return render(request, 'shop/checkout.html')
