from django.contrib import admin

from .models import Fuel, Sale


@admin.register(Fuel)
class FuelAdmin(admin.ModelAdmin):
    list_display = ("name", "price", "stock", "reorder_level")
    search_fields = ("name",)


@admin.register(Sale)
class SaleAdmin(admin.ModelAdmin):
    list_display = ("id", "fuel", "litres", "unit_price", "total", "created_at")
    list_filter = ("fuel", "created_at")
    readonly_fields = ("fuel", "litres", "unit_price", "total", "created_at")

    def has_add_permission(self, request):
        return False

    def has_delete_permission(self, request, obj=None):
        return False
