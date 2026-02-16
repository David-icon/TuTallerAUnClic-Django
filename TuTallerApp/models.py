from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin, BaseUserManager
from django.conf import settings
from django.db import models
<<<<<<< HEAD
from django.db.models import Avg
=======
>>>>>>> 4cc0a66421101aae7c2dd4e38f43493505931efb

# ==========================================
# SISTEMA DE AUTENTICACIÓN PERSONALIZADO
# ==========================================

# Manager personalizado para crear usuarios
class UsuarioPerzonalizadoManager(BaseUserManager):
    """
    Maneja la creación de usuarios normales y superusuarios
    """
    def create_user(self, email, password=None, **extra_fields):
<<<<<<< HEAD
        if not email:
            raise ValueError("El email es obligatorio")

        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save()
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        """Crea un superusuario (admin)"""
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('rol', 'admin')  # ✅ NUEVO: Asignar rol admin

=======
        """Crea un usuario normal"""
        if not email:
            raise ValueError('El correo electrónico es obligatorio')
        
        email = self.normalize_email(email)  # Normaliza el email (minúsculas, etc)
        usuario = self.model(email=email, **extra_fields)
        usuario.set_password(password)  # Encripta la contraseña
        usuario.save()
        return usuario
    
    def create_superuser(self, email, password=None, **extra_fields):
        """Crea un superusuario (admin)"""
        extra_fields.setdefault('is_staff', True)  # Puede entrar al admin
        extra_fields.setdefault('is_superuser', True)  # Tiene todos los permisos

        # Validación obligatoria para superusuarios
>>>>>>> 4cc0a66421101aae7c2dd4e38f43493505931efb
        if extra_fields.get('is_staff') is not True:
            raise ValueError('El superusuario debe tener is_staff=True.')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('El superusuario debe tener is_superuser=True.')

        return self.create_user(email, password, **extra_fields)

# Modelo de Usuario Personalizado
class UsuarioPersonalizado(AbstractBaseUser, PermissionsMixin):
    """
    Usuario personalizado que usa EMAIL en vez de username para login
    """
<<<<<<< HEAD
    # ✅ NUEVO: Opciones de roles
    ROL_CHOICES = [
        ('usuario', 'Usuario'),
        ('proveedor', 'Proveedor'),
        ('admin', 'Administrador'),
    ]
    
    nombre = models.CharField('Nombre completo', max_length=100)
    email = models.EmailField('Correo Electronico', unique=True)
    telefono = models.CharField('Telefono', max_length=10, unique=True)
    
    # ✅ NUEVO: Campo de rol
    rol = models.CharField(
        'Rol',
        max_length=20,
        choices=ROL_CHOICES,
        default='usuario'
    )

    is_staff = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    date_joined = models.DateTimeField(auto_now_add=True)

    objects = UsuarioPerzonalizadoManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['nombre', 'telefono']

    def __str__(self):
        return f"{self.email} ({self.get_rol_display()})"
    
    # ✅ NUEVO: Métodos helper para verificar roles
    def es_usuario(self):
        return self.rol == 'usuario'
    
    def es_proveedor(self):
        return self.rol == 'proveedor'
    
    def es_admin(self):
        return self.rol == 'admin' or self.is_superuser
=======
    nombre = models.CharField('Nombre completo', max_length=100)
    email = models.EmailField('Correo Electronico', unique=True)  # Campo único para login
    telefono = models.CharField('Telefono', max_length=10, unique=True)

    is_staff = models.BooleanField(default=False)  # ¿Puede entrar al admin?
    is_active = models.BooleanField(default=True)  # ¿Está activo?
    date_joined = models.DateTimeField(auto_now_add=True)  # Fecha de registro

    objects = UsuarioPerzonalizadoManager()  # Usa el manager personalizado

    USERNAME_FIELD = 'email'  # Campo para hacer login
    REQUIRED_FIELDS = ['nombre', 'telefono']  # Campos requeridos al crear superuser

    def __str__(self):
        return self.email
>>>>>>> 4cc0a66421101aae7c2dd4e38f43493505931efb

# ==========================================
# MODELOS UNIFICADOS (WEB + API MÓVIL)
# ==========================================

<<<<<<< HEAD
=======
# Servicios (compartido entre talleres y lavaderos)
>>>>>>> 4cc0a66421101aae7c2dd4e38f43493505931efb
class Servicio(models.Model):
    """Servicios que pueden ofrecer talleres y lavaderos"""
    nombre = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.nombre

<<<<<<< HEAD
=======
# Talleres (usado para WEB y API MÓVIL)
>>>>>>> 4cc0a66421101aae7c2dd4e38f43493505931efb
class Taller(models.Model):
    """Talleres - Usado tanto en web como en app móvil"""
    nombre = models.CharField(max_length=150)
    direccion = models.CharField(max_length=250)
    telefono = models.CharField(max_length=20)
    hora_apertura = models.TimeField(default='08:00:00')
    hora_cierre = models.TimeField(default='18:00:00')
    descripcion = models.TextField()
<<<<<<< HEAD
    imagen = models.ImageField(upload_to='talleres/')
    
    latitud = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    longitud = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    
    servicios = models.ManyToManyField('Servicio', related_name="talleres", blank=True)
    
    puntaje = models.DecimalField(max_digits=2,decimal_places=1,default=0)

    
    # ✅ MODIFICADO: Un proveedor = Un negocio (unique=True)
    usuario = models.OneToOneField(
        settings.AUTH_USER_MODEL, 
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        limit_choices_to={'rol': 'proveedor'},
        related_name='taller_propio'
=======
    imagen = models.ImageField(upload_to='talleres/', null=True, blank=True)
    
    # Relación con servicios (para la app móvil)
    servicios = models.ManyToManyField('Servicio', related_name="talleres", blank=True)
    
    # Usuario opcional (puede ser null si se crea desde móvil)
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        on_delete=models.CASCADE,
        null=True,
        blank=True
>>>>>>> 4cc0a66421101aae7c2dd4e38f43493505931efb
    )

    def __str__(self):
        return self.nombre
<<<<<<< HEAD
    
    class Meta:
        verbose_name = 'Taller'
        verbose_name_plural = 'Talleres'

=======

# Lavaderos (usado para WEB y API MÓVIL)
>>>>>>> 4cc0a66421101aae7c2dd4e38f43493505931efb
class Lavadero(models.Model):
    """Lavaderos - Usado tanto en web como en app móvil"""
    nombre = models.CharField(max_length=150)
    direccion = models.CharField(max_length=250)
    telefono = models.CharField(max_length=20)
    hora_apertura = models.TimeField(default='08:00:00')
    hora_cierre = models.TimeField(default='18:00:00')
    descripcion = models.TextField()
<<<<<<< HEAD
    imagen = models.ImageField(upload_to='lavaderos/')
    
    latitud = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    longitud = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    
    servicios = models.ManyToManyField('Servicio', related_name="lavaderos", blank=True)
    
    puntaje = models.DecimalField(max_digits=2,decimal_places=1,default=0)
    
    
    # ✅ MODIFICADO: Un proveedor = Un negocio (unique=True)
    usuario = models.OneToOneField(
        settings.AUTH_USER_MODEL, 
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        limit_choices_to={'rol': 'proveedor'},
        related_name='lavadero_propio'
    )

    def __str__(self):
        return self.nombre
    
    class Meta:
        verbose_name = 'Lavadero'
        verbose_name_plural = 'Lavaderos'

class Cita(models.Model):
    """Citas - Web y App"""

    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
=======
    imagen = models.ImageField(upload_to='lavaderos/', null=True, blank=True)
    
    # Relación con servicios (para la app móvil)
    servicios = models.ManyToManyField('Servicio', related_name="lavaderos", blank=True)
    
    # Usuario opcional (puede ser null si se crea desde móvil)
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
>>>>>>> 4cc0a66421101aae7c2dd4e38f43493505931efb
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

<<<<<<< HEAD
    # Para usuarios NO registrados
    nombre_usuario = models.CharField(max_length=100, blank=True, null=True)
    telefono_usuario = models.CharField(max_length=20, blank=True, null=True)

    # ✅ RELACIONES REALES (CLAVE)
    taller = models.ForeignKey(
        Taller, on_delete=models.CASCADE,
        null=True, blank=True
    )
    lavadero = models.ForeignKey(
        Lavadero, on_delete=models.CASCADE,
        null=True, blank=True
    )

    fecha = models.DateField()
    hora = models.TimeField()
    descripcion = models.TextField(blank=True)

=======
    def __str__(self):
        return self.nombre

# Citas (usado para WEB y API MÓVIL)
class Cita(models.Model):
    """Citas - Usado tanto en web como en app móvil"""
    # Usuario opcional (null si se crea desde móvil sin auth)
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )
    
    # Nombre del usuario (para citas desde móvil sin registro)
    nombre_usuario = models.CharField(max_length=100, blank=True, null=True)
    
    # Teléfono del usuario (para contacto desde móvil)
    telefono_usuario = models.CharField(max_length=20, blank=True, null=True)
    
    nombre_taller = models.CharField(max_length=100)
    fecha = models.DateField()
    hora = models.TimeField()
    descripcion = models.TextField(blank=True)
    
    # Estado de la cita (para seguimiento)
>>>>>>> 4cc0a66421101aae7c2dd4e38f43493505931efb
    estado = models.CharField(
        max_length=20,
        choices=[
            ("pendiente", "Pendiente"),
            ("confirmada", "Confirmada"),
            ("cancelada", "Cancelada"),
<<<<<<< HEAD
            ("completada", "Completada"),
=======
>>>>>>> 4cc0a66421101aae7c2dd4e38f43493505931efb
        ],
        default="pendiente"
    )

<<<<<<< HEAD
    comentario_taller = models.TextField(blank=True, null=True)

    def __str__(self):
        negocio = self.taller or self.lavadero
        nombre_negocio = negocio.nombre if negocio else "Sin negocio"

        if self.usuario:
            return f"{self.usuario.email} - {nombre_negocio} - {self.fecha}"
        return f"{self.nombre_usuario} - {nombre_negocio} - {self.fecha}"
   

=======
    def __str__(self):
        if self.usuario:
            return f"{self.usuario.email} - {self.nombre_taller} - {self.fecha} {self.hora}"
        else:
            return f"{self.nombre_usuario} - {self.nombre_taller} - {self.fecha} {self.hora}"

# Historial de reparaciones
>>>>>>> 4cc0a66421101aae7c2dd4e38f43493505931efb
class HistorialReparacion(models.Model):
    """Historial de reparaciones del usuario"""
    usuario = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, null=True, blank=True)
    nombre_usuario = models.CharField(max_length=100, blank=True, null=True)
    taller = models.CharField(max_length=100)
    fecha = models.DateField() 
    descripcion = models.TextField()

    def __str__(self):
        return f"{self.taller} - {self.fecha}"

<<<<<<< HEAD



class Resena(models.Model):
    usuario = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    cita = models.OneToOneField(
        'Cita',
        on_delete=models.CASCADE,
        related_name='resena'
    )

    taller = models.ForeignKey('Taller', null=True, blank=True, on_delete=models.CASCADE)
    lavadero = models.ForeignKey('Lavadero', null=True, blank=True, on_delete=models.CASCADE)

    calificacion = models.IntegerField(choices=[(i, i) for i in range(1, 6)])
    comentario = models.TextField()
    fecha = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['usuario', 'taller'],
                name='unique_resena_usuario_taller'
            ),
            models.UniqueConstraint(
                fields=['usuario', 'lavadero'],
                name='unique_resena_usuario_lavadero'
            )
        ]

    def save(self, *args, **kwargs):
        # 1️⃣ Guardar la reseña primero
        super().save(*args, **kwargs)

        # 2️⃣ Proteger acceso a la cita
        if self.cita:
            self.cita.estado = "completada"
            self.cita.save()

        # 3️⃣ Actualizar puntaje del taller
        if self.taller:
            promedio = Resena.objects.filter(
                taller=self.taller
            ).aggregate(
                Avg("calificacion")
            )["calificacion__avg"] or 0

            self.taller.puntaje = round(promedio, 1)
            self.taller.save()

        # 4️⃣ Actualizar puntaje del lavadero
        if self.lavadero:
            promedio = Resena.objects.filter(
                lavadero=self.lavadero
            ).aggregate(
                Avg("calificacion")
            )["calificacion__avg"] or 0

            self.lavadero.puntaje = round(promedio, 1)
            self.lavadero.save()
=======
# Reseñas (para la app móvil)
class Reseña(models.Model):
    """Reseñas que dejan los usuarios en la app móvil"""
    usuario = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, null=True, blank=True)
    nombre_usuario = models.CharField(max_length=100, blank=True, null=True)
    nombre_taller = models.CharField(max_length=100)
    comentario = models.TextField()
    calificacion = models.IntegerField(choices=[(i, i) for i in range(1, 6)], default=5)  # 1-5 estrellas
    fecha = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        nombre = self.usuario.nombre if self.usuario else self.nombre_usuario
        return f"{nombre} - {self.nombre_taller} - {self.calificacion}⭐"
    
>>>>>>> 4cc0a66421101aae7c2dd4e38f43493505931efb
