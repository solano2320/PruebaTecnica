from django.shortcuts import render
from .serializer import SerializerCultivos
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
from .models import Cultivos
# Create your views here.

#Aqui se agregan los colaboradores
class Add(APIView):
    def post(self,request):

        data = SerializerCultivos(data = request.data)

        #Reviso que los datos sean validos
        if data.is_valid():
            data.save()
            return Response({'Mensaje':data.data})
        
        return Response({'Error':'Algo salio mal'},status=status.HTTP_400_BAD_REQUEST)
    

#Aqui se ven todos los colaboradores
class VerCultivos(APIView):
    def get(Self,request):

        colaboradores = Cultivos.objects.all()

        if not colaboradores:
            return Response({'Mensaje':'No hay colaboradores'},status=status.HTTP_400_BAD_REQUEST)
        serializar = SerializerCultivos(colaboradores,many = True)
        print(serializar.data)
        return Response({'Usuarios':serializar.data})


#Aqui veo un colaborador en especial
class VerIndividual(APIView):
    def get(Self,request,fecha):
        
        #filtro los usuarios por el numero de identificacion
        usuario = Cultivos.objects.filter(Fecha=fecha).first()

        if not usuario:
            return Response({'Error':'No se encontro usuario'},status=status.HTTP_400_BAD_REQUEST)

        serializer = SerializerCultivos(usuario)

        return Response({'usuario':serializer.data})
    

class Actualizar(APIView):
    def patch(self, request,fecha):

        usuario = Cultivos.objects.filter(Fecha=fecha).first()

        if not usuario:
            return Response({'Mensaje':'No se encontro usuario'},status=status.HTTP_400_BAD_REQUEST)

        Data = SerializerCultivos(usuario,data = request.data , partial = True)

        if Data.is_valid():
            Data.save()
            return Response({'Usuario':Data.data})
        
class Eliminar(APIView):
    def delete(self,request,fecha):

        usuario = Cultivos.objects.filter(Fecha=fecha)

        if not usuario:
            return Response({'Mensaje':'No se encontro usuario'},status=status.HTTP_400_BAD_REQUEST)
        
        usuario.delete()

        return Response({'Mensaje':'Se elimino'})
        


