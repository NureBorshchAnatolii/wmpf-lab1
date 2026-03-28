from django.db import models
from django.utils import timezone

class Category(models.Model):
    name = models.CharField(max_length=255, verbose_name="Назва")
    description = models.TextField(verbose_name="Опис", blank=True)

    def __str__(self):
        return self.name

class Article(models.Model):
    title = models.CharField(max_length=255, verbose_name="Назва статті")
    content = models.TextField(verbose_name="Текст статті")

    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name="articles",
        verbose_name="Категорія"
    )

    def __str__(self):
        return self.title
    
class Comment(models.Model):
    author = models.CharField(max_length=255, verbose_name="Автор")
    text = models.TextField(verbose_name="Текст коментаря")
    created_at = models.DateTimeField(default=timezone.now, verbose_name="Дата коментування")

    article = models.ForeignKey(
        Article,
        on_delete=models.CASCADE,
        related_name="comments",
        verbose_name="Стаття"
    )

    def __str__(self):
        return f"{self.author}: {self.text}"