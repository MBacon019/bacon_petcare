from rest_framework import serializers
from .models import Especie, Mascota


class MascotaSerializer(serializers.ModelSerializer):
    class Meta:
        model  = Mascota
        fields = [
            'id', 'especie', 'nombre', 'chip',
            'peso_kg', 'edad', 'vacunada'
        ]


class EspecieSerializer(serializers.ModelSerializer):
    total_mascotas = serializers.SerializerMethodField(read_only=True)

    def get_total_mascotas(self, obj):
        return obj.mascotas.count()

    class Meta:
        model  = Especie
        fields = [
            'id', 'nombre', 'total_mascotas'
        ]