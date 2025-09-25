from django.db import models

# Create your models here.


class InsumosCultivo(models.Model):

    Nombre = models.CharField(max_length=50)
    descripcion = models.CharField(max_length=50)

    def __str__(self):
        return self.Nombre

class Cultivos(models.Model):

    Fecha = models.DateField(max_length=50)
    Insumos = models.ForeignKey(InsumosCultivo,on_delete=models.CASCADE,related_name='Insumos')
    Cantidades = models.DecimalField(max_digits=4,decimal_places=2)
    Ubicacion = models.CharField(max_length=50)


