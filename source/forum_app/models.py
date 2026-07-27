from django.conf import settings
from django.db import models

class Topic(models.Model):
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='topic',
        verbose_name='Автор',
    )
    description = models.TextField(
        max_length=500,
        null=False,
        blank=False,
        verbose_name="Описание"
    )
    created_at = models.DateTimeField(auto_now_add=True)

class Answer(models.Model):
    topic = models.ForeignKey(
        Topic,
        on_delete=models.CASCADE,
        related_name='answers',
        verbose_name='топик',
    )
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='answers',
        verbose_name='автор',
    )
    title = models.TextField(
        max_length=900,
        null=False,
        blank=False,
        verbose_name="ответ"
    )
    created_at = models.DateTimeField(auto_now_add=True)