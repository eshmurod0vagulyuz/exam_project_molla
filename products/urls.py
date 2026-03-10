from django.urls import path

from products.views import (
    cart_view,
    checkout_view,
    wishlist_view,
    product_list_view,
    product_detail_view,
)

app_name = 'products'

urlpatterns = [
    path('cart/', cart_view, name='cart'),
    path('checkout/', checkout_view, name='checkout'),
    path('wishlist/', wishlist_view, name='wishlist'),
    path('list/', product_list_view, name='product_list'),
    path('<int:pk>/', product_detail_view, name='product_detail'),
]

