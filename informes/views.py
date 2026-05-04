from django.shortcuts import render, get_object_or_404
from django.http import FileResponse, Http404
from django.conf import settings
from .models import InformeGestion

# Página de gestión con opciones de descarga

def gestion(request):
    informes = InformeGestion.objects.order_by('-ano')
    return render(request, 'gestion.html', {'informes': informes})


def download_informe(request, year):
    informe = get_object_or_404(InformeGestion, ano=int(year))
    ruta_pdf = settings.MEDIA_ROOT / informe.archivo.name
    if not ruta_pdf.exists():
        raise Http404('Archivo no disponible')

    return FileResponse(open(ruta_pdf, 'rb'), as_attachment=True, filename=ruta_pdf.name)
