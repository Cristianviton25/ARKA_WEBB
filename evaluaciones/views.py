from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required

from rest_framework import viewsets
from rest_framework.permissions import IsAdminUser

from .models import EvaluacionEmocional
from .forms import EvaluacionForm
from .serializers import EvaluacionSerializer


# Vista de la página web

@staff_member_required
def evaluacion_web(request):

    if request.method == 'POST':

        formulario = EvaluacionForm(request.POST)

        if formulario.is_valid():

            formulario.save()

            messages.success(
                request,
                'Evaluación guardada correctamente'
            )

            return redirect('evaluacion_web')

    else:

        formulario = EvaluacionForm()

    evaluaciones = EvaluacionEmocional.objects.all()

    return render(
        request,
        'evaluaciones/evaluacion.html',
        {
            'formulario': formulario,
            'evaluaciones': evaluaciones
        }
    )


# Vista para editar evaluaciones

@staff_member_required
def editar_evaluacion(request, id):

    evaluacion = get_object_or_404(
        EvaluacionEmocional,
        id=id
    )

    if request.method == 'POST':

        formulario = EvaluacionForm(
            request.POST,
            instance=evaluacion
        )

        if formulario.is_valid():

            formulario.save()

            messages.success(
                request,
                'Evaluación actualizada correctamente'
            )

            return redirect('evaluacion_web')

    else:

        formulario = EvaluacionForm(
            instance=evaluacion
        )

    return render(
        request,
        'evaluaciones/editar.html',
        {
            'formulario': formulario
        }
    )


# API REST para Android Studio

class EvaluacionViewSet(viewsets.ModelViewSet):

    queryset = EvaluacionEmocional.objects.all()

    serializer_class = EvaluacionSerializer

    permission_classes = [IsAdminUser]