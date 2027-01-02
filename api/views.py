from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet, ViewSet
from rest_framework.response import Response
from .serializers import MaestroSerializer, AlumnoSerializer, ClaseSerializer
from .models import Maestro, Alumno, Clase


# Create your views here.
@api_view(["GET"])
def ejemplo_view(request):
    return Response({
        "mensaje": "ejemplo"
    })

class MaestroViewSet(ModelViewSet):
    queryset = Maestro.objects.all()
    serializer_class = MaestroSerializer


class AlumnoViewSet(ModelViewSet):
    queryset = Alumno.objects.all()
    serializer_class = AlumnoSerializer


class ClaseViewSet(ModelViewSet):
    queryset = Clase.objects.all()
    serializer_class = ClaseSerializer