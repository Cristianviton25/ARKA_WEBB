from django.urls import path, include
from rest_framework.routers import DefaultRouter

from . import views


router = DefaultRouter()

router.register(
    'evaluaciones',
    views.EvaluacionViewSet,
    basename='evaluaciones'
)


urlpatterns = [

    path(
        '',
        views.evaluacion_web,
        name='evaluacion_web'
    ),

    path(
        'editar/<int:id>/',
        views.editar_evaluacion,
        name='editar_evaluacion'
    ),

    path('api/', include(router.urls)),

]