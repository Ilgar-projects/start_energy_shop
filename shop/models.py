from django.db import models


class Product(models.Model):
    slug = models.SlugField(unique=True)
    title = models.CharField(max_length=120)
    taste = models.CharField(max_length=120)
    stock = models.PositiveIntegerField(default=0)
    tagline = models.CharField(max_length=120, blank=True)
    can_theme = models.CharField(max_length=40, default='pink')
    accent_text = models.CharField(max_length=50, blank=True)

    class Meta:
        ordering = ['id']
        verbose_name = 'энергетик'
        verbose_name_plural = 'энергетики'

    def __str__(self) -> str:
        return f'{self.title} — {self.taste}'
