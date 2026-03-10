from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from shared.admin import MyTranslationOption
from .models import CustomUser


@admin.register(CustomUser)
class CustomUserAdmin(MyTranslationOption, UserAdmin):
    list_display = ('email', 'full_name', 'is_active', 'is_staff', 'created_at')
    list_editable = ('is_active', 'is_staff')
    search_fields = ('email', 'full_name')
    ordering = ('-created_at',)

    fieldsets = (
        (None, {
            'fields': ('email', 'password')
        }),
        ('Personal info', {
            'fields': ('full_name',)
        }),
        ('Permissions', {
            'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')
        }),
        ('Dates', {
            'fields': ('created_at', 'updated_at')
        }),
    )
    readonly_fields = ('created_at', 'updated_at')
    add_fieldsets = (
        (None, {
            'fields': ('email', 'full_name', 'password1', 'password2', 'is_staff', 'is_active')
        }),
    )
