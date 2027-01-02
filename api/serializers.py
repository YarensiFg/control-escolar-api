from rest_framework.serializers import ModelSerializer, ValidationError
from .models import Maestro, Alumno, Clase
from datetime import date

class MaestroSerializer(ModelSerializer):
    class Meta:
        model = Maestro
        fields = "__all__"
        read_only_fields = ["matricula"]

    def validate_birthday(self, value: date):
        # aqui puedes agregar validaciones custome
        return value
        
class AlumnoSerializer(ModelSerializer):
    class Meta:
        model = Alumno
        fields = "__all__"
        read_only_fields = ["matricula"]


class ClaseSerializer(ModelSerializer):
    class Meta:
        model = Clase
        fields = "__all__"
