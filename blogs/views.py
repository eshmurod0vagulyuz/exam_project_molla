from django.db.models import Count
from django.shortcuts import render

from blogs.models import Blog, BlogCategory, BlogTag, BlogStatus


def blog_list_view(request):
    selected_category = request.GET.get('category')
    selected_tag = request.GET.get('tag')

    blogs = Blog.objects.filter(is_active=True, status=BlogStatus.PUBLISHED)

    if selected_category:
        blogs = blogs.filter(categories__id=selected_category)

    if selected_tag:
        blogs = blogs.filter(tags__id=selected_tag)

    context = {
        "categories": BlogCategory.objects.annotate(blog_count=Count('blogs')).filter(is_active=True),
        "tags": BlogTag.objects.filter(is_active=True),
        "blogs": blogs,
        "popular_blogs": Blog.objects.filter(is_active=True, status=BlogStatus.PUBLISHED).order_by('-created_at')[:5],
        "selected_category": selected_category,
    }
    return render(request, 'blogs/blog-list.html', context=context)


def blog_detail_view(request, pk):
    blog = Blog.objects.get(pk=pk)
    related_blogs = Blog.objects.filter(
        is_active=True,
        status=BlogStatus.PUBLISHED,
        categories__in=blog.categories.all()
    ).exclude(pk=pk).distinct()[:4]

    context = {
        'blog': blog,
        'categories': BlogCategory.objects.annotate(blog_count=Count('blogs')).filter(is_active=True),
        'popular_blogs': Blog.objects.filter(is_active=True, status=BlogStatus.PUBLISHED).order_by('-created_at')[:4],
        'related_blogs': related_blogs,
    }
    return render(request, 'blogs/blog-detail.html', context=context)