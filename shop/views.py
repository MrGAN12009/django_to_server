from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, DetailView
from django.contrib import messages
from .models import Product, Category, Cart, CartItem, Order, OrderItem


class ProductListView(ListView):
    """Список всех товаров"""
    model = Product
    template_name = 'shop/product_list.html'
    context_object_name = 'products'
    paginate_by = 12

    def get_queryset(self):
        queryset = Product.objects.filter(available=True)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = Category.objects.all()
        return context


class CategoryDetailView(DetailView):
    """Товары в категории"""
    model = Category
    template_name = 'shop/category_detail.html'
    context_object_name = 'category'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['products'] = Product.objects.filter(
            category=self.object,
            available=True
        )
        context['categories'] = Category.objects.all()
        return context


class ProductDetailView(DetailView):
    """Детальная страница товара"""
    model = Product
    template_name = 'shop/product_detail.html'
    context_object_name = 'product'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = Category.objects.all()
        return context


def add_to_cart(request, product_id):
    """Добавление товара в корзину"""
    product = get_object_or_404(Product, id=product_id)
    
    # Получаем или создаем корзину
    if request.user.is_authenticated:
        cart, created = Cart.objects.get_or_create(user=request.user)
    else:
        session_key = request.session.session_key
        if not session_key:
            request.session.create()
            session_key = request.session.session_key
        cart, created = Cart.objects.get_or_create(session_key=session_key)
    
    # Добавляем товар в корзину
    cart_item, created = CartItem.objects.get_or_create(
        cart=cart,
        product=product,
        defaults={'quantity': 1}
    )
    
    if not created:
        cart_item.quantity += 1
        cart_item.save()
    
    messages.success(request, f'Товар "{product.name}" добавлен в корзину!')
    return redirect('shop:cart_detail')


def cart_detail(request):
    """Просмотр корзины"""
    cart = None
    cart_items = []
    
    if request.user.is_authenticated:
        try:
            cart = Cart.objects.get(user=request.user)
            cart_items = cart.items.all()
        except Cart.DoesNotExist:
            pass
    else:
        session_key = request.session.session_key
        if session_key:
            try:
                cart = Cart.objects.get(session_key=session_key)
                cart_items = cart.items.all()
            except Cart.DoesNotExist:
                pass
    
    context = {
        'cart': cart,
        'cart_items': cart_items,
        'categories': Category.objects.all()
    }
    return render(request, 'shop/cart_detail.html', context)


def update_cart(request, item_id):
    """Обновление количества товара в корзине"""
    if request.method == 'POST':
        cart_item = get_object_or_404(CartItem, id=item_id)
        quantity = int(request.POST.get('quantity', 1))
        
        if quantity > 0:
            cart_item.quantity = quantity
            cart_item.save()
            messages.success(request, 'Количество обновлено!')
        else:
            cart_item.delete()
            messages.success(request, 'Товар удален из корзины!')
    
    return redirect('shop:cart_detail')


def remove_from_cart(request, item_id):
    """Удаление товара из корзины"""
    cart_item = get_object_or_404(CartItem, id=item_id)
    cart_item.delete()
    messages.success(request, 'Товар удален из корзины!')
    return redirect('shop:cart_detail')


def checkout(request):
    cart = None

    if request.user.is_authenticated:
        try:
            cart = Cart.objects.get(user=request.user)
        except Cart.DoesNotExist:
            messages.error(request, "Корзина пуста!")
            return redirect('shop:cart_detail')
    else:
        session_key = request.session.session_key
        if session_key:
            try:
                cart = Cart.objects.get(session_key=session_key)
            except Cart.DoesNotExist:
                messages.error(request, "Корзина пуста!")
                return redirect('shop:cart_detail')
        else:
            messages.error(request, "Корзина пуста!")
            return redirect('shop:cart_detail')
        
    if not cart.items.exists():
        messages.error(request, "Корзина пуста!")
        return redirect('shop:cart_detail')
    
    if request.method == 'POST':
        #Создаём заказ
        order = Order.objects.create(
            user = request.user if request.user.is_authenticated else None,
            first_name = request.POST.get('first_name'),
            last_name = request.POST.get('last_name'),
            email = request.POST.get('email'),
            phone = request.POST.get('phone'),
            address = request.POST.get('address'),
            city = request.POST.get('city'),
            postal_code = request.POST.get('postal_code'),
            comment = request.POST.get('comment', ''),
        )

        for item in cart.items.all():
            OrderItem.objects.create(
                order = order,
                product = item.product,
                price = item.product.price,
                quantity = item.quantity
            )

        cart.items.all().delete()
        cart.delete()

        messages.success(request, f"Заказ #{order.id} успешно создан!")
        return redirect('shop:order_success', order_id=order.id)
    
    context = {
        'cart':cart,
        'cart_items': cart.items.all(),
        'categories': Category.objects.all()
    }

    return render(request, 'shop/checkout.html', context)


def order_success(request, order_id):
    """Страница успешного оформления заказа"""
    order = get_object_or_404(Order, id=order_id)
    context = {
        'order':order,
        'categories': Category.objects.all()
    }
    return render(request, 'shop:order_success.html', context)

