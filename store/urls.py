from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('product/<int:product_id>/', views.product_detail, name='product_detail'),
    path('product/<int:product_id>/add_to_cart/', views.add_to_cart, name='add_to_cart'),
    path('product/<int:product_id>/order/', views.add_and_checkout, name='add_and_checkout'),
    path('Grocery/<int:Grocery_id>/', views.Grocery_detail, name='Grocery_detail'),
    path('Groceries/', views.grocery_list, name='grocery_list'),
    path('Grocery/<int:Grocery_id>/add_to_cart/', views.add_to_cart, name='Grocery_add_to_cart'),
    path('Grocery/<int:Grocery_id>/order/', views.add_and_checkout, name='Grocery_add_and_checkout'),
    path('checkout/', views.checkout, name='checkout'),
    path('pay/<int:order_id>/', views.pay, name='pay'),
    path('cart/', views.view_cart, name='view_cart'),
]
