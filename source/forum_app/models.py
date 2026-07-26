from django.conf import settings
from django.db import models


def get_post_image_path(instance, filename):
    return f'posts/{instance.author.username}/{filename}'


class Topic(models.Model):
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='Topic',
        verbose_name='Автор',
    )
    image = models.ImageField(
        upload_to=get_post_image_path,
        verbose_name='Изображение'
    )
    description = models.TextField(
        null=False,
        blank=False,
        verbose_name="Описание"
    )
    created_at = models.DateTimeField(auto_now_add=True)