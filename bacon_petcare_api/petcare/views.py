from rest_framework import viewsets, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from .models import Especie, Mascota
from .serializers import EspecieSerializer, MascotaSerializer
from .permissions import IsAdminOrReadOnly


class EspecieViewSet(viewsets.ModelViewSet):
    queryset           = Especie.objects.all().order_by('id')
    serializer_class   = EspecieSerializer
    permission_classes = [IsAdminOrReadOnly]
    filter_backends    = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    search_fields      = ['nombre']
    ordering_fields    = ['id', 'nombre']

    def destroy(self, request, *args, **kwargs):
        especie = self.get_object()
        if especie.mascotas.exists():
            return Response(
                {"detail": "No se puede eliminar: la especie tiene mascotas registradas."},
                status=status.HTTP_400_BAD_REQUEST
            )
        return super().destroy(request, *args, **kwargs)


class MascotaViewSet(viewsets.ModelViewSet):
    queryset           = Mascota.objects.select_related('especie').all().order_by('id')
    serializer_class   = MascotaSerializer
    permission_classes = [IsAdminOrReadOnly]
    filter_backends    = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields   = ['especie', 'vacunada']
    search_fields      = ['nombre', 'chip']
    ordering_fields    = ['edad']

    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [AllowAny()]
        return super().get_permissions()


def costo_vacuna(peso):
    if peso <= 5:
        return 8.00
    elif peso <= 15:
        return 12.00
    else:
        return 18.00


@api_view(['POST'])
@permission_classes([AllowAny])
def calcular_vacunas(request):
    mascotas    = request.data.get('mascotas', [])
    total_cobro = 0
    detalle     = []

    for m in mascotas:
        nombre = m.get('nombre', '')
        peso   = float(m.get('peso_kg', 0))
        costo  = costo_vacuna(peso)
        total_cobro += costo
        detalle.append({
            'nombre':  nombre,
            'peso_kg': peso,
            'costo':   costo,
        })

    return Response({
        'total_mascotas': len(mascotas),
        'total_cobro':    round(total_cobro, 2),
        'detalle':        detalle,
    })


@api_view(['GET'])
@permission_classes([AllowAny])
def calcular_agenda(request):
    minutos_disponibles = float(request.query_params.get('minutos_disponibles', 0))
    duraciones_str      = request.query_params.get('duraciones', '')
    lista               = [float(d) for d in duraciones_str.split(',') if d.strip()]

    acumulado = 0
    indice    = 0
    agendadas = []

    while indice < len(lista):
        duracion_actual = lista[indice]
        if acumulado + duracion_actual <= minutos_disponibles:
            agendadas.append(duracion_actual)
            acumulado += duracion_actual
            indice += 1
        else:
            break

    return Response({
        'consultas_agendadas': len(agendadas),
        'minutos_libres':      round(minutos_disponibles - acumulado, 2),
        'detalle':             agendadas,
    })