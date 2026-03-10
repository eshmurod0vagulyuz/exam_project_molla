from django.db import models
from django.utils.translation import gettext_lazy as _

from shared.models import BaseModel


class ProductCategory(BaseModel):
    title = models.CharField(
        max_length=128,
        verbose_name=_('Title')
    )

    is_active = models.BooleanField(
        default=True,
        verbose_name=_('Is Active')
    )

    def __str__(self):
        return self.title

    class Meta:
        db_table = 'product_categories'
        verbose_name = _('Product category')
        verbose_name_plural = _('Product categories')


class ProductTag(BaseModel):
    title = models.CharField(
        max_length=128,
        verbose_name=_('Title')
    )

    is_active = models.BooleanField(
        default=True,
        verbose_name=_('Is Active')
    )

    def __str__(self):
        return self.title

    class Meta:
        db_table = 'product_tags'
        verbose_name = _('Product tag')
        verbose_name_plural = _('Product tags')


class ProductBrand(BaseModel):
    title = models.CharField(
        max_length=128,
        verbose_name=_('Title')
    )
    country = models.CharField(
        max_length=128,
        null=True, blank=True,
        verbose_name=_('Country')
    )
    description = models.TextField(
        null=True, blank=True,
        verbose_name=_('Description')
    )

    is_active = models.BooleanField(
        default=True,
        verbose_name=_('Is Active')
    )

    def __str__(self):
        return self.title

    class Meta:
        db_table = 'product_brands'
        verbose_name = _('Product brand')
        verbose_name_plural = _('Product brands')


class ProductColor(BaseModel):
    title = models.CharField(
        max_length=64,
        verbose_name=_("Title"),
        help_text=_("e.g. Walnut Brown, Oak Natural")
    )

    hex_code = models.CharField(
        max_length=7,
        verbose_name=_("HEX code"),
        help_text=_("e.g. #8B4513")
    )

    def __str__(self):
        return self.title

    class Meta:
        db_table = "product_color"
        verbose_name = _("Product color")
        verbose_name_plural = _("Product colors")


class SizeType(models.TextChoices):
    CLOTHING = "CLOTHING", _("Clothing")
    SHOES = "SHOES", _("Shoes")


class ProductSize(BaseModel):
    title = models.CharField(
        max_length=32,
        verbose_name=_("Title")
    )
    size_type = models.CharField(
        max_length=20,
        choices=SizeType.choices,
        default=SizeType.CLOTHING,
        verbose_name=_("Size type")
    )
    is_active = models.BooleanField(
        default=True,
        verbose_name=_("Is active")
    )

    def __str__(self):
        return self.title

    class Meta:
        db_table = "product_sizes"
        verbose_name = _("Product size")
        verbose_name_plural = _("Product sizes")


class ProductStatus(models.TextChoices):
    AVAILABLE = "AVAILABLE", _("Available")
    OUT_OF_STOCK = "OUT_OF_STOCK", _("Out of stock")
    DISCONTINUED = "DISCONTINUED", _("Discontinued")
    COMING_SOON = "COMING_SOON", _("Coming soon")


class Product(BaseModel):
    title = models.CharField(
        max_length=128,
        verbose_name=_('Title')
    )
    image = models.ImageField(
        upload_to='product_images/'
    )
    short_description = models.CharField(
        max_length=255,
        verbose_name=_('Short description')
    )
    long_description = models.TextField(
        verbose_name=_('Long description')
    )
    price_uzs = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name=_('Price UZS')
    )
    price_usd = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name=_('Price USD')
    )
    price_rub = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name=_('Price RUB')
    )
    discount_uzs = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True, blank=True,
        verbose_name=_('Discount UZS')
    )
    discount_usd = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True, blank=True,
        verbose_name=_('Discount USD')
    )
    discount_rub = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True, blank=True,
        verbose_name=_('Discount RUB')
    )
    status = models.CharField(
        max_length=32,
        choices=ProductStatus.choices,
        default=ProductStatus.AVAILABLE,
        verbose_name=_('Status')
    )

    categories = models.ManyToManyField(
        ProductCategory,
        related_name='products',
        verbose_name=_('Categories')
    )
    tags = models.ManyToManyField(
        ProductTag,
        related_name='products',
        verbose_name=_('Tags')
    )
    brand = models.ForeignKey(
        ProductBrand,
        on_delete=models.PROTECT,
        related_name='products',
        verbose_name=_('Brands')
    )
    color = models.ManyToManyField(
        ProductColor,
        related_name='products',
        verbose_name=_('Colors')
    )
    size = models.ManyToManyField(
        ProductSize,
        related_name='products',
        verbose_name=_('Sizes'),
    )

    is_active = models.BooleanField(
        default=True,
        verbose_name=_('Is active')
    )

    def __str__(self):
        return self.title

    class Meta:
        db_table = 'products'
        verbose_name = _('product')
        verbose_name_plural = _('products')


class ProductColorQuantity(BaseModel):
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name='color_quantities',
        verbose_name=_("Product")
    )
    color = models.ForeignKey(
        ProductColor,
        on_delete=models.CASCADE,
        related_name='product_quantities',
        verbose_name=_("Color")
    )
    quantity = models.PositiveIntegerField(
        default=0,
        verbose_name=_("Quantity"),
        help_text=_("Stock quantity for this color")
    )

    def __str__(self):
        return f"{self.product.title} — {self.color.title}: {self.quantity}"

    class Meta:
        db_table = "product_color_quantity"
        verbose_name = _("Product color quantity")
        verbose_name_plural = _("Product color quantities")
        unique_together = ('product', 'color')


class ProductImage(BaseModel):
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name="images",
        verbose_name=_("Product")
    )
    image = models.ImageField(
        upload_to="product_images/",
        verbose_name=_("Image")
    )
    is_primary = models.BooleanField(
        default=False,
        verbose_name=_("Is primary"),
        help_text=_("Mark as primary gallery image")
    )
    alt_text = models.CharField(
        max_length=255,
        blank=True,
        verbose_name=_("Alt text")
    )
    order = models.PositiveSmallIntegerField(
        default=0,
        verbose_name=_("Order")
    )

    def __str__(self):
        return f"Image {self.order} for {self.product.title}"

    class Meta:
        db_table = "product_image"
        verbose_name = _("Product image")
        verbose_name_plural = _("Product images")
        ordering = ['order']
