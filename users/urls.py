from django.urls import path
from users.views import faq_view, login_view, register_view, verify_email

app_name = 'users'

urlpatterns = [
    path('login/', login_view, name='login'),
    path('register/', register_view, name='register'),
    path('verify/<uidb64>/<token>/', verify_email, name='verify_email'),
    path('faq/', faq_view, name='faq'),
]
