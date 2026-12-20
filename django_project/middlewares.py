from django.http.response import JsonResponse
from rest_framework import status
from django.urls import reverse
from django.conf import settings
import jwt


class JwtMiddleware:
    white_list = (reverse("accounts:login"),
                #reverse("accounts:ejemplo"),
                reverse("accounts:signup"),
                reverse("accounts:refresh"),
                '/admin/')

    def __init__(self, get_response):
        self.get_response = get_response

    def validate_token(self,access_token:str)->bool:
        try:
            token = access_token.split(" ")[1]
            jwt.decode(token,settings.SECRET_ACCESS,"HS256")
            return True
        except jwt.ExpiredSignatureError:
            return False

    def __call__(self, request):
        if request.path.startswith(self.white_list):
            return self.get_response(request)

        if "Authorization" not in request.headers:
            return JsonResponse(data={},status=status.HTTP_401_UNAUTHORIZED)

        access_token = request.headers["Authorization"]
        if not self.validate_token(access_token):
            return JsonResponse(data={},status=status.HTTP_401_UNAUTHORIZED)

        response = self.get_response(request)

        return response