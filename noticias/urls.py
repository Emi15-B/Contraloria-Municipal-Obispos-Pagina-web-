from django.urls import path
from .views import noticias, detalle_noticia

app_name = 'noticias'

urlpatterns = [
    path('', noticias, name='noticias'),
    path('<int:id>/', detalle_noticia, name='detalle_noticia'),
]
