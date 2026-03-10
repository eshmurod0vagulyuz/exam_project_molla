from django.db import models

from shared.models import BaseModel
from django.utils.translation import gettext_lazy as _


class BlogCategory(BaseModel):
    title = models.CharField(max_length=128, verbose_name=_('Title'))

    is_active = models.BooleanField(default=True, verbose_name=_("Is Active"))

    def __str__(self):
        return self.title

    class Meta:
        db_table = 'blog_categories'
        verbose_name = _('blog_category')
        verbose_name_plural = _('blog_categories')


class BlogTag(BaseModel):
    title = models.CharField(max_length=128, verbose_name=_('Title'))

    is_active = models.BooleanField(default=True, verbose_name=_("Is Active"))

    def __str__(self):
        return self.title

    class Meta:
        db_table = 'blog_tags'
        verbose_name = _('blog Tag')
        verbose_name_plural = _('Blog Tags')


class Author(BaseModel):
    full_name = models.CharField(
        max_length=128,
        verbose_name=_('Full name')
    )
    image = models.ImageField(
        upload_to='author/',
        null=True, blank=True,
        verbose_name=_('Image')
    )
    profession = models.CharField(
        max_length=128,
        verbose_name=_('Profession')
    )
    about = models.CharField(
        max_length=255,
        verbose_name="About"
    )
    is_active = models.BooleanField(
        default=True,
        verbose_name=_('Is Active')
    )

    def __str__(self):
        return self.full_name

    class Meta:
        db_table = 'blog_authors'
        verbose_name = _('blog Author')
        verbose_name_plural = _('Blog Authors')


class BlogStatus(models.TextChoices):
    PUBLISHED = "PUBLISHED", _("Published")
    DRAFT = "DRAFT", _("Draft")
    DELETED = "DELETED", _("Deleted")


class Blog(BaseModel):
    title = models.CharField(
        max_length=128,
        verbose_name=_("Title")
    )
    short_description = models.CharField(
        max_length=255,
        verbose_name=_("Short description")
    )
    image = models.ImageField(
        upload_to="blog_images/",
        verbose_name=_("Image")
    )
    long_description = models.TextField(
        verbose_name=_("Long description")
    )

    quote = models.TextField(
        verbose_name=_("Quote"),
        blank=True,
        null=True
    )

    categories = models.ManyToManyField(
        BlogCategory,
        related_name="blogs",
        verbose_name=_("Categories")
    )
    tags = models.ManyToManyField(
        BlogTag,
        related_name="blogs",
        verbose_name=_("Tags")
    )
    authors = models.ManyToManyField(
        Author,
        related_name="blogs",
        verbose_name=_("Authors")
    )

    status = models.CharField(
        max_length=20,
        choices=BlogStatus.choices,
        default=BlogStatus.DRAFT,
        verbose_name=_("Status")
    )
    is_active = models.BooleanField(
        default=True,
        verbose_name=_("Is active")
    )

    def __str__(self):
        return self.title

    class Meta:
        db_table = "blogs"
        verbose_name = _("Blog")
        verbose_name_plural = _('Blogs')


class BlogImage(BaseModel):
    blog = models.ForeignKey(
        Blog,
        on_delete=models.CASCADE,
        related_name="images",
        verbose_name=_("blogs")
    )
    image = models.ImageField(
        upload_to="blog_images/",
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
        return f"Image {self.order} for {self.blog.title}"

    class Meta:
        db_table = "blog_images"
        verbose_name = _("Blog image")
        verbose_name_plural = _("Blog images")
        ordering = ['order']
