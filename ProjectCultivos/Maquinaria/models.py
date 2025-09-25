from django.db import models

# Create your models here.

class Maquinaria(models.Model):

    Referencia = models.CharField(max_length=50)
    Estado = models.CharField(max_length=30)
    FechaCompra = models.DateField()
