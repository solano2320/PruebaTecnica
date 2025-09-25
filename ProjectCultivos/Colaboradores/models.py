from django.db import models

# Create your models here.

class Colaboradores(models.Model):

    Nombre = models.CharField(max_length=50)
    Identificacion = models.CharField(max_length=30)
    Cargo = models.CharField(max_length=50)
    Telefono = models.CharField(max_length=50)
