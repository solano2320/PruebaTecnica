from rest_framework import serializers
from .models import Cultivos


class SerializerCultivos(serializers.ModelSerializer):
    class Meta:
        model = Cultivos
        fields = '__all__'