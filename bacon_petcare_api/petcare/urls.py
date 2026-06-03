from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import EspecieViewSet, MascotaViewSet, calcular_vacunas, calcular_agenda

router = DefaultRouter()
router.register(r'especies', EspecieViewSet, basename='especies')
router.register(r'mascotas', MascotaViewSet, basename='mascotas')

urlpatterns = [
    path('vacunas/', calcular_vacunas),
    path('agenda/',  calcular_agenda),
]

urlpatterns += router.urls