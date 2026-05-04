from django.db import models

class Institucion(models.Model):
    mision = models.TextField()
    vision = models.TextField()
    historia = models.TextField()
    organigrama = models.TextField(blank=True)

    def __str__(self):
        return "Información Institucional"