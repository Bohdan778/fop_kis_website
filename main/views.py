from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.core.paginator import Paginator
from .models import ProductCategory, Product
from .forms import ContactForm

def index(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Ваше повідомлення було успішно відправлено!')
            return redirect('main:index')
    else:
        form = ContactForm()

    categories = ProductCategory.objects.all()
    services = [
        {'title': 'Консультація та підбір', 'description': 'Допоможемо обрати найкращі матеріали для вашого ремонту чи будівництва.'},
        {'title': 'Доставка', 'description': 'Організуємо швидку та надійну доставку ваших замовлень.'},
        {'title': 'Гнучкі ціни', 'description': 'Пропонуємо конкурентні ціни та індивідуальні знижки для постійних клієнтів.'},
    ]
    
    # Отримуємо інформацію про товар з query параметрів
    product_name = request.GET.get('name', '')
    product_id = request.GET.get('product', '')
    
    context = {
        'title': 'Головна - ФОП Кісь І.І.',
        'categories': categories,
        'services': services,
        'form': form,
        'product_name': product_name,
        'product_id': product_id,
    }
    return render(request, 'main/index.html', context)

def product_list(request, category_id):
    category = get_object_or_404(ProductCategory, id=category_id)
    products = Product.objects.filter(category=category)
    paginator = Paginator(products, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    context = {
        'title': f'Товари категорії: {category.name}',
        'category': category,
        'page_obj': page_obj,
    }
    return render(request, 'main/category_products.html', context)

def product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    category = product.category
    related_products = Product.objects.filter(category=category).exclude(id=product.id)[:4]
    context = {
        'title': product.name,
        'product': product,
        'category': category,
        'related_products': related_products,
    }
    return render(request, 'main/product_detail.html', context)
