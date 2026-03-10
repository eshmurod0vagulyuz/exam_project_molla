from django.contrib import admin
from modeltranslation.admin import TranslationAdmin
from shared.models import Banner, Contact, About


class MyTranslationOption(TranslationAdmin):
    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }


@admin.register(Banner)
class BannerAdmin(MyTranslationOption):
    list_display = ('title', 'is_main', 'is_active', 'created_at')
    list_editable = ('is_main', 'is_active')
    search_fields = ('title', 'info')


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'subject', 'is_read', 'created_at')
    list_editable = ('is_read',)
    search_fields = ('full_name', 'email', 'subject')


@admin.register(About)
class AboutAdmin(MyTranslationOption):
    list_display = ('full_name', 'profession', 'is_active', 'created_at')
    list_editable = ('is_active',)
    search_fields = ('full_name', 'profession')
