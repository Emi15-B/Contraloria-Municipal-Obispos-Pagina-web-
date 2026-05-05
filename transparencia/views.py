from django.shortcuts import render
from .models import CategoriaTransparencia


# Create your views here.

def transparencia(request):
    principios = [
        {
            'icon': 'fa-balance-scale',
            'title': 'Legalidad',
            'description': 'Sometimiento estricto al ordenamiento jurídico.',
        },
        {
            'icon': 'fa-shield-check',
            'title': 'Probidad',
            'description': 'Conducta recta y honesta en el ejercicio del cargo.',
        },
        {
            'icon': 'fa-users',
            'title': 'Participación',
            'description': 'Apertura al control social y la contraloría ciudadana.',
        },
    ]

    categories = CategoriaTransparencia.objects.prefetch_related('documentos').all()

    return render(request, 'transparencia.html', {
        'page_title': 'Transparencia',
        'page_subtitle': 'Acceso público a las bases legales, normativas y manuales que rigen la Contraloría Municipal de Obispos.',
        'principios': principios,
        'categories': categories,
    })
