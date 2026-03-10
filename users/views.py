import threading

from django.contrib import messages
from django.contrib.auth import login, authenticate
from django.contrib.sites.shortcuts import get_current_site
from django.core.mail import send_mail
from django.shortcuts import render, redirect
from django.utils.encoding import force_bytes, force_str
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from users.models import CustomUser
from users.forms import CustomUserFrom
from users.utils import email_verification_token
from django.utils.translation import gettext_lazy as _


def register_view(request):
    if request.method == 'POST':
        form = CustomUserFrom(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.is_active = False  # email tasdiqlanmaguncha inactive
            user.save()

            # token va uid yasash
            uid = urlsafe_base64_encode(force_bytes(user.pk))
            token = email_verification_token.make_token(user)
            domain = get_current_site(request).domain
            link = f"http://{domain}/users/verify/{uid}/{token}/"

            # email yuborish
            thread = threading.Thread(target=send_mail, kwargs={
                'subject': _("Verify your email"),
                'message': _("Click the link to verify your account: ") + link,
                'from_email': "noreply@yourapp.com",
                'recipient_list': [user.email],
            })
            thread.start()

            messages.success(
                request,
                _('We sent a confirmation link to your email. Please verify it.')
            )
            return redirect('shared:home')

        else:
            error_messages = ', '.join([f"{field}: {', '.join(errors)}"
                                        for field, errors in form.errors.items()])
            messages.error(request, _(error_messages))
            return render(request, 'users/login.html')
    else:
        form = CustomUserFrom()
    return render(request, 'users/login.html', {'form': form})


def verify_email(request, uidb64, token):
    try:
        uid = force_str(urlsafe_base64_decode(uidb64))
        user = CustomUser.objects.get(pk=uid)
    except Exception:
        user = None

    if user and email_verification_token.check_token(user, token):
        user.is_active = True
        user.save()
        login(request, user)
        return redirect('shared:home')
    else:
        return render(request, 'users/verification_failed.html')


def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        user = authenticate(request, email=email, password=password)
        if user:
            login(request, user)
            return redirect('shared:home')
    return render(request, 'users/login.html')


def faq_view(request):
    return render(request, 'users/faq.html')

