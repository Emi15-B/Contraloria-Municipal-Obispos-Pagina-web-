from django.contrib import admin
from .models import InformeGestion

@admin.register(InformeGestion)
class InformeGestionAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'ano', 'fecha_ejecucion', 'fecha_subida')
    readonly_fields = ('fecha_subida',)
    search_fields = ('titulo', 'descripcion')