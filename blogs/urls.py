from django.urls import path

from .views import blog_list_view, blog_detail_view

app_name = 'blogs'

urlpatterns = [
    path('', blog_list_view, name='blog_list'),
    path('<int:pk>/', blog_detail_view, name='blog_detail'),
]

