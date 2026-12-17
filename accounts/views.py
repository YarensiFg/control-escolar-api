from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.generics import CreateAPIView 
from .models import CustomUser
from .serializer import CustomUserSerializer, LoginSerializer, RefreshSerializer
from rest_framework.views import APIView
from rest_framework.request import Request
import bcrypt
import jwt
from datetime import datetime, timedelta, timezone
from django.conf import settings

# Create your views here.
@api_view(["GET"])
def ejemplo_view(request):
    return Response({
        "mensaje": "accounts"
    })

class CreateCustomUserView(CreateAPIView):
    queryset = CustomUser.objects.all()
    serializer_class = CustomUserSerializer


class LoginView(APIView):
    serializer_class = LoginSerializer
    def generar_tokens(self):
        payload = {
            "mensage":"hola",
            "exp": datetime.now(timezone.utc) + timedelta(minutes=30)
        }
        secret = settings.SECRET_ACCESS
        access_token = jwt.encode(payload,secret,"HS256")
        payload_2 = {
            "exp":datetime.now(timezone.utc) + timedelta(days=7)
        }
        secret2 = settings.SECRET_REFRESH
        refresh_token = jwt.encode(payload_2,secret2,"HS256")
        return access_token,refresh_token
    
    def post(self,request:Request):
        serializer = self.serializer_class(data=request.data)
        if serializer.is_valid():
            ##generar token de acceso
            data= serializer.validated_data
            email = data["correo"]
            contra = data["password"]
            current_user = CustomUser.objects.get(correo=email)
            if bcrypt.checkpw(contra.encode(),current_user.password.encode()):
                access_token,refresh_token = self.generar_tokens()
                return Response({
                                    "access_token":access_token,
                                    "refresh_token": refresh_token
                                })
        return Response({"message":"credenciales invalidas"})
    

class RefreshTokenView(APIView):
    serializer_class = RefreshSerializer

    def post(self,request:Request):
        serializer = self.serializer_class(data=request.data)
        if serializer.is_valid():
            data=serializer.validated_data
            refresh = data["refresh_token"]
            payload = {
            "mensage":"hola",
            "exp": datetime.now(timezone.utc) + timedelta(minutes=30)
            }
            secret = settings.SECRET_ACCESS
            access_token = jwt.encode(payload,secret,"HS256")
            try: 
                jwt.decode(refresh,settings.SECRET_REFRESH,"HS256")
                return Response({
                    "access_token":access_token
                },201)
            except jwt.ExpiredSignatureError:
                return Response({
                    "mensaje":"codigo expirado"
                },401)
            except jwt.InvalidTokenError:
                pass
        return Response({"mensaje":"codigo invalido"},401)