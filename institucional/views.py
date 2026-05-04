from django.shortcuts import render

# View for the Institución page
def institucion(request):
    return render(request, 'institucion.html')
