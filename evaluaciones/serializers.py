from rest_framework import serializers
from .models import EvaluacionEmocional


class EvaluacionSerializer(serializers.ModelSerializer):

    class Meta:

        model = EvaluacionEmocional

        fields = '__all__'

        read_only_fields = [
            'id',
            'fecha_registro'
        ]