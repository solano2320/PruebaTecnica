from django.shortcuts import render
from .serializer import MaquinariaSerializer
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
from .models import Maquinaria
# Create your views here.

#Aqui se agregan los colaboradores
class Add(APIView):
    def post(self,request):

        data = MaquinariaSerializer(data = request.data)

        #Reviso que los datos sean validos
        if data.is_valid():
            data.save()
            return Response({'Mensaje':data.data})
        
        return Response({'Error':'Algo salio mal'},status=status.HTTP_400_BAD_REQUEST)
    

#Aqui se ven todos los colaboradores
class VerMaquinaria(APIView):
    def get(Self,request):

        colaboradores = Maquinaria.objects.all()

        if not colaboradores:
            return Response({'Mensaje':'No hay colaboradores'},status=status.HTTP_400_BAD_REQUEST)
        serializar = MaquinariaSerializer(colaboradores,many = True)
        print(serializar.data)
        return Response({'Usuarios':serializar.data})


#Aqui veo un colaborador en especial
class VerIndividual(APIView):
    def get(Self,request,referencia):
        
        #filtro los usuarios por el numero de identificacion
        usuario = Maquinaria.objects.filter(Referencia=referencia).first()

        if not usuario:
            return Response({'Error':'No se encontro usuario'},status=status.HTTP_400_BAD_REQUEST)

        serializer = MaquinariaSerializer(usuario)

        return Response({'usuario':serializer.data})
    

class Actualizar(APIView):
    def patch(self, request,referencia):

        usuario = Maquinaria.objects.filter(Referencia=referencia).first()

        if not usuario:
            return Response({'Mensaje':'No se encontro usuario'},status=status.HTTP_400_BAD_REQUEST)

        Data = MaquinariaSerializer(usuario,data = request.data , partial = True)

        if Data.is_valid():
            Data.save()
            return Response({'Usuario':Data.data})
        
class Eliminar(APIView):
    def delete(self,request,referencia):

        usuario = Maquinaria.objects.filter(Referencia=referencia)

        if not usuario:
            return Response({'Mensaje':'No se encontro usuario'},status=status.HTTP_400_BAD_REQUEST)
        
        usuario.delete()

        return Response({'Mensaje':'Se elimino'})
        


