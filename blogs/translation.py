from modeltranslation.translator import register, TranslationOptions
from blogs.models import BlogCategory, BlogTag, Author, Blog, BlogImage


@register(BlogCategory)
class BlogCategoryTranslationOptions(TranslationOptions):
    fields = ('title',)


@register(BlogTag)
class BlogTagTranslationOptions(TranslationOptions):
    fields = ('title',)


@register(Author)
class AuthorTranslationOptions(TranslationOptions):
    fields = ('full_name', 'profession', 'about')


@register(Blog)
class BlogTranslationOptions(TranslationOptions):
    fields = ('title', 'short_description', 'long_description', 'quote')


@register(BlogImage)
class BlogImageTranslationOptions(TranslationOptions):
    fields = ('alt_text',)
