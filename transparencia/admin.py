from django.contrib import admin
from .models import CategoriaTransparencia, DocumentoTransparencia


@admin.register(CategoriaTransparencia)
class CategoriaTransparenciaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'slug', 'orden')
    prepopulated_fields = {'slug': ('nombre',)}
    ordering = ('orden', 'nombre')
    search_fields = ('nombre', 'descripcion')


@admin.register(DocumentoTransparencia)
class DocumentoTransparenciaAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'categoria')
    list_filter = ('categoria',)
    search_fields = ('titulo', 'descripcion')
    fieldsets = (
        (None, {
            'fields': ('titulo', 'categoria', 'descripcion', 'archivo')
        }),
    )
