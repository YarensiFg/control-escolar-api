from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet, ViewSet
from rest_framework.response import Response
from .serializers import MaestroSerializer, AlumnoSerializer
from .models import Maestro, Alumno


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