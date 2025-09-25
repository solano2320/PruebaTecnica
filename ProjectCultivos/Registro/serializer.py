from django.contrib.auth.models import User
from rest_framework import serializers


class UserSerializer(serializers.ModelSerializer):
    #uso el modelo usuarios definido en django 
    class Meta:
        model = User
        fields = ['username','email','password']