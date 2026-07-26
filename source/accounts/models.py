from django.contrib.auth.models import AbstractUser
from django.db import models

def get_avatar_path(instance, filename):
    return f'avatars/{instance.pk}/{filename}'


class User(AbstractUser):
    avatar = models.ImageField(
        upload_to=get_avatar_path,
        blank=False,
        null=True,
        verbose_name="Аватар"
    )