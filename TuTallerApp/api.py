from rest_framework import viewsets
<<<<<<< HEAD
from rest_framework.permissions import AllowAny, IsAuthenticated
from django.core.exceptions import PermissionDenied
from rest_framework.viewsets import ViewSet



from rest_framework.viewsets import ModelViewSet

from rest_framework_simplejwt.authentication import JWTAuthentication


from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.authentication import TokenAuthentication

from rest_framework.response import Response

from .models import Taller, Lavadero, Servicio, Resena, Cita, HistorialReparacion
from .serializers import (
    TallerSerializer,
    LavaderoSerializer,
    ServicioSerializer,
    ResenaSerializer,
    CitaSerializer,
    HistorialReparacionSerializer
)


class TallerViewSet(viewsets.ModelViewSet):
    queryset = Taller.objects.all()
    serializer_class = TallerSerializer
    permission_classes = [AllowAny]


class LavaderoViewSet(viewsets.ModelViewSet):
=======
from rest_framework.permissions import AllowAny
from .models import Taller, Lavadero, Servicio, Reseña, Cita, HistorialReparacion
from .serializers import (
    TallerSerializer, 
    LavaderoSerializer, 
    ServicioSerializer, 
    ReseñaSerializer, 
    CitaSerializer, 
    HistorialReparacionSerializer
)

class TallerViewSet(viewsets.ModelViewSet):
    """
    ViewSet para Talleres
    GET /api/talleres/ - Listar todos los talleres
    POST /api/talleres/ - Crear un taller
    GET /api/talleres/{id}/ - Ver detalle de un taller
    PUT /api/talleres/{id}/ - Actualizar un taller
    DELETE /api/talleres/{id}/ - Eliminar un taller
    """
    queryset = Taller.objects.all()
    serializer_class = TallerSerializer
    permission_classes = [AllowAny]  # Permitir acceso sin autenticación

class LavaderoViewSet(viewsets.ModelViewSet):
    """
    ViewSet para Lavaderos
    GET /api/lavaderos/ - Listar todos los lavaderos
    POST /api/lavaderos/ - Crear un lavadero
    GET /api/lavaderos/{id}/ - Ver detalle de un lavadero
    PUT /api/lavaderos/{id}/ - Actualizar un lavadero
    DELETE /api/lavaderos/{id}/ - Eliminar un lavadero
    """
>>>>>>> 4cc0a66421101aae7c2dd4e38f43493505931efb
    queryset = Lavadero.objects.all()
    serializer_class = LavaderoSerializer
    permission_classes = [AllowAny]

<<<<<<< HEAD

class ServicioViewSet(viewsets.ModelViewSet):
=======
class ServicioViewSet(viewsets.ModelViewSet):
    """
    ViewSet para Servicios
    GET /api/servicios/ - Listar todos los servicios disponibles
    """
>>>>>>> 4cc0a66421101aae7c2dd4e38f43493505931efb
    queryset = Servicio.objects.all()
    serializer_class = ServicioSerializer
    permission_classes = [AllowAny]

<<<<<<< HEAD






class ResenaViewSet(viewsets.ModelViewSet):
    serializer_class = ResenaSerializer
    queryset = Resena.objects.all()

    # 🔐 JWT (NO TokenAuthentication)
    authentication_classes = [JWTAuthentication]

    def get_permissions(self):
        """
        - Ver reseñas (GET): público
        - Crear / editar / borrar (POST, PUT, DELETE): autenticado
        """
        if self.action in ['list', 'retrieve']:
            return [AllowAny()]
        return [IsAuthenticated()]

    def get_queryset(self):
        """
        /api/resenas/?taller=1
        /api/resenas/?lavadero=2
        """
        qs = Resena.objects.select_related(
            'usuario',
            'taller',
            'lavadero'
        )

        taller = self.request.query_params.get('taller')
        lavadero = self.request.query_params.get('lavadero')

        if taller:
            qs = qs.filter(taller_id=taller)
        if lavadero:
            qs = qs.filter(lavadero_id=lavadero)

        return qs.order_by('-fecha')

    def perform_create(self, serializer):
        usuario = self.request.user
        cita = serializer.validated_data.get("cita")

        if not cita:
            raise PermissionDenied("La reseña debe estar asociada a una cita")

        if cita.estado != "completada":
            raise PermissionDenied("La cita no está completada")

        if Resena.objects.filter(cita=cita).exists():
            raise PermissionDenied("Esta cita ya fue reseñada")

        serializer.save(usuario=usuario)








class HistorialReparacionViewSet(viewsets.ModelViewSet):
    serializer_class = HistorialReparacionSerializer
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return HistorialReparacion.objects.filter(
            usuario=self.request.user
        ).order_by('-fecha')



class CitaCompletadaViewSet(ViewSet):
    permission_classes = [IsAuthenticated]

    def list(self, request):
        taller_id = request.query_params.get("taller")

        if not taller_id:
            return Response(
                {"error": "taller requerido"},
                status=400
            )

        try:
            taller = Taller.objects.get(id=taller_id)
        except Taller.DoesNotExist:
            return Response({"cita_id": None})

        cita = Cita.objects.filter(
            usuario=request.user,
           
            estado="completada"
        ).order_by("-fecha").first()

        if not cita:
            return Response({"cita_id": None})

        return Response({"cita_id": cita.id})




class CuentaViewSet(ViewSet):
    permission_classes = [IsAuthenticated]

    def destroy(self, request):
        password = request.data.get('password')

        if not password:
            return Response({"error": "Contraseña requerida"}, status=400)

        if not request.user.check_password(password):
            return Response({"error": "Contraseña incorrecta"}, status=400)

        request.user.delete()
        return Response({"message": "Cuenta eliminada correctamente"})



class CitaViewSet(ModelViewSet):
    serializer_class = CitaSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Cita.objects.filter(
            usuario=self.request.user
        ).order_by('-fecha', '-hora')

    def perform_create(self, serializer):
        serializer.save(usuario=self.request.user)
=======
class ReseñaViewSet(viewsets.ModelViewSet):
    """
    ViewSet para Reseñas
    GET /api/reseñas/ - Listar todas las reseñas
    POST /api/reseñas/ - Crear una reseña
    """
    queryset = Reseña.objects.all()
    serializer_class = ReseñaSerializer
    permission_classes = [AllowAny]

class CitaViewSet(viewsets.ModelViewSet):
    """
    ViewSet para Citas
    GET /api/citas/ - Listar todas las citas
    POST /api/citas/ - Crear una cita
    GET /api/citas/{id}/ - Ver detalle de una cita
    PUT /api/citas/{id}/ - Actualizar una cita
    DELETE /api/citas/{id}/ - Eliminar una cita
    """
    queryset = Cita.objects.all()
    serializer_class = CitaSerializer
    permission_classes = [AllowAny]

class HistorialReparacionViewSet(viewsets.ModelViewSet):
    """
    ViewSet para Historial de Reparaciones
    GET /api/historial/ - Listar todo el historial
    POST /api/historial/ - Crear un registro en el historial
    """
    queryset = HistorialReparacion.objects.all()
    serializer_class = HistorialReparacionSerializer
    permission_classes = [AllowAny]
    
>>>>>>> 4cc0a66421101aae7c2dd4e38f43493505931efb
