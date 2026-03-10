from django.contrib.auth.forms import UserCreationForm

from users.models import CustomUser


class CustomUserFrom(UserCreationForm):
    class Meta:
        model = CustomUser
        fields = ('email', 'full_name')


