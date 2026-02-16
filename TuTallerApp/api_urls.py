from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .api import (
    TallerViewSet,
    LavaderoViewSet,
    ServicioViewSet,
    ResenaViewSet,
    CitaViewSet,
    HistorialReparacionViewSet,
    CitaCompletadaViewSet,
    
    CuentaViewSet
)

router = DefaultRouter()
router.register('talleres', TallerViewSet, basename='talleres')
router.register('lavaderos', LavaderoViewSet, basename='lavaderos')
router.register('servicios', ServicioViewSet, basename='servicios')
router.register('resenas', ResenaViewSet, basename='resenas')
router.register('citas', CitaViewSet, basename='citas')
router.register('historial', HistorialReparacionViewSet, basename='historial')
router.register('citas-completadas', CitaCompletadaViewSet,basename='citas-completadas')
router.register('eliminar-cuenta', CuentaViewSet, basename='eliminar-cuenta')


urlpatterns = [
    path('', include(router.urls)),
]
