from django.contrib import admin

from .models import Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('title', 'taste', 'stock', 'can_theme')
    list_filter = ('can_theme',)
    search_fields = ('title', 'taste', 'tagline', 'slug')
    prepopulated_fields = {'slug': ('title',)}
