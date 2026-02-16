"""
Django settings for TuTallerAUnClic project.
"""

from pathlib import Path
from datetime import timedelta

<<<<<<< HEAD
# ============================================
# CONFIGURACIÓN DE EMAIL PARA RECUPERACIÓN DE CONTRASEÑA
# ============================================

# Para desarrollo (usa la consola)
# EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'


EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'oscarjulian357@gmail.com' 
EMAIL_HOST_PASSWORD = 'qdfw vpnc gzgu awsn'  
DEFAULT_FROM_EMAIL = 'Tu Taller a un Clic <oscarjulian357@gmail.com>'


=======
>>>>>>> 4cc0a66421101aae7c2dd4e38f43493505931efb
# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = 'django-insecure-&4j87rq-zeu7#qv06k$o18(xk#h#-kg-3*osc)o1!gw^85*rz3'

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = True

<<<<<<< HEAD
ALLOWED_HOSTS = [ '127.0.0.1',
    'localhost',
    'unthinkingly-unsoporiferous-brentley.ngrok-free.dev',]
=======
ALLOWED_HOSTS = ['*']
>>>>>>> 4cc0a66421101aae7c2dd4e38f43493505931efb

# Usuario personalizado
AUTH_USER_MODEL = 'TuTallerApp.UsuarioPersonalizado'

# Para el login web
LOGIN_URL = '/login/'
LOGIN_REDIRECT_URL = '/'

# Application definition
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'TuTallerApp',
    'rest_framework',
    'rest_framework_simplejwt',  # ✅ NUEVO: Para autenticación JWT
    'corsheaders',  # ✅ NUEVO: Para permitir conexiones desde la app móvil
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'corsheaders.middleware.CorsMiddleware',  # ✅ NUEVO: Debe estar ANTES de CommonMiddleware
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'TuTallerAUnClic.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'TuTallerAUnClic.wsgi.application'

# Database
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
<<<<<<< HEAD
        'NAME': 'tutalleraunclic',
=======
        'NAME': 'tutalleraunclic1',
>>>>>>> 4cc0a66421101aae7c2dd4e38f43493505931efb
        'USER': 'root',
        'PASSWORD': '',
        'HOST': 'localhost',
        'PORT': '',
    }
}

# Password validation
AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]

# Internationalization
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True

# Static files (CSS, JavaScript, Images)
<<<<<<< HEAD
STATIC_URL = '/static/'
=======
STATIC_URL = 'static/'
>>>>>>> 4cc0a66421101aae7c2dd4e38f43493505931efb

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

import os

STATICFILES_DIRS = [
    os.path.join(BASE_DIR, 'TuTallerApp', 'static'),
]

MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

# ============================================
# ✅ CONFIGURACIÓN NUEVA PARA LA API MÓVIL
# ============================================

# Configuración de Django REST Framework
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': (
<<<<<<< HEAD
        'rest_framework_simplejwt.authentication.JWTAuthentication',
    ),
    'DEFAULT_PERMISSION_CLASSES': (
        'rest_framework.permissions.IsAuthenticated',
    ),
}


=======
        'rest_framework_simplejwt.authentication.JWTAuthentication',  # Autenticación con JWT
    ),
    'DEFAULT_PERMISSION_CLASSES': (
        'rest_framework.permissions.AllowAny',  # Por defecto permite acceso sin auth (lo cambiamos por endpoint)
    ),
}

>>>>>>> 4cc0a66421101aae7c2dd4e38f43493505931efb
# Configuración de JWT (tokens de autenticación)
SIMPLE_JWT = {
    'ACCESS_TOKEN_LIFETIME': timedelta(days=7),  # Token válido por 7 días
    'REFRESH_TOKEN_LIFETIME': timedelta(days=30),  # Refresh token válido por 30 días
    'ROTATE_REFRESH_TOKENS': True,
    'BLACKLIST_AFTER_ROTATION': True,
    'AUTH_HEADER_TYPES': ('Bearer',),
}

# Configuración de CORS (permitir que la app móvil se conecte)
CORS_ALLOW_ALL_ORIGINS = True  # ⚠️ Solo para desarrollo. En producción, especifica los orígenes permitidos

# Si quieres ser más específico en producción:
# CORS_ALLOWED_ORIGINS = [
#     "http://localhost:3000",
#     "http://192.168.1.100:8000",
<<<<<<< HEAD
# ]


AUTHENTICATION_BACKENDS = [
    'django.contrib.auth.backends.ModelBackend',
]
=======
# ]
>>>>>>> 4cc0a66421101aae7c2dd4e38f43493505931efb
