from django import forms
from .models import UsuarioPersonalizado
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.forms import AuthenticationForm
from .models import HistorialReparacion
from .models import Cita
<<<<<<< HEAD
from .models import Taller, Lavadero,Resena


class RegisterUserForm(UserCreationForm):

    ROLES = [
        ('usuario', 'Usuario   -  Busco servicios'),
        ('proveedor', 'Proveedor -  Tengo un taller'),
    ]

    rol = forms.ChoiceField(
        choices=ROLES,
        widget=forms.RadioSelect(attrs={'class': 'rol-radio'}),
        label='Tipo de cuenta',
        initial='usuario'
    )

=======


class RegisterUserForm(UserCreationForm):
>>>>>>> 4cc0a66421101aae7c2dd4e38f43493505931efb
    class Meta:
        model = UsuarioPersonalizado
        fields = ('nombre', 'email', 'telefono', 'password1', 'password2')
        labels = {
            'nombre': 'Nombre completo',
            'email': 'Correo electrónico',
            'telefono': 'Teléfono',
            'password1': 'Contraseña',
            'password2': 'Confirmar contraseña'
        }
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'id': 'id_nombre'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'id': 'id_email'}),
            'telefono': forms.TextInput(attrs={'class': 'form-control', 'id': 'id_telefono'}),
        }

    # estilos para las password

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['password1'].widget.attrs.update({'class': 'form-control', 'id': 'id_password1'})
        self.fields['password2'].widget.attrs.update({'class': 'form-control', 'id': 'id_password2'})

        self.fields['password1'].label = "Contraseña"
        self.fields['password2'].label = "Confirmar contraseña"

    def clean_password2(self):
        password1 = self.cleaned_data.get("password1")
        password2 = self.cleaned_data.get("password2")
        if password1 and password2 and password1 != password2:
            raise forms.ValidationError("No coinciden las contraseñas. Por favor ingrese de nuevo.")
        return password2
    
    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data["password1"])
<<<<<<< HEAD
        user.rol = self.cleaned_data.get('rol', 'usuario')
=======
>>>>>>> 4cc0a66421101aae7c2dd4e38f43493505931efb
        if commit:
            user.save()
        return user

# cambie el login que tenian porque era un poco menos practico que usar una funcion de django, la vi en un video y es mas facil que usar el forms.Form

class LoginForm(AuthenticationForm):

    #estilos

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].widget.attrs.update({'class': 'form-control'})
        self.fields['password'].widget.attrs.update({'class': 'form-control'})
        
    
class CitaForm(forms.ModelForm):
    class Meta:
        model = Cita
<<<<<<< HEAD
        fields = [ 'fecha', 'hora', 'descripcion']
=======
        fields = ['nombre_taller', 'fecha', 'hora', 'descripcion']
>>>>>>> 4cc0a66421101aae7c2dd4e38f43493505931efb
        widgets = {
            'fecha': forms.DateInput(attrs={'type': 'date'}),
            'hora': forms.TimeInput(attrs={'type': 'time'}),
        }

class HistorialReparacionForm(forms.ModelForm):
    class Meta:
        model = HistorialReparacion
        fields = ['taller', 'fecha', 'descripcion']
        widgets = {
            'descripcion': forms.Textarea(attrs={'rows': 4}),
<<<<<<< HEAD
            'fecha': forms.DateInput(attrs={'type': 'date'}),
            'hora': forms.TimeInput(attrs={'type': 'time'}),
        }


class TallerForm(forms.ModelForm):
    """Formulario para crear/editar talleres"""
    class Meta:
        model = Taller
        fields = ['nombre', 'direccion', 'telefono', 'hora_apertura', 'hora_cierre', 
                  'descripcion', 'imagen', 'latitud', 'longitud']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre del taller'}),
            'direccion': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Dirección completa'}),
            'telefono': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Teléfono de contacto'}),
            'hora_apertura': forms.TimeInput(attrs={'type': 'time', 'class': 'form-control'}),
            'hora_cierre': forms.TimeInput(attrs={'type': 'time', 'class': 'form-control'}),
            'descripcion': forms.Textarea(attrs={'rows': 4, 'class': 'form-control', 'placeholder': 'Describe los servicios que ofreces...'}),
            'imagen': forms.FileInput(attrs={'class': 'form-control', 'accept': 'image/*'}),
            'latitud': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.000001', 'placeholder': 'Ej: 2.441234'}),
            'longitud': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.000001', 'placeholder': 'Ej: -76.606331'}),
        }


class LavaderoForm(forms.ModelForm):
    """Formulario para crear/editar lavaderos"""
    class Meta:
        model = Lavadero
        fields = ['nombre', 'direccion', 'telefono', 'hora_apertura', 'hora_cierre', 
                  'descripcion', 'imagen', 'latitud', 'longitud']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre del lavadero'}),
            'direccion': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Dirección completa'}),
            'telefono': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Teléfono de contacto'}),
            'hora_apertura': forms.TimeInput(attrs={'type': 'time', 'class': 'form-control'}),
            'hora_cierre': forms.TimeInput(attrs={'type': 'time', 'class': 'form-control'}),
            'descripcion': forms.Textarea(attrs={'rows': 4, 'class': 'form-control', 'placeholder': 'Describe los servicios que ofreces...'}),
            'imagen': forms.FileInput(attrs={'class': 'form-control', 'accept': 'image/*'}),
            'latitud': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.000001', 'placeholder': 'Ej: 2.441234'}),
            'longitud': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.000001', 'placeholder': 'Ej: -76.606331'}),
        }
        



class ResenaForm(forms.ModelForm):
    class Meta:
        model = Resena
        fields = ['calificacion', 'comentario']
        widgets = {
            'calificacion': forms.RadioSelect(
                choices=[(i, f"{i} ⭐") for i in range(1, 6)]
            ),
            'comentario': forms.Textarea(attrs={
                'rows': 3,
                'placeholder': 'Escribe tu experiencia...'
            })
        }
=======
        }


>>>>>>> 4cc0a66421101aae7c2dd4e38f43493505931efb
