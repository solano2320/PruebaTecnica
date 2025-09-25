from django.shortcuts import render
from django.contrib.auth.models import User
from .serializer import UserSerializer
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.authtoken.models import Token
from rest_framework import status
from django.shortcuts import get_object_or_404
from rest_framework.decorators import authentication_classes,permission_classes
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated
# Create your views here.


#Con esta clase se registran los usuarios
class SignUp(APIView):
    def post(self,request):

        #Serializo los datos del request
        data = UserSerializer(data=request.data)

        if data.is_valid():
            data.save()
            users = User.objects.get(username=data.data['username'])
            users.set_password(data.data['password'])
            users.save()
            #creo el token con el que accedo al usuario
            token = Token.objects.create(user=users)

            #retorno el token y los datos del usuario 
            return Response({'Token':token.key,'User':'todo bien'})
        return Response({'Error':'Ocurrio un error'},status=status.HTTP_400_BAD_REQUEST)
    

#con esta clase inicio sesion 
class Login(APIView):
    def post(self,request):


        #verifico que si este el usuario registrado
        user = get_object_or_404(User,username=request.data['username'])

        #valido que la contraseña sea correcta
        if not user.check_password(request.data['password']):
            return Response({'Error':'contraseña incorrecta'},status=status.HTTP_400_BAD_REQUEST)
        

        #genero el token
        token,resultado = Token.objects.get_or_create(user=user)

        #serializo los datos de usuario
        serializer = UserSerializer(user)

        return Response({'Token':token.key,'usuario':serializer.data})

class Verusuario(APIView):
    authentication_classes = [TokenAuthentication]   
    permission_classes = [IsAuthenticated]   
    def get(self,request):

        return Response({'Usuario':request.user.username})