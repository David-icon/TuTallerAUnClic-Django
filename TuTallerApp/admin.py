from django.contrib import admin

from .models import Taller
from .models import Lavadero




@admin.register(Taller)
class TallerAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'direccion', 'telefono', 'usuario')
    search_fields = ('nombre', 'direccion', 'telefono')
    list_filter = ('usuario',)

@admin.register(Lavadero)
class LavaderoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'direccion', 'telefono', 'usuario')
    search_fields = ('nombre', 'direccion', 'telefono')
    list_filter = ('usuario',)

    

 