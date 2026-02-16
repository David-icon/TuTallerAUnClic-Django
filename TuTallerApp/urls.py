from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .api import (
<<<<<<< HEAD
    TallerViewSet,
    LavaderoViewSet,
    ServicioViewSet,
    ResenaViewSet,
   
    HistorialReparacionViewSet,
    CuentaViewSet,
    CitaCompletadaViewSet
    
    
)
from .auth_api import register_api, login_api
from .views import login_google,CitaListCreateAPI, CitaDetailAPI,CitaListAPI,CompletarCitaAPI
=======
    TallerViewSet, 
    LavaderoViewSet, 
    ServicioViewSet, 
    ReseñaViewSet, 
    CitaViewSet, 
    HistorialReparacionViewSet
)
from .auth_api import register_api, login_api
>>>>>>> 4cc0a66421101aae7c2dd4e38f43493505931efb

router = DefaultRouter()
router.register('talleres', TallerViewSet, basename='talleres')
router.register('lavaderos', LavaderoViewSet, basename='lavaderos')
router.register('servicios', ServicioViewSet, basename='servicios')
<<<<<<< HEAD
router.register('resenas', ResenaViewSet, basename='resenas')

router.register('historial', HistorialReparacionViewSet, basename='historial')
router.register('citas-completadas', CitaCompletadaViewSet,basename='citas-completadas')
router.register('eliminar-cuenta', CuentaViewSet, basename='eliminar-cuenta')

urlpatterns = [
    path('auth/register/', register_api),
    path('auth/login/', login_api),
    path('login-google/', login_google),

    path('', include(router.urls)),

    # 👇 SIN api/
    path('citas/', CitaListCreateAPI.as_view()),
    path('citas/<int:pk>/', CitaDetailAPI.as_view()),
    path('citas/<int:pk>/completar/', CompletarCitaAPI.as_view()),
]
=======
router.register('reseñas', ReseñaViewSet, basename='reseñas')
router.register('citas', CitaViewSet, basename='citas')
router.register('historial', HistorialReparacionViewSet, basename='historial')

urlpatterns = [
    # Endpoints de autenticación
    path('auth/register/', register_api, name='api-register'),
    path('auth/login/', login_api, name='api-login'),
    
    # Endpoints de datos (talleres, lavaderos, citas, etc.)
    path('', include(router.urls)),
]
>>>>>>> 4cc0a66421101aae7c2dd4e38f43493505931efb
