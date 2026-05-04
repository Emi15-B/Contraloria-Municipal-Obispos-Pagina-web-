from django.contrib import admin
from .models import Noticia

@admin.register(Noticia)
class NoticiaAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'fecha_publicacion', 'imagen')
    list_filter = ('fecha_publicacion',)
    search_fields = ('titulo', 'contenido')