from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from .models import Product,Basket, BasketItem
from django.contrib.auth.models import User

# access control: check if user is staff
def is_staff(user):
    return user.is_staff

# product list view
@login_required
def product_list(request):
    products = Product.objects.all()
    return render(request, 'store/product_list.html', {'products': products})

# add product view (staff only)
@login_required
@user_passes_test(is_staff)
def add_product(request):
    if request.method == 'POST':
        # id, name, price from form
        product_id = request.POST.get('product_id')
        name = request.POST.get('name')
        price = request.POST.get('price')
        
        Product.objects.create(product_id=product_id, name=name, price=price)
        return redirect('product_list')
    return render(request, 'store/add_product.html')

# update product view (staff only)
@login_required
@user_passes_test(is_staff)
def update_product(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        product.name = request.POST.get('name')
        product.price = request.POST.get('price')
        product.save()
        return redirect('product_list')
    return render(request, 'store/update_product.html', {'product': product})

@login_required
def add_to_basket(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    
    # get or create a pending basket for the user
    basket, created = Basket.objects.get_or_create(
        customer=request.user, 
        status='Pending'
    )
    
    # add product to basket items
    item, item_created = BasketItem.objects.get_or_create(
        basket=basket, 
        product=product
    )
    
    if not item_created:
        item.quantity += 1 # increase quantity if already in basket
        item.save()
        
    return redirect('view_basket')

# show basket contents
@login_required
def view_basket(request):
    # get the user's pending basket
    basket = Basket.objects.filter(customer=request.user, status='Pending').first()
    return render(request, 'store/view_basket.html', {'basket': basket})

@login_required
@user_passes_test(is_staff)
def manage_baskets(request):
    # get all baskets for staff to manage
    baskets = Basket.objects.all().order_by('-created_at')
    return render(request, 'store/manage_baskets.html', {'baskets': baskets})

@login_required
def my_orders(request):
    # get the baskets for the user
    orders = Basket.objects.filter(customer=request.user).order_by('-created_at')
    return render(request, 'store/my_orders.html', {'orders': orders})


@login_required
@user_passes_test(is_staff)  # staff only
def customer_list(request):
    # get all non-staff users (customers)
    customers = User.objects.filter(is_staff=False).order_by('username')
    return render(request, 'store/customer_list.html', {'customers': customers})

@login_required
@user_passes_test(is_staff) 
def customer_history(request, user_id):
    # get the customer by user_id otherwise 404
    customer = get_object_or_404(User, id=user_id)
    # get all baskets for that customer
    baskets = Basket.objects.filter(customer=customer).order_by('-created_at')
    
    return render(request, 'store/customer_history.html', {
        'customer': customer,
        'baskets': baskets
    })

@login_required
@user_passes_test(is_staff)
def change_basket_status(request, basket_id, status):
    # change basket status to Approved or Denied
    basket = get_object_or_404(Basket, id=basket_id)
    if status in ['Approved', 'Denied']:
        basket.status = status
        basket.save()
    return redirect('manage_baskets')