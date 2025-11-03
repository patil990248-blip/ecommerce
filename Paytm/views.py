from django.shortcuts import render, get_object_or_404
from .models import Product, Grocery
from django.http import HttpResponse
from .models import Order, Transaction
from django.views.decorators.http import require_POST
from django.shortcuts import redirect

# Use session-based cart: request.session['cart'] stores {str(pid): {'name':..., 'quantity':..., 'price':...}}



def home(request):
    products = Product.objects.all()
    return render(request, 'home.html', {'products': products})


def product_detail(request, product_id):
    product = get_object_or_404(Product, pk=product_id)
    return render(request, 'product_detail.html', {'product': product})


def Grocery_detail(request, Grocery_id):
    grocery = get_object_or_404(Grocery, pk=Grocery_id)
    return render(request, 'grocery_detail.html', {'product': grocery})


def grocery_list(request):
    groceries = Grocery.objects.all()
    return render(request, 'grocery_list.html', {'groceries': groceries})


def add_to_cart(request, product_id=None, Grocery_id=None, *args, **kwargs):
    # Accept either product_id or Grocery_id from URLs
    pid = product_id if product_id is not None else Grocery_id
    if pid is None:
        return HttpResponse('No product id provided', status=400)
    # Try Product first, then Grocery
    try:
        product = get_object_or_404(Product, pk=pid)
    except Exception:
        product = get_object_or_404(Grocery, pk=pid)
    # Use session cart
    session_cart = request.session.get('cart', {})
    key = str(pid)
    if key in session_cart:
        session_cart[key]['quantity'] += 1
    else:
        session_cart[key] = {'name': product.name, 'quantity': 1, 'price': float(product.price)}
    request.session['cart'] = session_cart
    request.session.modified = True
    return HttpResponse(f"{product.name} added to cart. <a href='/cart/'>View Cart</a>")


def view_cart(request):
    session_cart = request.session.get('cart', {})
    return render(request, 'cart.html', {'cart': session_cart})


def checkout(request):
    # Create an Order from the session cart
    session_cart = request.session.get('cart', {})
    if not session_cart:
        return HttpResponse('Cart is empty', status=400)
    items = []
    total = 0
    for pid, meta in session_cart.items():
        items.append({'id': int(pid), 'name': meta['name'], 'price': meta['price'], 'quantity': meta['quantity']})
        total += meta['price'] * meta['quantity']
    order = Order.objects.create(items=items, total_amount=total, paid=False)
    # Clear session cart after creating the order
    request.session['cart'] = {}
    request.session.modified = True
    return redirect('pay', order_id=order.id)


def add_and_checkout(request, product_id=None, Grocery_id=None):
    # Add item to cart then redirect to checkout
    # Accepts either product_id or Grocery_id via POST
    if request.method != 'POST':
        return HttpResponse('Invalid method', status=405)
    pid = product_id if product_id is not None else Grocery_id
    if pid is None:
        return HttpResponse('No product id provided', status=400)
    # Reuse add_to_cart logic: directly add to cart dict
    try:
        product = Product.objects.get(pk=pid)
    except Product.DoesNotExist:
        product = Grocery.objects.get(pk=pid)
    session_cart = request.session.get('cart', {})
    key = str(pid)
    if key in session_cart:
        session_cart[key]['quantity'] += 1
    else:
        session_cart[key] = {'name': product.name, 'quantity': 1, 'price': float(product.price)}
    request.session['cart'] = session_cart
    request.session.modified = True
    return redirect('checkout')


def pay(request, order_id):
    # Fake payment: create a Transaction and mark order as paid
    order = get_object_or_404(Order, pk=order_id)
    tx = Transaction.objects.create(order=order, transaction_id=f"TX{order.id}{int(order.created_at.timestamp())}", status='SUCCESS')
    order.paid = True
    order.save()
    return render(request, 'payment_result.html', {'transaction': tx, 'order': order})