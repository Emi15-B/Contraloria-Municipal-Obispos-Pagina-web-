from django.db import models
from django.template.defaultfilters import filesizeformat


class CategoriaTransparencia(models.Model):
    nombre = models.CharField(max_length=200)
    slug = models.SlugField(max_length=120, unique=True)
    descripcion = models.TextField(blank=True)
    orden = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ['orden', 'nombre']
        verbose_name = 'Categoría de Transparencia'
        verbose_name_plural = 'Categorías de Transparencia'

    def __str__(self):
        return self.nombre


class DocumentoTransparencia(models.Model):
    categoria = models.ForeignKey(
        CategoriaTransparencia,
        related_name='documentos',
        on_delete=models.PROTECT,
    )
    titulo = models.CharField(max_length=200)
    descripcion = models.TextField(blank=True)
    archivo = models.FileField(upload_to='transparencia/')

    class Meta:
        ordering = ['categoria__orden', 'titulo']
        verbose_name = 'Documento de Transparencia'
        verbose_name_plural = 'Documentos de Transparencia'

    def __str__(self):
        return self.titulo

    @property
    def name(self):
        return self.titulo

    @property
    def size(self):
        if self.archivo and hasattr(self.archivo, 'size'):
            return filesizeformat(self.archivo.size)
        return ''