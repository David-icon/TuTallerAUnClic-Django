from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from rest_framework_simplejwt.tokens import RefreshToken
<<<<<<< HEAD

from .models import UsuarioPersonalizado
from django.contrib.auth import authenticate, get_user_model

User = get_user_model()


=======
from django.contrib.auth import authenticate
from .models import UsuarioPersonalizado
>>>>>>> 4cc0a66421101aae7c2dd4e38f43493505931efb

@api_view(['POST'])
@permission_classes([AllowAny])
def register_api(request):
<<<<<<< HEAD

    print("📥 DATA RECIBIDA:", request.data)

=======
    """
    Endpoint para registrar un nuevo usuario desde la app móvil
    POST /api/auth/register/
    Body: {
        "nombre": "Juan Pérez",
        "email": "juan@example.com",
        "telefono": "3001234567",
        "password": "mipassword123"
    }
    """
>>>>>>> 4cc0a66421101aae7c2dd4e38f43493505931efb
    nombre = request.data.get('nombre')
    email = request.data.get('email')
    telefono = request.data.get('telefono')
    password = request.data.get('password')

<<<<<<< HEAD
    print("📌 nombre:", nombre)
    print("📌 email:", email)
    print("📌 telefono:", telefono)
    print("📌 password:", password)

    if not all([nombre, email, telefono, password]):
        print("❌ FALTAN CAMPOS")
=======
    # Validaciones
    if not all([nombre, email, telefono, password]):
>>>>>>> 4cc0a66421101aae7c2dd4e38f43493505931efb
        return Response(
            {'error': 'Todos los campos son obligatorios'},
            status=status.HTTP_400_BAD_REQUEST
        )

<<<<<<< HEAD
    if UsuarioPersonalizado.objects.filter(email=email).exists():
        print("❌ EMAIL YA EXISTE")
=======
    # Verificar si el email ya existe
    if UsuarioPersonalizado.objects.filter(email=email).exists():
>>>>>>> 4cc0a66421101aae7c2dd4e38f43493505931efb
        return Response(
            {'error': 'El email ya está registrado'},
            status=status.HTTP_400_BAD_REQUEST
        )

<<<<<<< HEAD
    if UsuarioPersonalizado.objects.filter(telefono=telefono).exists():
        print("❌ TELEFONO YA EXISTE")
=======
    # Verificar si el teléfono ya existe
    if UsuarioPersonalizado.objects.filter(telefono=telefono).exists():
>>>>>>> 4cc0a66421101aae7c2dd4e38f43493505931efb
        return Response(
            {'error': 'El teléfono ya está registrado'},
            status=status.HTTP_400_BAD_REQUEST
        )

    try:
<<<<<<< HEAD
=======
        # Crear el usuario
>>>>>>> 4cc0a66421101aae7c2dd4e38f43493505931efb
        usuario = UsuarioPersonalizado.objects.create_user(
            email=email,
            password=password,
            nombre=nombre,
            telefono=telefono
        )

<<<<<<< HEAD
=======
        # Generar tokens JWT
>>>>>>> 4cc0a66421101aae7c2dd4e38f43493505931efb
        refresh = RefreshToken.for_user(usuario)

        return Response({
            'message': 'Usuario registrado exitosamente',
<<<<<<< HEAD
=======
            'user': {
                'id': usuario.id,
                'nombre': usuario.nombre,
                'email': usuario.email,
                'telefono': usuario.telefono
            },
>>>>>>> 4cc0a66421101aae7c2dd4e38f43493505931efb
            'tokens': {
                'access': str(refresh.access_token),
                'refresh': str(refresh)
            }
        }, status=status.HTTP_201_CREATED)

    except Exception as e:
<<<<<<< HEAD
        print("🔥 EXCEPCIÓN:", str(e))
        return Response(
            {'error': str(e)},
=======
        return Response(
            {'error': f'Error al crear usuario: {str(e)}'},
>>>>>>> 4cc0a66421101aae7c2dd4e38f43493505931efb
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


<<<<<<< HEAD





=======
>>>>>>> 4cc0a66421101aae7c2dd4e38f43493505931efb
@api_view(['POST'])
@permission_classes([AllowAny])
def login_api(request):
    """
<<<<<<< HEAD
    Login con email y contraseña (Custom User sin username)

    POST /api/auth/login/
    Body:
    {
=======
    Endpoint para login desde la app móvil
    POST /api/auth/login/
    Body: {
>>>>>>> 4cc0a66421101aae7c2dd4e38f43493505931efb
        "email": "juan@example.com",
        "password": "mipassword123"
    }
    """
<<<<<<< HEAD

    email = request.data.get('email')
    password = request.data.get('password')

    # Validación básica
    if not email or not password:
        return Response(
            {"error": "Email y contraseña son obligatorios"},
            status=status.HTTP_400_BAD_REQUEST
        )

    # Autenticación DIRECTA por email
    usuario = authenticate(
        request,
        email=email,
        password=password
    )

    if usuario is None:
        return Response(
            {"error": "Credenciales incorrectas"},
=======
    email = request.data.get('email')
    password = request.data.get('password')

    # Validaciones
    if not email or not password:
        return Response(
            {'error': 'Email y contraseña son obligatorios'},
            status=status.HTTP_400_BAD_REQUEST
        )

    # Autenticar usuario
    usuario = authenticate(request, username=email, password=password)

    if usuario is None:
        return Response(
            {'error': 'Credenciales incorrectas'},
>>>>>>> 4cc0a66421101aae7c2dd4e38f43493505931efb
            status=status.HTTP_401_UNAUTHORIZED
        )

    # Generar tokens JWT
    refresh = RefreshToken.for_user(usuario)

    return Response({
<<<<<<< HEAD
        "message": "Login exitoso",
        "user": {
            "id": usuario.id,
            "nombre": getattr(usuario, "nombre", ""),
            "email": usuario.email,
            "telefono": getattr(usuario, "telefono", "")
        },
        "tokens": {
            "access": str(refresh.access_token),
            "refresh": str(refresh)
        }
    }, status=status.HTTP_200_OK)
=======
        'message': 'Login exitoso',
        'user': {
            'id': usuario.id,
            'nombre': usuario.nombre,
            'email': usuario.email,
            'telefono': usuario.telefono
        },
        'tokens': {
            'access': str(refresh.access_token),
            'refresh': str(refresh)
        }
    }, status=status.HTTP_200_OK)
>>>>>>> 4cc0a66421101aae7c2dd4e38f43493505931efb
