from django.urls import path
from .views import Add,VerCultivos,VerIndividual,Actualizar,Eliminar

urlpatterns = [
    path('Add',Add.as_view(),name='Add'),
    path('VerCultivos',VerCultivos.as_view(),name='VerColaboradores'),
    path('VerIndividual/<str:fecha>',VerIndividual.as_view(),name='VerColaborador'),
    path('Actualizar/<str:fecha>',Actualizar.as_view(),name='Actualizar'),
    path('Eliminar/<str:fecha>',Eliminar.as_view(),name='Eliminar'),
]