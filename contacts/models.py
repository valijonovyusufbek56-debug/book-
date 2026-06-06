from django.db import models

class Contact(models.Model):
    name = models.CharField(max_length=100, verbose_name="Ism")
    last_name = models.CharField(max_length=100, blank=True, null=True, verbose_name="Familiya")
    phone = models.CharField(max_length=20, verbose_name="Telefon")
    email = models.EmailField(blank=True, null=True, verbose_name="Email")
    address = models.TextField(blank=True, null=True, verbose_name="Manzil")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Yaratilgan vaqt")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Oxirgi tahrir")

    def __str__(self):
        return f"{self.name} {self.last_name}" if self.last_name else self.name

    class Meta:
        verbose_name = "Kontakt"
        verbose_name_plural = "Kontaktlar"
        ordering = ['-created_at']