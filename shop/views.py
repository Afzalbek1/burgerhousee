from django.shortcuts import get_object_or_404, render

from .models import Category, Product



def index(request):
    categories = Category.objects.all()
    products = Product.objects.select_related('category').prefetch_related('images').all()
    context = {
        'categories': categories,
        'products': products,
        'page_title': 'Barcha mahsulotlar',
        'page_subtitle': 'Barcha kategoriyalardagi mahsulotlar',
        'selected_category': None,
    }
    return render(request, 'shop/index.html', context)



def product_by_category(request, category_slug):
    categories = Category.objects.all()
    category = get_object_or_404(Category, slug=category_slug)
    products = Product.objects.select_related('category').prefetch_related('images').filter(category=category)
    context = {
        'categories': categories,
        'products': products,
        'selected_category': category,
        'page_title': f'{category.name} mahsulotlari',
        'page_subtitle': 'Tanlangan kategoriyaga tegishli mahsulotlar',
    }
    return render(request, 'shop/index.html', context)



def product_detail(request, slug):
    product = get_object_or_404(
        Product.objects.select_related('category').prefetch_related('images', 'additionals'),
        slug=slug,
    )
    related_products = Product.objects.select_related('category').prefetch_related('images').filter(
        category=product.category
    ).exclude(pk=product.pk)[:4]
    context = {
        'product': product,
        'related_products': related_products,
    }
    return render(request, 'shop/detail.html', context)
