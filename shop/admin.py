from django.contrib import admin
from django.utils.safestring import mark_safe

from .models import (
    Additional,
    Category,
    Comment,
    Order,
    OrderProduct,
    Product,
    ProductImage,
    ShippingAddress,
)


admin.site.site_header = 'BurgerHouse'
admin.site.site_title = 'BurgerHouse'
admin.site.index_title = 'Admin panel'
admin.site.login_template = 'admin/login.html'


class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1


class OrderProductInline(admin.TabularInline):
    model = OrderProduct
    extra = 1


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ('name',)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'preparation_time', 'category', 'preview_image')
    list_editable = ('category',)
    list_filter = ('category',)
    list_display_links = ('name',)
    search_fields = ('name', 'description', 'category__name')
    prepopulated_fields = {'slug': ('name',)}
    inlines = [ProductImageInline]

    @admin.display(description='Rasmi')
    def preview_image(self, obj):
        return mark_safe(f'<img src="{obj.get_image()}" width="70" style="border-radius:8px;object-fit:cover;">')


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'is_ordered', 'total_price', 'created_at')
    list_filter = ('is_ordered', 'created_at')
    search_fields = ('user__username', 'user__email')
    inlines = [OrderProductInline]


@admin.register(OrderProduct)
class OrderProductAdmin(admin.ModelAdmin):
    list_display = ('order', 'product', 'quantity', 'total_price', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('product__name', 'order__id')


@admin.register(ShippingAddress)
class ShippingAddressAdmin(admin.ModelAdmin):
    list_display = ('user', 'order', 'city', 'region', 'phone_number', 'created_at')
    list_filter = ('city', 'region', 'created_at')
    search_fields = ('address', 'city', 'region', 'phone_number', 'user__username')


admin.site.register(Additional)
admin.site.register(Comment)
