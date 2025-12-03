from django.shortcuts import render, redirect, get_object_or_404
from .models import Product, Order, Orderitem
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm


def product_list(request):
    products = Product.objects.all()
    return render(request, 'shop/product_list.html', {"products": products})


def add_to_cart(request, product_id):
    cart = request.session.get('cart', {})
    cart[str(product_id)] = cart.get(str(product_id), 0) + 1
    request.session['cart'] = cart
    return redirect('cart_detail')


def remove_from_cart(request, item_id):
    cart = request.session.get('cart', {})
    item_id = str(item_id)

    if item_id in cart:
        del cart[item_id]
        request.session['cart'] = cart

    return redirect('cart_detail')


def remove_order_item(request, item_id):
    item = get_object_or_404(Orderitem, id=item_id)
    item.delete()
    return redirect('previous_orders')


def cart_detail(request):
    cart = request.session.get('cart', {})
    products = []
    total = 0

    for product_id, quantity in cart.items():
        product = get_object_or_404(Product, pk=product_id)
        subtotal = product.price * quantity
        products.append({
            "product": product,
            "quantity": quantity,
            "subtotal": subtotal,
            "item_id": product_id
        })
        total += subtotal

    # Fetch previous orders if user is logged in
    previous_orders = []
    if request.user.is_authenticated:
        previous_orders = Order.objects.filter(customer=request.user)

    return render(request, 'shop/cart_detail.html', {
        "products": products,
        "total": total,
        "previous_orders": previous_orders
    })


@login_required
def checkout(request):
    cart = request.session.get('cart', {})

    if not cart:
        return redirect("product_list")

    # Create order
    order = Order.objects.create(
        customer=request.user,
        status="Pending"
    )

    # Save items inside order
    for product_id, quantity in cart.items():
        product = get_object_or_404(Product, pk=product_id)
        Orderitem.objects.create(
            order=order,
            product=product,
            quantity=quantity
        )

    # Clear the cart
    request.session['cart'] = {}

    # Previous orders except current one
    previous_orders = Order.objects.filter(customer=request.user).exclude(id=order.id)

    return render(request, "shop/checkout.html", {
        "order": order,
        "previous_orders": previous_orders
    })


def signup(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('product_list')

    else:
        form = UserCreationForm()

    return render(request, 'shop/signup.html', {'form': form})
