from modeltranslation.translator import register, TranslationOptions
from users.models import CustomUser


@register(CustomUser)
class CustomUserTranslationOptions(TranslationOptions):
    fields = ('full_name',)
