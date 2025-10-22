from django.db import models

class Producto(models.Model):
    """
    Modelo para almacenar productos generales de la tienda.
    Inferido de 'miTienditaDeLabubus.producto' en el JSON.
    """
    nombre = models.CharField(max_length=255)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    descripcion = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.nombre

class Labubu(models.Model):
    """
    Modelo específico para los peluches Labubu.
    Inferido de 'miTienditaDeLabubus.labubu' en el JSON.
    """
    nombre = models.CharField(max_length=255)
    color = models.CharField(max_length=100)
    precio = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.nombre} ({self.color})"
# Create your models here.
