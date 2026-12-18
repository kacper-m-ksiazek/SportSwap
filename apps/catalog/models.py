from django.core.validators import MinValueValidator
from django.db import models


class Category(models.Model):
    name = models.CharField("nazwa", max_length=100, unique=True)
    description = models.TextField("opis", blank=True)

    class Meta:
        verbose_name = "kategoria"
        verbose_name_plural = "kategorie"
        ordering = ["name"]

    def __str__(self):
        return self.name


class Equipment(models.Model):
    class Status(models.TextChoices):
        AVAILABLE = "available", "Dostępny"
        SERVICE = "service", "W serwisie"

    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name="equipment", verbose_name="kategoria")
    name = models.CharField("nazwa", max_length=150)
    description = models.TextField("opis", blank=True)
    price_per_day = models.DecimalField("cena za dzień", max_digits=8, decimal_places=2, validators=[MinValueValidator(0)])
    image = models.URLField("adres zdjęcia", blank=True)
    status = models.CharField("status", max_length=10, choices=Status.choices, default=Status.AVAILABLE)
    created_at = models.DateTimeField("dodano", auto_now_add=True)

    class Meta:
        verbose_name = "sprzęt"
        verbose_name_plural = "sprzęt"
        ordering = ["name"]

    def __str__(self):
        return self.name
