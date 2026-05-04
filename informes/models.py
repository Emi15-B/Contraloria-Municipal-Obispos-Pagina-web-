from django.db import models

class InformeGestion(models.Model):
    titulo = models.CharField(max_length=200)
    ano = models.IntegerField()
    fecha_ejecucion = models.DateField(blank=True, null=True)
    descripcion = models.TextField(blank=True)
    archivo = models.FileField(upload_to='informes/')
    fecha_subida = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.titulo} - {self.ano}"