from django.db import migrations


def create_initial_categories(apps, schema_editor):
    CategoriaTransparencia = apps.get_model('transparencia', 'CategoriaTransparencia')
    categories = [
        {
            'nombre': 'Nivel Nacional — Leyes Constitucionales y Orgánicas',
            'slug': 'nivel-nacional',
            'descripcion': 'Normas superiores que orientan el sistema de control y la disciplina administrativa.',
            'orden': 0,
        },
        {
            'nombre': 'Participación Ciudadana y Poder Popular',
            'slug': 'participacion-ciudadana',
            'descripcion': 'Leyes que fomentan la organización y el control social desde las comunidades.',
            'orden': 1,
        },
        {
            'nombre': 'Nivel Municipal — Documentos Locales de Obispos',
            'slug': 'nivel-municipal',
            'descripcion': 'Normativa local y reglamentos que sostienen la gestión de la contraloría municipal.',
            'orden': 2,
        },
        {
            'nombre': 'Procedimientos y Manuales — Cuadernos de Auditoría',
            'slug': 'procedimientos-manuales',
            'descripcion': 'Guías prácticas y manuales para la gestión del control interno y la auditoría.',
            'orden': 3,
        },
    ]

    for category in categories:
        CategoriaTransparencia.objects.update_or_create(
            slug=category['slug'],
            defaults={
                'nombre': category['nombre'],
                'descripcion': category['descripcion'],
                'orden': category['orden'],
            },
        )


def reverse_initial_categories(apps, schema_editor):
    CategoriaTransparencia = apps.get_model('transparencia', 'CategoriaTransparencia')
    slugs = [
        'nivel-nacional',
        'participacion-ciudadana',
        'nivel-municipal',
        'procedimientos-manuales',
    ]
    CategoriaTransparencia.objects.filter(slug__in=slugs).delete()


class Migration(migrations.Migration):

    dependencies = [
        ('transparencia', '0002_categoriatransparencia_and_more'),
    ]

    operations = [
        migrations.RunPython(create_initial_categories, reverse_initial_categories),
    ]
