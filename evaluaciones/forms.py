from django import forms
from .models import EvaluacionEmocional


class EvaluacionForm(forms.ModelForm):

    class Meta:
        model = EvaluacionEmocional

        fields = [
            'usuario',
            'profesional',
            'estado_afectivo',
            'nivel_riesgo',
            'necesidades_detectadas',
            'observaciones',
            'recomendaciones',
        ]