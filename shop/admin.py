from django.contrib import admin
from .models import Category, Product, Order, OrderItem, Cart, CartItem


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    """Админка для категорий"""
    list_display = ['name', 'slug', 'created_at']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name', 'description']
    list_filter = ['created_at']

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    """Админка для товаров"""
    list_display = ['name', 'category', 'price', 'stock', 'available', 'created_at']
    list_filter = ['available', 'created_at', 'category']
    list_editable = ['price', 'stock', 'available']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name', 'description']
    list_per_page = 20


class OrderItemInline(admin.TabularInline):
    """Форма для товара в заказе"""
    model = OrderItem
    raw_id_fields = ['product']
    extra = 0

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    """Админка для заказов"""
    list_display = ['id', 'first_name', 'last_name', 'email', 'phone', 'status',
                    'created_at', 'get_total_cost']
    list_filter = ['status', 'created_at']
    list_editable = ['status']
    inlines = [OrderItemInline]
    search_fields = ['first_name', 'last_name', 'email', 'phone']
    readonly_fields = ['created_at', 'updated_at']

    def get_total_cost(self, obj):
        return f'{obj.get_total_cost()} руб.'
    get_total_cost.short_description = "Общая стоимость"


class CartItemInline(admin.TabularInline):
    """ФОрма для товаров в корзине"""
    model = CartItem
    raw_id_fields = ['product']
    extra = 0

@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    """Админка для карзин"""
    list_display = ['id', 'user', 'session_key', 'created_at', 'get_total_cost']
    list_filter = ['created_at']
    inlines = [CartItemInline]
    readonly_fields = ['created_at', 'updated_at']

    def get_total_cost(self, obj):
        return f'{obj.get_total_cost()} руб'
    get_total_cost.short_description = "Общая стоимость"
    

#Заголовки админ панели
admin.site.site_header = "Администрирование интернет магазина"
admin.site.site_title = "Интернет магазин"
admin.site.index_title = "Панель управления"