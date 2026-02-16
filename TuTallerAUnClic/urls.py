"""
URL configuration for TuTallerAUnClic project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from TuTallerApp import views
from django.conf import settings
from django.conf.urls.static import static
<<<<<<< HEAD
from django.contrib.auth import views as auth_views 

urlpatterns = [
    path('admin/', admin.site.urls),

    path('password-reset/', 
         auth_views.PasswordResetView.as_view(
             template_name='password/password_reset.html',
             email_template_name='password/password_reset_email.html',
             subject_template_name='password/password_reset_subject.txt',
             success_url='/password-reset/done/'
         ), 
         name='password_reset'),
    
    path('password-reset/done/', 
         auth_views.PasswordResetDoneView.as_view(
             template_name='password/password_reset_done.html'
         ), 
         name='password_reset_done'),
    
    path('password-reset-confirm/<uidb64>/<token>/', 
         auth_views.PasswordResetConfirmView.as_view(
             template_name='password/password_reset_confirm.html',
             success_url='/password-reset-complete/'
         ), 
         name='password_reset_confirm'),
    
    path('password-reset-complete/', 
         auth_views.PasswordResetCompleteView.as_view(
             template_name='password/password_reset_complete.html'
         ), 
         name='password_reset_complete'),
    path('talleres/', views.listar_talleres, name='talleres'),
    path('lavaderos/', views.listar_lavaderos, name='lavaderos'),
    path('infoTaller/<int:pk>/', views.detalle_taller, name='detalle_taller'),
    path('infoLavadero/<int:pk>/', views.detalle_lavadero, name='detalle_lavadero'),
    path('juego/', views.juego, name='juego'),
    
    # ============================================
    # RUTAS PÚBLICAS
    # ============================================
    path('', views.home, name='home'),
=======

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    # path('register/', views.register, name='register'),
    # path('login/', views.CustomLoginView.as_view(), name='login'),
>>>>>>> 4cc0a66421101aae7c2dd4e38f43493505931efb
    path('login/', views.login_register_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('talleres/', views.listar_talleres, name='talleres'),
    path('lavaderos/', views.listar_lavaderos, name='lavaderos'),
<<<<<<< HEAD
    path('lavaderos/', views.lavaderos, name='lavaderos'),
    path('infoLavadero/<int:pk>/', views.detalle_lavadero, name='detalle_lavadero'),


    path('talleres/', views.talleres, name='talleres'),
    path('infoTaller/<int:pk>/', views.detalle_taller, name='detalle_taller'),
    path('juego/', views.juego, name='juego'),
    
    # ============================================
    # ✅ RUTAS PARA USUARIOS
    # ============================================
=======
>>>>>>> 4cc0a66421101aae7c2dd4e38f43493505931efb
    path('agendar/', views.agendar_cita, name='agendar_cita'),
    path('mis-citas/', views.mis_citas, name='mis_citas'),
    path('editar-cita/<int:cita_id>/', views.editar_cita, name='editar_cita'),
    path('cancelar-cita/<int:cita_id>/', views.cancelar_cita, name='cancelar_cita'),
<<<<<<< HEAD
    # HISTORIAL PARA USUARIO
    path('historial/', views.historial_usuario, name='historial_usuario'),
    # Historial usuario
    path('historial/editar/<int:pk>/', views.editar_historial_usuario, name='editar_historial_usuario'),
    path('historial/eliminar/<int:pk>/', views.eliminar_historial_usuario, name='eliminar_historial_usuario'),

    path( 'crear/<int:cita_id>/', views.crear_resena,name='crear_resena'),
    
    
    path('mapa/', views.mapa, name='mapa'),


    
    # ============================================
    # ✅ RUTAS PARA PROVEEDORES
    # ============================================
    # Dashboard (redirige al perfil)
    path('proveedor/dashboard/', views.perfil_proveedor, name='dashboard_proveedor'),
    
    # Perfil del negocio
    path('proveedor/perfil/', views.perfil_proveedor, name='perfil_proveedor'),
    path('proveedor/perfil/editar/', views.editar_perfil_proveedor, name='editar_perfil_proveedor'),
    
    # Crear negocio
    path('proveedor/crear-negocio/', views.crear_negocio, name='crear_negocio'),
    path('proveedor/crear-taller/', views.crear_taller, name='crear_taller'),
    path('proveedor/crear-lavadero/', views.crear_lavadero, name='crear_lavadero'),
    
    # Gestión de citas
    path('proveedor/citas/', views.citas_proveedor, name='citas_proveedor'),
    path('proveedor/citas/<int:cita_id>/confirmar/', views.confirmar_cita, name='confirmar_cita'),
    path('proveedor/citas/<int:cita_id>/cancelar/', views.cancelar_cita_proveedor, name='cancelar_cita_proveedor'),
    
    # Añadir reparaciones
    path('proveedor/agregar-reparacion/', views.agregar_reparacion, name='agregar_reparacion'),
    
    # Historial (solo proveedores)
    path('historial/', views.historial_view, name='historial'),
    path('historial/agregar/', views.agregar_historial, name='agregar_historial'),
    path('historial/<int:pk>/editar/', views.editar_historial_usuario, name='editar_historial'),
    path('historial/<int:pk>/eliminar/', views.eliminar_historial_usuario, name='eliminar_historial'),

    path('perfil/editar/', views.editar_perfil, name='editar_perfil'),
    path('perfil/cambiar-password/', views.cambiar_password, name='cambiar_password'),
    path('perfil/cambiar-password/done/', views.password_change_done, name='password_change_done'),
    path('perfil/eliminar-cuenta/', views.eliminar_cuenta, name='eliminar_cuenta'),
    path('perfil/cuenta-eliminada/', views.cuenta_eliminada, name='cuenta_eliminada'),
    
    
    # ============================================
    # API REST (App Móvil)
    # ============================================
       
    

  
    path(
        'api/eliminar-cuenta/',
        views.EliminarCuentaView.as_view(),
        name='eliminar-cuenta-api'
    ),

    path('api/', include('TuTallerApp.urls')),
]
=======
    path('historial/', views.historial_view, name='historial'),
    path('historial/agregar/', views.agregar_historial, name='agregar_historial'),
    path('infoTaller/<int:pk>/', views.detalle_taller, name='detalle_taller'),
    path('infoLavadero/<int:pk>/', views.detalle_lavadero, name='detalle_lavadero'),
    path('historial/<int:pk>/editar/', views.editar_historial, name='editar_historial'),
    path('historial/<int:pk>/eliminar/', views.eliminar_historial, name='eliminar_historial'),
    path('juego/', views.juego, name='juego'),
    path("api/", include("TuTallerApp.urls")),  # 👈 aquí conectas tu app
]+ static(settings.STATIC_URL, document_root=settings.STATICFILES_DIRS[0])

>>>>>>> 4cc0a66421101aae7c2dd4e38f43493505931efb
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATICFILES_DIRS[0])
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)