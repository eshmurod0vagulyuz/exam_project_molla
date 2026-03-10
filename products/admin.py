from django.contrib import admin
from products.models import ProductCategory, ProductTag, ProductBrand, ProductColor,ProductSize, Product, ProductColorQuantity, ProductImage
from shared.admin import MyTranslationOption


@admin.register(ProductCategory)
class ProductCategoryAdmin(MyTranslationOption):
    list_display = ('title', 'is_active', 'created_at')
    list_editable = ('is_active',)
    search_fields = ('title',)


@admin.register(ProductTag)
class ProductTagAdmin(MyTranslationOption):
    list_display = ('title', 'is_active', 'created_at')
    list_editable = ('is_active',)
    search_fields = ('title',)


@admin.register(ProductBrand)
class ProductBrandAdmin(MyTranslationOption):
    list_display = ('title', 'country', 'is_active', 'created_at')
    list_editable = ('is_active',)
    search_fields = ('title', 'country')


@admin.register(ProductColor)
class ProductColorAdmin(MyTranslationOption):
    list_display = ('title', 'hex_code', 'created_at')
    search_fields = ('title', 'hex_code')


@admin.register(ProductSize)
class ProductSizeAdmin(MyTranslationOption):
    list_display = ('title', 'size_type', 'is_active', 'created_at')
    list_editable = ('is_active',)
    list_filter = ('size_type',)
    search_fields = ('title',)


class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1
    readonly_fields = ('created_at',)


class ProductColorQuantityInline(admin.TabularInline):
    model = ProductColorQuantity
    extra = 1


@admin.register(Product)
class ProductAdmin(MyTranslationOption):
    list_display = ('title', 'brand', 'status', 'is_active', 'created_at')
    list_editable = ('status', 'is_active')
    list_filter = ('status', 'is_active', 'categories', 'tags', 'brand')
    search_fields = ('title', 'short_description')
    filter_horizontal = ('categories', 'tags', 'color','size')
    readonly_fields = ('created_at', 'updated_at')
    inlines = [ProductColorQuantityInline, ProductImageInline]

    fieldsets = (
        (None, {
            'fields': ('title', 'image', 'short_description', 'long_description')
        }),
        ('Price', {
            'fields': (
                'price_uzs', 'price_usd', 'price_rub',
                'discount_uzs', 'discount_usd', 'discount_rub'
            )
        }),
        ('Relations', {
            'fields': ('categories', 'tags', 'brand', 'color','size')
        }),
        ('Settings', {
            'fields': ('status', 'is_active')
        }),
        ('Dates', {
            'fields': ('created_at', 'updated_at')
        }),
    )


@admin.register(ProductImage)
class ProductImageAdmin(MyTranslationOption):
    list_display = ('product', 'order', 'is_primary', 'created_at')
    list_editable = ('order', 'is_primary')
    list_filter = ('is_primary',)
