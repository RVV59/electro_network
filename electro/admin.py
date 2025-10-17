from django.contrib import admin
from django.urls import reverse
from django.utils.html import format_html

from .models import Product, NetworkNode


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'model', 'release_date')
    list_display_links = ('id', 'name')


@admin.register(NetworkNode)
class NetworkNodeAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'level', 'get_supplier_link', 'debt', 'city')
    list_display_links = ('id', 'name')
    list_filter = ('city',)
    actions = ['clear_debt']

    def get_supplier_link(self, obj):
        if obj.supplier:
            link = reverse('admin:electro_networknode_change', args=[obj.supplier.id])
            return format_html('<a href="{}">{}</a>', link, obj.supplier.name)
        return "-"

    get_supplier_link.short_description = 'Поставщик'

    def clear_debt(self, request, queryset):
        queryset.update(debt=0)

    clear_debt.short_description = 'Очистить задолженность перед поставщиком'
