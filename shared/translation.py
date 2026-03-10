from modeltranslation.translator import register, TranslationOptions
from shared.models import Banner, About


@register(Banner)
class BannerTranslationOptions(TranslationOptions):
    fields = ('title', 'info',)


@register(About)
class AboutTranslationOptions(TranslationOptions):
    fields = ('full_name', 'description', 'profession',)
