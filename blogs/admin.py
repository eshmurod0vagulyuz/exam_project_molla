from django.contrib import admin

from blogs.models import BlogCategory, BlogTag, Author, Blog
from shared.admin import MyTranslationOption


@admin.register(BlogCategory)
class BlogCategoryAdmin(MyTranslationOption):
    list_display = ['id', 'title', 'is_active', 'created_at']
    search_fields = ['title']
    list_filter = ['is_active', 'title', 'created_at']


@admin.register(BlogTag)
class BlogTagAdmin(MyTranslationOption):
    list_display = ['id', 'title', 'is_active', 'created_at']
    search_fields = ['title']
    list_filter = ['is_active', 'title', 'created_at']


@admin.register(Author)
class BlogAuthorAdmin(MyTranslationOption):
    list_display = ['id', 'full_name', 'profession', 'about', 'is_active', 'created_at']
    search_fields = ['title']
    list_filter = ['is_active', 'full_name', 'profession', 'about', 'created_at']


@admin.register(Blog)
class BlogAdmin(MyTranslationOption):
    list_display = ('title', 'status', 'is_active', 'created_at')
    list_filter = ('status', 'is_active', 'categories', 'tags')
    search_fields = ('title', 'short_description', 'long_description')
    filter_horizontal = ('categories', 'tags', 'authors')
    list_editable = ('status', 'is_active')
    readonly_fields = ('created_at', 'updated_at')

    fieldsets = (
        (None, {
            'fields': ('title', 'short_description', 'image', 'long_description', 'quote')
        }),
        ('Relations', {
            'fields': ('categories', 'tags', 'authors')
        }),
        ('Settings', {
            'fields': ('status', 'is_active')
        }),
        ('Dates', {
            'fields': ('created_at', 'updated_at')
        }),
    )
