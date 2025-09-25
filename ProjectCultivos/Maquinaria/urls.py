from django.urls import path
from .views import Add, VerMaquinaria, VerIndividual, Actualizar, Eliminar

urlpatterns = [
    path('Add', Add.as_view(), name='Add'),
    path('VerMaquinaria', VerMaquinaria.as_view(), name='VerMaquinaria'),
    path('VerIndividual/<str:referencia>', VerIndividual.as_view(), name='VerIndividual'),
    path('Actualizar/<str:referencia>', Actualizar.as_view(), name='Actualizar'),
    path('Eliminar/<str:referencia>', Eliminar.as_view(), name='Eliminar'),
]
