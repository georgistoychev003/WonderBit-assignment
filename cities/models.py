from django.db import models
from django.core.validators import MinLengthValidator


class City(models.Model):
    name = models.CharField(
        max_length=200,
        validators=[MinLengthValidator(1)],
        help_text="Name of the city (e.g., Amsterdam, Paris)"
    )
    country = models.CharField(
        max_length=100,
        blank=True,
        help_text="Optional country code or name"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "Cities"
        ordering = ['name']
        unique_together = [['name', 'country']]

    def __str__(self):
        if self.country:
            return f"{self.name}, {self.country}"
        return self.name

