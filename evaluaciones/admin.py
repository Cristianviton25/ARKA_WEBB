from django.contrib import admin
from .models import EvaluacionEmocional


@admin.register(EvaluacionEmocional)
class EvaluacionAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'usuario',
        'profesional',
        'estado_afectivo',
        'nivel_riesgo',
        'fecha_registro',
    )

    search_fields = (
        'usuario',
        'profesional',
    )

    list_filter = (
        'nivel_riesgo',
        'fecha_registro',
    )