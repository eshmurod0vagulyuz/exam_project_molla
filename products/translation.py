from modeltranslation.translator import register, TranslationOptions
from products.models import ProductCategory, ProductTag, ProductBrand, Product, ProductImage, ProductSize, ProductColor


@register(ProductCategory)
class ProductCategoryTranslationOptions(TranslationOptions):
    fields = ('title',)


@register(ProductTag)
class ProductTagTranslationOptions(TranslationOptions):
    fields = ('title',)


@register(ProductBrand)
class ProductBrandTranslationOptions(TranslationOptions):
    fields = ('title', 'description')


@register(ProductSize)
class ProductSizeTranslationOptions(TranslationOptions):
    fields = ('title',)

@register(ProductColor)
class ProductColorTranslationOptions(TranslationOptions):
    fields = ('title',)

@register(Product)
class ProductTranslationOptions(TranslationOptions):
    fields = ('title', 'short_description', 'long_description')


@register(ProductImage)
class ProductImageTranslationOptions(TranslationOptions):
    fields = ('alt_text',)
