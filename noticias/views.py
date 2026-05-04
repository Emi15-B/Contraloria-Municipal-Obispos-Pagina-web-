from django.shortcuts import render, get_object_or_404
from .models import Noticia

def home(request):
    publicaciones = Noticia.objects.order_by('-fecha_publicacion')[:3]
    return render(request, 'home.html', {'publicaciones': publicaciones})


def noticias(request):
    noticias = Noticia.objects.all().order_by('-fecha_publicacion')
    total_noticias = Noticia.objects.count()
    return render(request, 'noticias.html', {'noticias': noticias, 'total_noticias': total_noticias})


def detalle_noticia(request, id):
    noticia = get_object_or_404(Noticia, id=id)
    return render(request, 'detalle.html', {'noticia': noticia})