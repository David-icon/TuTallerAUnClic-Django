from django.shortcuts import render, redirect, get_object_or_404
<<<<<<< HEAD
from django.contrib.auth import login, logout, update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm, PasswordChangeForm
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.core.exceptions import PermissionDenied
from django.core.serializers.json import DjangoJSONEncoder
from django.db.models import Avg
from functools import wraps
import json
from django.http import HttpResponseBadRequest



from rest_framework import status


from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework.decorators import api_view, permission_classes

from rest_framework.viewsets import ViewSet
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response


from rest_framework.viewsets import ModelViewSet



from rest_framework import generics, permissions
from rest_framework_simplejwt.tokens import RefreshToken

from .models import Taller, Lavadero, Cita, HistorialReparacion, Resena
from .forms import (
    RegisterUserForm, LoginForm,
    ResenaForm, CitaForm,
    HistorialReparacionForm,
    TallerForm, LavaderoForm
)
from .serializers import (
    TallerSerializer,
    LavaderoSerializer,
    CitaSerializer,
    HistorialReparacionSerializer,
    ResenaSerializer,
    RegisterSerializer
)

from google.oauth2 import id_token
from google.auth.transport import requests


# ============================================
# ✅ DECORADORES PERSONALIZADOS PARA ROLES
# ============================================

def rol_requerido(*roles_permitidos):
    """
    Decorador para restringir vistas por rol
    Uso: @rol_requerido('usuario', 'proveedor')
    """
    def decorator(view_func):
        @wraps(view_func)
        def wrapper(request, *args, **kwargs):
            if not request.user.is_authenticated:
                return redirect('login')
            
            if request.user.rol not in roles_permitidos and not request.user.is_superuser:
                raise PermissionDenied("No tienes permisos para acceder a esta página")
            
            return view_func(request, *args, **kwargs)
        return wrapper
    return decorator


def solo_proveedor(view_func):
    """Decorador para vistas exclusivas de proveedores"""
    return rol_requerido('proveedor', 'admin')(view_func)


def solo_usuario(view_func):
    """Decorador para vistas exclusivas de usuarios"""
    return rol_requerido('usuario', 'admin')(view_func)


# ============================================
# VISTAS PÚBLICAS
# ============================================

def home(request):
    """Página principal - redirige según el rol del usuario"""
    
    if request.user.is_authenticated:
        if request.user.es_proveedor():
            return redirect('dashboard_proveedor')
        elif request.user.es_admin():
            return redirect('/admin/')

    # 🔹 SOLO ESTO SE AÑADE (NO TOCAMOS LO DEMÁS)
    talleres = Taller.objects.exclude(latitud__isnull=True).exclude(longitud__isnull=True)
    lavaderos = Lavadero.objects.exclude(latitud__isnull=True).exclude(longitud__isnull=True)

    talleres_json = json.dumps([
        {
            "id": t.id,
            "nombre": t.nombre,
            "direccion": t.direccion,
            "latitud": float(t.latitud),
            "longitud": float(t.longitud),
        } for t in talleres
    ], cls=DjangoJSONEncoder)

    lavaderos_json = json.dumps([
        {
            "id": l.id,
            "nombre": l.nombre,
            "direccion": l.direccion,
            "latitud": float(l.latitud),
            "longitud": float(l.longitud),
        } for l in lavaderos
    ], cls=DjangoJSONEncoder)

    return render(request, 'home.html', {
        'talleres_json': talleres_json,
        'lavaderos_json': lavaderos_json
    })
=======
from django.contrib.auth import login
from django.contrib.auth.views import LoginView
from django.urls import reverse_lazy # es para usar los nombres de las urls
from .forms import RegisterUserForm, LoginForm
from django.contrib.auth import logout
from django.contrib.auth.forms import AuthenticationForm

from .models import Taller
from .models import Lavadero
from .models import Cita
from .forms import CitaForm
from .models import HistorialReparacion
from .forms import HistorialReparacionForm
from django.contrib.auth.decorators import login_required


# Create your views here.

# pagina principal

def home(request):
    return render(request, 'home.html')

# registro

# def register(request):
#     if request.method == 'POST':
#         form = RegisterUserForm(request.POST)
#         if form.is_valid():
#             user = form.save()
#             login(request, user)
#             return redirect('home')
#     else:
#         form = RegisterUserForm()
#     return render(request, 'register.html', {'form': form})

# login pero distinto al original de shara

# class CustomLoginView(LoginView):
#     template_name = 'login.html'
#     authentication_form = LoginForm

#     def get_success_url(self):
#         return reverse_lazy('home')

# logout
>>>>>>> 4cc0a66421101aae7c2dd4e38f43493505931efb

def logout_view(request):
    logout(request)
    return redirect('/')


def login_register_view(request):
<<<<<<< HEAD
    """Vista unificada de login y registro con roles"""
    login_form = LoginForm()
    register_form = RegisterUserForm()

=======
    login_form = LoginForm()
    register_form = RegisterUserForm()

    # if request.method == 'POST':
    #     if 'register' in request.POST:
    #         register_form = RegisterUserForm(request.POST)
    #         if register_form.is_valid():
    #             user = register_form.save()
    #             login(request, user)
    #             return redirect ('home')
    #     elif 'register' in request.POST:
    #         register_form = RegisterUserForm(request.POST)
    #         if register_form.is_valid():
    #             user = register_form.save()
    #             login(request, user)
    #             return redirect('home')
    # return render(request, 'login.html', {
    #     'login_form': login_form,
    #     'register_form': register_form
    # })

>>>>>>> 4cc0a66421101aae7c2dd4e38f43493505931efb
    if request.method == 'POST':
        if 'login_submit' in request.POST:
            login_form = AuthenticationForm(request, data=request.POST)
            if login_form.is_valid():
                user = login_form.get_user()
                login(request, user)
<<<<<<< HEAD
                
                # ✅ Redirigir según rol
                if user.es_proveedor():
                    return redirect('perfil_proveedor')  # Cambiado de dashboard_proveedor
                elif user.es_admin():
                    return redirect('/admin/')
                else:
                    return redirect('home')
                    
=======
                return redirect('home')
>>>>>>> 4cc0a66421101aae7c2dd4e38f43493505931efb
        elif 'register_submit' in request.POST:
            register_form = RegisterUserForm(request.POST)
            if register_form.is_valid():
                user = register_form.save()
                login(request, user)
<<<<<<< HEAD
                
                # ✅ Redirigir según rol
                if user.es_proveedor():
                    return redirect('crear_negocio')  # Directo a crear su negocio
                else:
                    return redirect('home')
=======
                return redirect('home')
>>>>>>> 4cc0a66421101aae7c2dd4e38f43493505931efb

    return render(request, 'login.html', {
        'login_form': login_form,
        'register_form': register_form
    })
<<<<<<< HEAD


# ============================================
# VISTAS PARA USUARIOS
# ============================================

@login_required
@solo_usuario
def historial_usuario(request):
    """Los usuarios ven su propio historial de reparaciones"""
    historial = HistorialReparacion.objects.filter(usuario=request.user).order_by('-fecha')
    return render(request, 'historial.html', {'historial': historial})

@login_required
@solo_usuario
def editar_historial_usuario(request, pk):
    historial = get_object_or_404(HistorialReparacion, pk=pk, usuario=request.user)
    
    if request.method == 'POST':
        form = HistorialReparacionForm(request.POST, instance=historial)
        if form.is_valid():
            form.save()
            return redirect('historial')
    else:
        form = HistorialReparacionForm(instance=historial)

    return render(request, 'editar_historial.html', {'form': form})


@login_required
@solo_usuario
def eliminar_historial_usuario(request, pk):
    historial = get_object_or_404(HistorialReparacion, pk=pk, usuario=request.user)

    if request.method == 'POST':
        historial.delete()
        return redirect('historial')

    return render(request, 'eliminar_historial.html', {'historial': historial})


=======
    
    
>>>>>>> 4cc0a66421101aae7c2dd4e38f43493505931efb
def listar_talleres(request):
    talleres = Taller.objects.all()
    return render(request, 'talleres.html', {'talleres': talleres})

<<<<<<< HEAD

def listar_lavaderos(request):
    lavaderos = Lavadero.objects.all()
    return render(request, 'lavaderos.html', {'lavaderos': lavaderos})


@login_required
@solo_usuario
def agendar_cita(request):
    """
    Agenda citas tanto para Talleres como para Lavaderos.
    URL esperada:
    /agendar/?tipo=taller&id=1
    /agendar/?tipo=lavadero&id=2
    """

    tipo = request.GET.get('tipo')
    obj_id = request.GET.get('id')

    if not tipo or not obj_id:
        return HttpResponseBadRequest("Parámetros incompletos")

    if tipo == 'taller':
        lugar = get_object_or_404(Taller, id=obj_id)
    elif tipo == 'lavadero':
        lugar = get_object_or_404(Lavadero, id=obj_id)
    else:
        return HttpResponseBadRequest("Tipo inválido")

    if request.method == 'POST':
        form = CitaForm(request.POST)

        if form.is_valid():
            cita = form.save(commit=False)
            cita.usuario = request.user

            # 🔒 forzado en backend
            if tipo == 'taller':
                cita.taller = lugar
                cita.lavadero = None
            else:
                cita.lavadero = lugar
                cita.taller = None

            cita.save()
            return redirect('mis_citas')

    else:
        form = CitaForm()

    return render(request, 'agendar_cita.html', {
        'form': form,
        'lugar': lugar,
        'tipo': tipo
    })

@login_required
@solo_usuario
def mis_citas(request):
    citas = Cita.objects.filter(
        usuario__email=request.user.email
    ).order_by('-fecha', '-hora')

    return render(request, 'mis_citas.html', {
        'citas': citas
    })

@login_required
@solo_usuario
=======
def listar_lavaderos(request):
    talleres = Lavadero.objects.all()
    return render(request, 'lavaderos.html', {'lavaderos': talleres})



@login_required
def agendar_cita(request):
    if request.method == 'POST':
        form = CitaForm(request.POST)
        if form.is_valid():
            cita = form.save(commit=False)
            cita.usuario = request.user
            cita.save()
            return redirect('mis_citas')
    else:
        form = CitaForm()
    return render(request, 'agendar_cita.html', {'form': form})

@login_required
def mis_citas(request):
    citas = Cita.objects.filter(usuario=request.user)
    return render(request, 'mis_citas.html', {'citas': citas})

@login_required
>>>>>>> 4cc0a66421101aae7c2dd4e38f43493505931efb
def editar_cita(request, cita_id):
    cita = get_object_or_404(Cita, id=cita_id, usuario=request.user)
    if request.method == 'POST':
        form = CitaForm(request.POST, instance=cita)
        if form.is_valid():
            form.save()
            return redirect('mis_citas')
    else:
        form = CitaForm(instance=cita)
    return render(request, 'editar_cita.html', {'form': form})

<<<<<<< HEAD

@login_required
@solo_usuario
=======
@login_required
>>>>>>> 4cc0a66421101aae7c2dd4e38f43493505931efb
def cancelar_cita(request, cita_id):
    cita = get_object_or_404(Cita, id=cita_id, usuario=request.user)
    if request.method == 'POST':
        cita.delete()
        return redirect('mis_citas')
    return render(request, 'cancelar_cita.html', {'cita': cita})


@login_required
<<<<<<< HEAD
def crear_resena(request, cita_id):
    cita = get_object_or_404(Cita, id=cita_id, usuario=request.user)

    # 1️⃣ Validar estado
    if cita.estado != "completada":
        raise PermissionDenied("La cita no está completada")

    # 2️⃣ Validar que esa cita no tenga reseña
    if Resena.objects.filter(cita=cita).exists():
        raise PermissionDenied("Esta cita ya fue reseñada")

    # 3️⃣ POST → guardar
    if request.method == "POST":
        form = ResenaForm(request.POST)
        if form.is_valid():
            resena = form.save(commit=False)
            resena.usuario = request.user
            resena.cita = cita
            resena.taller = cita.taller if hasattr(cita, "taller") else None
            resena.lavadero = cita.lavadero if hasattr(cita, "lavadero") else None
            resena.save()
            return redirect("mis_citas")  # 👈 SIEMPRE return

    # 4️⃣ GET → mostrar formulario
    else:
        form = ResenaForm()

    # 👇 ESTE RETURN ES EL QUE TE FALTABA
    return render(
        request,
        "crear_resena.html",
        {
            "form": form,
            "cita": cita
        }
    )

class ResenaListCreateAPI(generics.ListCreateAPIView):
    serializer_class = ResenaSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        taller_id = self.request.query_params.get('taller')
        lavadero_id = self.request.query_params.get('lavadero')

        qs = Resena.objects.select_related(
            'usuario', 'taller', 'lavadero'
        )

        if taller_id:
            qs = qs.filter(taller_id=taller_id)
        if lavadero_id:
            qs = qs.filter(lavadero_id=lavadero_id)

        return qs.order_by('-fecha')
    def perform_create(self, serializer):
        usuario = self.request.user
        taller = serializer.validated_data.get('taller')
        lavadero = serializer.validated_data.get('lavadero')
        cita = serializer.validated_data.get('cita')

        if not taller and not lavadero:
            raise PermissionDenied("Debe indicar taller o lavadero")

        if cita and cita.estado != 'completada':
            raise PermissionDenied("La cita no está completada")

        if Resena.objects.filter(
            usuario=usuario,
            taller=taller,
            lavadero=lavadero
        ).exists():
            raise PermissionDenied("Ya reseñaste este lugar")

        serializer.save(usuario=usuario)


# ============================================
# VISTAS PARA PROVEEDORES
# ============================================

@login_required
@solo_proveedor
def perfil_proveedor(request):
    """Perfil del proveedor - Ver negocio + resenas"""

    negocio = None
    tipo_negocio = None
    resenas = []
    promedio = None

    # =========================
    # BUSCAR TALLER
    # =========================
    try:
        negocio = Taller.objects.get(usuario=request.user)
        tipo_negocio = "Taller Mecánico"
        resenas = Resena.objects.filter(taller=negocio)
    except Taller.DoesNotExist:

        # =========================
        # BUSCAR LAVADERO
        # =========================
        try:
            negocio = Lavadero.objects.get(usuario=request.user)
            tipo_negocio = "Lavadero"
            resenas = Resena.objects.filter(lavadero=negocio)
        except Lavadero.DoesNotExist:
            negocio = None
            tipo_negocio = None
            resenas = []

    # =========================
    # PROMEDIO DE CALIFICACIÓN
    # =========================
    if resenas:
        promedio = resenas.aggregate(avg=Avg("calificacion"))["avg"]

    context = {
        "negocio": negocio,
        "tipo_negocio": tipo_negocio,
        "resenas": resenas,
        "promedio": promedio,
    }

    return render(request, "proveedor/perfil.html", context)

@login_required
@solo_proveedor
def citas_proveedor(request):
    """Vista de citas del proveedor con filtros"""

    # Obtener el negocio del proveedor
    try:
        negocio = Taller.objects.get(usuario=request.user)
        citas = Cita.objects.filter(taller=negocio)
    except Taller.DoesNotExist:
        try:
            negocio = Lavadero.objects.get(usuario=request.user)
            citas = Cita.objects.filter(lavadero=negocio)
        except Lavadero.DoesNotExist:
            negocio = None
            citas = Cita.objects.none()

    if not negocio:
        return redirect('crear_negocio')

    # Orden
    citas = citas.order_by('-fecha', '-hora')

    # Filtro por estado
    estado_filtro = request.GET.get('estado')
    if estado_filtro:
        citas = citas.filter(estado=estado_filtro)

    # Estadísticas
    citas_pendientes = citas.filter(estado='pendiente')
    citas_confirmadas = citas.filter(estado='confirmada')

    context = {
        'negocio': negocio,
        'citas': citas,
        'citas_pendientes': citas_pendientes,
        'citas_confirmadas': citas_confirmadas,
        'total_citas': citas.count()
    }

    return render(request, 'proveedor/citas.html', context)


@login_required
@solo_proveedor
def crear_negocio(request):
    """Vista para crear taller o lavadero"""
    # Verificar si ya tiene un negocio
    tiene_taller = Taller.objects.filter(usuario=request.user).exists()
    tiene_lavadero = Lavadero.objects.filter(usuario=request.user).exists()
    
    if tiene_taller or tiene_lavadero:
        return redirect('perfil_proveedor')
    
    return render(request, 'proveedor/crear_negocio.html')


@login_required
@solo_proveedor
def editar_perfil_proveedor(request):
    """Editar información del negocio"""
    # Buscar si tiene taller o lavadero
    try:
        negocio = Taller.objects.get(usuario=request.user)
        tipo = 'taller'
        form_class = TallerForm
    except Taller.DoesNotExist:
        try:
            negocio = Lavadero.objects.get(usuario=request.user)
            tipo = 'lavadero'
            form_class = LavaderoForm
        except Lavadero.DoesNotExist:
            return redirect('crear_negocio')
    
    if request.method == 'POST':
        form = form_class(request.POST, request.FILES, instance=negocio)
        if form.is_valid():
            form.save()
            return redirect('perfil_proveedor')
    else:
        form = form_class(instance=negocio)
    
    context = {
        'form': form,
        'negocio': negocio,
        'tipo': tipo
    }
    return render(request, 'proveedor/editar_perfil.html', context)


@login_required
@solo_proveedor
def agregar_reparacion(request):
    """Añadir reparación al historial de un cliente"""
    if request.method == 'POST':
        cita_id = request.POST.get('cita_id')
        usuario_id = request.POST.get('usuario_id')

        cita = get_object_or_404(Cita, pk=cita_id)

        # Obtener negocio del proveedor
        try:
            negocio = Taller.objects.get(usuario=request.user)
            es_taller = True
        except Taller.DoesNotExist:
            try:
                negocio = Lavadero.objects.get(usuario=request.user)
                es_taller = False
            except Lavadero.DoesNotExist:
                return redirect('citas_proveedor')

        # ✅ VALIDACIÓN CORRECTA DE PROPIEDAD
        if es_taller:
            if cita.taller != negocio:
                raise PermissionDenied("No tienes permiso para modificar esta cita")
        else:
            if cita.lavadero != negocio:
                raise PermissionDenied("No tienes permiso para modificar esta cita")

        # Crear historial
        historial = HistorialReparacion(
            fecha=request.POST.get('fecha'),
            descripcion=request.POST.get('descripcion')
        )

        # Asignar usuario
        if usuario_id and usuario_id != 'null':
            from django.contrib.auth import get_user_model
            User = get_user_model()
            try:
                usuario = User.objects.get(pk=usuario_id)
                historial.usuario = usuario
            except User.DoesNotExist:
                historial.nombre_usuario = cita.nombre_usuario
        else:
            historial.nombre_usuario = cita.nombre_usuario

        # Relación con negocio
        if es_taller:
            historial.taller = negocio
        else:
            historial.lavadero = negocio

        historial.save()

        # Marcar cita como completada
        cita.estado = 'completada'
        cita.save()

        return redirect('citas_proveedor')

    return redirect('citas_proveedor')


@login_required
@solo_proveedor
def crear_taller(request):
    """Crear un nuevo taller"""
    # Si se accede por GET, redirige a la vista principal de creación
    if request.method != 'POST':
        return redirect('crear_negocio') # Vuelve a la vista que muestra el formulario HTML

    # Lógica de POST
    taller = Taller(
        nombre=request.POST.get('nombre'),
        direccion=request.POST.get('direccion'),
        telefono=request.POST.get('telefono'),
        hora_apertura=request.POST.get('hora_apertura'),
        hora_cierre=request.POST.get('hora_cierre'),
        descripcion=request.POST.get('descripcion'),
        usuario=request.user
    )
    
    # Campos opcionales
    if request.POST.get('latitud'):
        taller.latitud = request.POST.get('latitud')
    if request.POST.get('longitud'):
        taller.longitud = request.POST.get('longitud')
    if request.FILES.get('imagen'):
        taller.imagen = request.FILES.get('imagen')
        
    taller.save()
    # Redirige al dashboard/perfil del proveedor después de crear el negocio
    return redirect('dashboard_proveedor') 


@login_required
@solo_proveedor
def crear_lavadero(request):
    """Crear un nuevo lavadero"""
    # Si se accede por GET, redirige a la vista principal de creación
    if request.method != 'POST':
        return redirect('crear_negocio') # Vuelve a la vista que muestra el formulario HTML

    # Lógica de POST
    lavadero = Lavadero(
        nombre=request.POST.get('nombre'),
        direccion=request.POST.get('direccion'),
        telefono=request.POST.get('telefono'),
        hora_apertura=request.POST.get('hora_apertura'),
        hora_cierre=request.POST.get('hora_cierre'),
        descripcion=request.POST.get('descripcion'),
        usuario=request.user
    )
    
    # Campos opcionales
    if request.POST.get('latitud'):
        lavadero.latitud = request.POST.get('latitud')
    if request.POST.get('longitud'):
        lavadero.longitud = request.POST.get('longitud')
    if request.FILES.get('imagen'):
        lavadero.imagen = request.FILES.get('imagen')
        
    lavadero.save()
    # Redirige al dashboard/perfil del proveedor después de crear el negocio
    return redirect('dashboard_proveedor')

@login_required
@solo_proveedor
def confirmar_cita(request, cita_id):
    """Confirmar una cita"""
    if request.method == 'POST':
        cita = get_object_or_404(Cita, id=cita_id)
        # Verificar que la cita es de un negocio del proveedor
        talleres = Taller.objects.filter(usuario=request.user)
        lavaderos = Lavadero.objects.filter(usuario=request.user)
        nombres_negocios = list(talleres.values_list('nombre', flat=True)) + \
                          list(lavaderos.values_list('nombre', flat=True))
        
        if cita.taller in nombres_negocios:
            cita.estado = 'confirmada'
            cita.save()
    
    return redirect('gestionar_citas_proveedor')


@login_required
@solo_proveedor
def cancelar_cita_proveedor(request, cita_id):
    """Cancelar una cita como proveedor"""
    if request.method == 'POST':
        cita = get_object_or_404(Cita, id=cita_id)
        # Verificar que la cita es de un negocio del proveedor
        talleres = Taller.objects.filter(usuario=request.user)
        lavaderos = Lavadero.objects.filter(usuario=request.user)
        nombres_negocios = list(talleres.values_list('nombre', flat=True)) + \
                          list(lavaderos.values_list('nombre', flat=True))
        
        if cita.taller in nombres_negocios:
            cita.estado = 'cancelada'
            cita.save()
    
    return redirect('gestionar_citas_proveedor')


@login_required
@solo_proveedor
def gestionar_citas_proveedor(request):
    """Ver todas las citas de los negocios del proveedor"""
    talleres = Taller.objects.filter(usuario=request.user)
    lavaderos = Lavadero.objects.filter(usuario=request.user)
    
    nombres_negocios = list(talleres.values_list('nombre', flat=True)) + \
                      list(lavaderos.values_list('nombre', flat=True))
    
    citas = Cita.objects.filter(taller__in=nombres_negocios).order_by('-fecha', '-hora')
    
    return render(request, 'proveedor/citas.html', {'citas': citas})


# ============================================
# HISTORIAL (Ahora solo para proveedores)
# ============================================

@login_required
@solo_proveedor
def historial_view(request):
    """Proveedores ven el historial que han creado"""
    historial = HistorialReparacion.objects.filter(usuario=request.user).order_by('-fecha')
    return render(request, 'historial.html', {'historial': historial})


@login_required
@solo_proveedor
def agregar_historial(request):
    """Solo proveedores pueden agregar historiales"""
=======
def historial_view(request):
    historial = HistorialReparacion.objects.filter(usuario=request.user).order_by('-fecha')
    return render(request, 'historial.html', {'historial': historial})

@login_required
def agregar_historial(request):
>>>>>>> 4cc0a66421101aae7c2dd4e38f43493505931efb
    if request.method == 'POST':
        form = HistorialReparacionForm(request.POST)
        if form.is_valid():
            historial = form.save(commit=False)
            historial.usuario = request.user
            historial.save()
            return redirect('historial')
    else:
        form = HistorialReparacionForm()
    return render(request, 'agregar_historial.html', {'form': form})

<<<<<<< HEAD

@login_required
@solo_proveedor
=======
@login_required
>>>>>>> 4cc0a66421101aae7c2dd4e38f43493505931efb
def editar_historial(request, pk):
    historial = get_object_or_404(HistorialReparacion, pk=pk, usuario=request.user)
    if request.method == 'POST':
        form = HistorialReparacionForm(request.POST, instance=historial)
        if form.is_valid():
            form.save()
            return redirect('historial')
    else:
        form = HistorialReparacionForm(instance=historial)
    return render(request, 'editar_historial.html', {'form': form})

<<<<<<< HEAD

@login_required
@solo_proveedor
=======
@login_required
>>>>>>> 4cc0a66421101aae7c2dd4e38f43493505931efb
def eliminar_historial(request, pk):
    historial = get_object_or_404(HistorialReparacion, pk=pk, usuario=request.user)
    if request.method == 'POST':
        historial.delete()
        return redirect('historial')
    return render(request, 'eliminar_historial.html', {'historial': historial})

<<<<<<< HEAD

# ============================================
# VISTAS DE DETALLE (Públicas)
# ============================================
def detalle_taller(request, pk):
    taller = get_object_or_404(Taller, pk=pk)

    resenas = Resena.objects.filter(taller=taller)
    promedio = resenas.aggregate(Avg('calificacion'))['calificacion__avg']

    return render(request, 'detalle_taller.html', {
        'taller': taller,
        'resenas': resenas,
        'promedio': promedio
    })

def detalle_lavadero(request, pk):
    lavadero = get_object_or_404(Lavadero, pk=pk)

    resenas = Resena.objects.filter(lavadero=lavadero)
    promedio = resenas.aggregate(Avg('calificacion'))['calificacion__avg']

    return render(request, 'detalle_lavadero.html', {
        'lavadero': lavadero,
        'resenas': resenas,
        'promedio': promedio
    })
=======
def detalle_taller(request, pk):
    taller = get_object_or_404(Taller, pk=pk)
    return render(request, 'detalle_taller.html', {'taller': taller})

def detalle_lavadero(request, pk):
    lavadero = get_object_or_404(Lavadero, pk=pk)
    return render(request, 'detalle_lavadero.html', {'lavadero': lavadero})

>>>>>>> 4cc0a66421101aae7c2dd4e38f43493505931efb

def juego(request):
    return render(request, 'juego.html')

<<<<<<< HEAD

# gestion

@login_required
def editar_perfil(request):
    """Editar datos del perfil (nombre, email, teléfono)"""
    if request.method == 'POST':
        user = request.user
        
        # Actualizar datos
        user.nombre = request.POST.get('nombre')
        user.email = request.POST.get('email')
        user.telefono = request.POST.get('telefono')
        
        try:
            user.save()
            # Redirigir según el rol
            if user.es_proveedor():
                return redirect('perfil_proveedor')
            else:
                return redirect('home')
        except Exception as e:
            # Manejar errores (email o teléfono duplicado)
            return redirect('home')
    
    return redirect('home')


@login_required
def cambiar_password(request):
    """Cambiar contraseña del usuario"""
    
    if request.method == 'POST':
        form = PasswordChangeForm(request.user, request.POST)
        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)  # Mantener la sesión activa
            return redirect('password_change_done')
    else:
        form = PasswordChangeForm(request.user)
    
    return render(request, 'perfil/cambiar_password.html', {'form': form})


@login_required
def password_change_done(request):
    """Confirmación de cambio de contraseña"""
    return render(request, 'perfil/password_change_done.html')


@login_required
def eliminar_cuenta(request):
    """Eliminar cuenta del usuario"""
    if request.method == 'POST':
        password = request.POST.get('password')
        
        # Verificar contraseña antes de eliminar
        from django.contrib.auth import authenticate
        user = authenticate(username=request.user.email, password=password)
        
        if user is not None:
            # Eliminar usuario y sus datos relacionados
            user.delete()
            return redirect('cuenta_eliminada')
        else:
            # Contraseña incorrecta
            return render(request, 'perfil/eliminar_cuenta.html', {
                'error': 'Contraseña incorrecta'
            })
    
    return render(request, 'perfil/eliminar_cuenta.html')


def cuenta_eliminada(request):
    """Confirmación de cuenta eliminada"""
    return render(request, 'perfil/cuenta_eliminada.html')


# ============================================
# LOGIN CON GOOGLE
# ============================================

@csrf_exempt
def login_google(request):
    if request.method != "POST":
        return JsonResponse({"error": "Método no permitido"}, status=405)

    try:
        body = json.loads(request.body)
        token_google = body.get("token_google")

        if not token_google:
            return JsonResponse({"error": "Token de Google requerido"}, status=400)

        CLIENT_ID = '176438599822-mlsbm7t3scnmrb2n2esa4qmh87uf2f2.apps.googleusercontent.com'
        
        idinfo = id_token.verify_oauth2_token(
            token_google, 
            requests.Request(), 
            CLIENT_ID
        )
        
        email = idinfo.get('email')
        nombre = idinfo.get('name', '')
        
        if not email:
            return JsonResponse({"error": "Email no proporcionado por Google"}, status=400)
        
        from django.contrib.auth import get_user_model
        User = get_user_model()
        
        user, created = User.objects.get_or_create(
            email=email,
            defaults={
                'nombre': nombre,
                'is_active': True,
                'rol': 'usuario'  # ✅ Por defecto es usuario
            }
        )
        
        
        refresh = RefreshToken.for_user(user)
        
        return JsonResponse({
            'tokens': {
                'access': str(refresh.access_token),
                'refresh': str(refresh)
            },
            'user': {
                'id': user.id,
                'email': user.email,
                'nombre': user.nombre,
                'rol': user.rol
            }
        }, status=200)
        
    except ValueError as e:
        return JsonResponse({"error": f"Token inválido: {str(e)}"}, status=401)
    except Exception as e:
        return JsonResponse({"error": f"Error del servidor: {str(e)}"}, status=500)
    
    
    
   
@login_required
@solo_usuario
def mapa(request):
    talleres = Taller.objects.exclude(latitud__isnull=True, longitud__isnull=True)
    lavaderos = Lavadero.objects.exclude(latitud__isnull=True, longitud__isnull=True)

    context = {
        'talleres': talleres,
        'lavaderos': lavaderos,
    }
    return render(request, 'mapa.html', context)







def lavaderos(request):
    lavaderos = Lavadero.objects.all()
    return render(request, 'lavaderos.html', {
        'lavaderos': lavaderos
    })
    
    
    
from .models import Taller

def talleres(request):
    talleres = Taller.objects.all()
    return render(request, 'talleres.html', {
        'talleres': talleres
    })


from django.http import JsonResponse
from .models import Cita

def historial_api(request):
    citas = Cita.objects.all().order_by('-fecha')

    data = []
    for c in citas:
        data.append({
            "id": c.id,
            "nombre_negocio": c.nombre_negocio,
            "fecha": c.fecha.strftime("%Y-%m-%d"),
            "hora": c.hora.strftime("%H:%M"),
            "servicio": c.servicio,
            "estado": c.estado,
        })

    return JsonResponse(data, safe=False)


from rest_framework.viewsets import ModelViewSet
from .models import HistorialReparacion
from .serializers import HistorialReparacionSerializer

class HistorialReparacionViewSet(ModelViewSet):
    serializer_class = HistorialReparacionSerializer

    def get_queryset(self):
        return HistorialReparacion.objects.all().order_by('-fecha')






@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def eliminar_cuenta_api(request):
    password = (
        request.data.get('password') or
        request.query_params.get('password')
    )

    if not password:
        return Response({"error": "Contraseña requerida"}, status=400)

    user = request.user

    if not user.check_password(password):
        return Response({"error": "Contraseña incorrecta"}, status=400)

    user.delete()
    return Response({"message": "Cuenta eliminada correctamente"})





class RegisterView(APIView):
    def post(self, request):
        serializer = RegisterSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Usuario creado"}, status=status.HTTP_201_CREATED)

        print(serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)




class EliminarCuentaView(APIView):
    permission_classes = [IsAuthenticated]

    def delete(self, request):
        request.user.delete()
        return Response(
            {"message": "Cuenta eliminada correctamente"},
            status=status.HTTP_200_OK
        )

# ============================================
# VISTAS PARA LA API REST (App Móvil)
# ============================================

class TallerListAPI(generics.ListAPIView):
    queryset = Taller.objects.all()
    serializer_class = TallerSerializer
    permission_classes = [permissions.AllowAny]


class LavaderoListAPI(generics.ListAPIView):
    queryset = Lavadero.objects.all()
    serializer_class = LavaderoSerializer
    permission_classes = [permissions.AllowAny]

class CitaListCreateAPI(generics.ListCreateAPIView):
    serializer_class = CitaSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Cita.objects.filter(
            usuario=self.request.user
        ).order_by('-fecha', '-hora')

    def perform_create(self, serializer):
        usuario = self.request.user
        data = self.request.data

        taller_id = data.get("taller")
        lavadero_id = data.get("lavadero")

        if not taller_id and not lavadero_id:
            raise PermissionDenied("Debe indicar taller o lavadero")

        if taller_id:
            taller = get_object_or_404(Taller, id=taller_id)
            serializer.save(usuario=usuario, taller=taller)
        else:
            lavadero = get_object_or_404(Lavadero, id=lavadero_id)
            serializer.save(usuario=usuario, lavadero=lavadero)        


class CompletarCitaAPI(APIView):
    permission_classes = [IsAuthenticated]

    def put(self, request, pk):
        cita = get_object_or_404(Cita, pk=pk)

        if cita.taller and cita.taller.usuario != request.user:
            raise PermissionDenied
        if cita.lavadero and cita.lavadero.usuario != request.user:
            raise PermissionDenied

        cita.estado = "completada"
        cita.comentario_taller = request.data.get("comentario_taller", "")
        cita.save()

        return Response({"ok": True})



class CitaListAPI(generics.ListAPIView):
    serializer_class = CitaSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Cita.objects.filter(usuario=self.request.user)        



class CitaDetailAPI(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = CitaSerializer
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Cita.objects.filter(usuario=self.request.user)
    
    



class HistorialListAPI(generics.ListAPIView):
    serializer_class = HistorialReparacionSerializer
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return HistorialReparacion.objects.filter(usuario=self.request.user)
=======
>>>>>>> 4cc0a66421101aae7c2dd4e38f43493505931efb
