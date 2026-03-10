from django.contrib import messages
from django.shortcuts import render
from django.utils.translation import gettext_lazy as _

from products.models import Product, ProductCategory
from shared.forms import ContactForm
from shared.models import Banner
from shared.models import About
from blogs.models import Blog, BlogStatus

def home_page_view(request):
    context = {
        "banners": Banner.objects.filter(is_active=True),
        "categories": ProductCategory.objects.filter(is_active=True).order_by("-created_at")[:4],
        "products": Product.objects.filter(is_active=True).order_by("-created_at")[:8],
        "blogs": Blog.objects.filter(is_active=True, status=BlogStatus.PUBLISHED).order_by("-created_at")[:3],
    }
    return render(request, 'shared/home.html', context=context)



def about_page_view(request):
    context = {
        'abouts': About.objects.filter(is_active=True),
        'authors': About.objects.filter(is_active=True).order_by('-created_at')[:3],
    }
    return render(request, 'shared/about.html', context=context)

def contact_page_view(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)

        if form.is_valid():
            form.save()
            text = _('Successfully sent to the admin, thanks for your attention.')
            messages.success(request, text)

        else:
            error_messages = ', '.join([
                f"{field}: {', '.join(errors)}" for field, errors in form.errors.items()
            ])
            messages.error(request, _(error_messages))

        return render(request, 'shared/contact.html')

    else:
        return render(request, 'shared/contact.html')


def error_404_view(request):
    return render(request, 'shared/404.html')
