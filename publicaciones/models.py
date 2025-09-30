from django.db import models
from django.contrib.auth.models import User  # Importa el modelo de usuario

class Categoryy(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Product(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.ForeignKey(Categoryy, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='products/')  # Requiere Pillow instalado
    author = models.ForeignKey(User, on_delete=models.CASCADE, default=1)  # ← con valor por defecto

    def __str__(self):
        return self.title