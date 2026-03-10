from django.db import models
from django.utils.translation import gettext_lazy as _


class BaseModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class Banner(BaseModel):
    title = models.CharField(
        max_length=128,
        verbose_name=_('Title')
    )
    info = models.CharField(
        max_length=255,
        verbose_name=_('Info')
    )
    image = models.ImageField(
        upload_to="banners/",
        verbose_name=_("Image")
    )
    discount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True, blank=True
    )
    is_main = models.BooleanField(
        default=False,
        verbose_name=_('Is Main')
    )

    is_active = models.BooleanField(
        default=True,
        verbose_name=_('Is Active')
    )

    def __str__(self):
        return self.title

    class Meta:
        db_table = 'banners'
        verbose_name = _('Banner')
        verbose_name_plural = _('Banners')


class Contact(BaseModel):
    full_name = models.CharField(
        max_length=128,
        verbose_name=_("Full name")
    )
    email = models.EmailField(
        verbose_name=_("Email")
    )
    phone_number = models.CharField(
        max_length=13,
        verbose_name=_('Phone number')
    )
    subject = models.CharField(
        max_length=255,
        verbose_name=_("Subject")
    )
    message = models.TextField(
        verbose_name=_("Message")
    )

    is_read = models.BooleanField(
        default=False,
        verbose_name=_("Is read")
    )

    def __str__(self):
        return self.full_name

    class Meta:
        db_table = 'contacts'
        verbose_name = _("Contact")
        verbose_name_plural = _("Contacts")


class About(BaseModel):
    full_name = models.CharField(
        max_length=128,
        verbose_name=_('Full name'),
    )

    image = models.ImageField(
        upload_to='about_images/',
        verbose_name=_('Image')
    )
    description = models.CharField(
        max_length=255,
        verbose_name=_('Description')
    )
    profession = models.CharField(
        max_length=128,
        verbose_name=_('Profession')
    )
    is_active = models.BooleanField(
        default=True,
        verbose_name=_('Is active')
    )

    def __str__(self):
        return self.full_name

    class Meta:
        db_table = 'abouts'
        verbose_name = _('About')
        verbose_name_plural = _('Abouts')
