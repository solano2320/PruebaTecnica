from django.shortcuts import render
from .serializer import ColaboradoresSerializer
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
from .models import Colaboradores
# Create your views here.

#Aqui se agregan los colaboradores
class Add(APIView):
    def post(self,request):

        data = ColaboradoresSerializer(data = request.data)

        #Reviso que los datos sean validos
        if data.is_valid():
            data.save()
            return Response({'Mensaje':data.data})
        
        return Response({'Error':'Algo salio mal'},status=status.HTTP_400_BAD_REQUEST)
    

#Aqui se ven todos los colaboradores
class VerColaboradores(APIView):
    def get(Self,request):

        colaboradores = Colaboradores.objects.all()

        if not colaboradores:
            return Response({'Mensaje':'No hay colaboradores'},status=status.HTTP_400_BAD_REQUEST)
        serializar = ColaboradoresSerializer(colaboradores,many = True)
        print(serializar.data)
        return Response({'Usuarios':serializar.data})


#Aqui veo un colaborador en especial
class VerColaborador(APIView):
    def get(Self,request,identificacion):
        
        #filtro los usuarios por el numero de identificacion
        usuario = Colaboradores.objects.filter(Identificacion=identificacion).first()

        if not usuario:
            return Response({'Error':'No se encontro usuario'},status=status.HTTP_400_BAD_REQUEST)

        serializer = ColaboradoresSerializer(usuario)

        return Response({'usuario':serializer.data})
    

class Actualizar(APIView):
    def patch(self, request,identificacion):

        usuario = Colaboradores.objects.filter(Identificacion=identificacion).first()

        if not usuario:
            return Response({'Mensaje':'No se encontro usuario'},status=status.HTTP_400_BAD_REQUEST)

        Data = ColaboradoresSerializer(usuario,data = request.data , partial = True)

        if Data.is_valid():
            Data.save()
            return Response({'Usuario':Data.data})
        
class Eliminar(APIView):
    def delete(self,request,identificacion):

        usuario = Colaboradores.objects.filter(Identificacion=identificacion)

        if not usuario:
            return Response({'Mensaje':'No se encontro usuario'},status=status.HTTP_400_BAD_REQUEST)
        
        usuario.delete()

        return Response({'Mensaje':'Se elimino'})
        


