from rest_framework.serializers import ModelSerializer, ValidationError
from .models import Maestro
from datetime import date

class MaestroSerializer(ModelSerializer):
    class Meta:
        model = Maestro
        fields = "__all__"

    def validate_birthday(self, value: date):
        # aqui puedes agregar validaciones custome
        return value
        