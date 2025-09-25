from django.urls import path
from .views import Add,VerColaboradores,VerColaborador,Actualizar,Eliminar

urlpatterns = [
    path('Add',Add.as_view(),name='Add'),
    path('VerColaboradores',VerColaboradores.as_view(),name='VerColaboradores'),
    path('VerColaborador/<str:identificacion>',VerColaborador.as_view(),name='VerColaborador'),
    path('Actualizar/<str:identificacion>',Actualizar.as_view(),name='Actualizar'),
    path('Eliminar/<str:identificacion>',Eliminar.as_view(),name='Eliminar'),
]