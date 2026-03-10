from django.db.models import Count
from django.shortcuts import render

from products.models import ProductCategory, ProductSize, ProductColor, ProductBrand, Product, ProductStatus


def product_list_view(request):
    selected_categories = request.GET.getlist('category')
    selected_sizes = request.GET.getlist('size')
    selected_colors = request.GET.getlist('color')
    selected_brands = request.GET.getlist('brand')

    products = Product.objects.filter(is_active=True)

    if selected_categories:
        products = products.filter(categories__id__in=selected_categories)
    if selected_sizes:
        products = products.filter(size__id__in=selected_sizes)
    if selected_colors:
        products = products.filter(color__id__in=selected_colors)
    if selected_brands:
        products = products.filter(brand__id__in=selected_brands)

    products = products.distinct()

    context = {
        'products': products,
        'categories': ProductCategory.objects.annotate(product_count=Count('products')).filter(is_active=True),
        'sizes': ProductSize.objects.filter(is_active=True),
        'colors': ProductColor.objects.all(),
        'brands': ProductBrand.objects.filter(is_active=True),
        'selected_categories': selected_categories,
        'selected_sizes': selected_sizes,
        'selected_colors': selected_colors,
        'selected_brands': selected_brands,
    }
    return render(request, 'products/product_list.html', context=context)


def product_detail_view(request, pk):
    product = Product.objects.get(pk=pk)
    related_products = Product.objects.filter(
        is_active=True,
        categories__in=product.categories.all()
    ).exclude(pk=pk).distinct()[:4]

    context = {
        'product': product,
        'related_products': related_products,
    }
    return render(request, 'products/product_detail.html', context=context)


def cart_view(request):
    return render(request, 'products/cart.html')


def checkout_view(request):
    return render(request, 'products/checkout.html')


def wishlist_view(request):
    return render(request, 'products/wishlist.html')
