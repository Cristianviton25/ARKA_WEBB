from django.db import models


class EvaluacionEmocional(models.Model):

    NIVELES_RIESGO = [
        ('Bajo', 'Bajo'),
        ('Moderado', 'Moderado'),
        ('Alto', 'Alto'),
        ('Crítico', 'Crítico'),
    ]

    usuario = models.CharField(max_length=150)

    profesional = models.CharField(max_length=150)

    estado_afectivo = models.CharField(max_length=200)

    nivel_riesgo = models.CharField(
        max_length=20,
        choices=NIVELES_RIESGO
    )

    necesidades_detectadas = models.TextField()

    observaciones = models.TextField()

    recomendaciones = models.TextField()

    fecha_registro = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.usuario

    class Meta:
        ordering = ['-fecha_registro']