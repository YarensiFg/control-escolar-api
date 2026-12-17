from django.urls import path
from .views import ejemplo_view, CreateCustomUserView, LoginView, RefreshTokenView

app_name = "accounts"

urlpatterns = [
    path("ejemplo/",ejemplo_view,name="ejemplo"),
    path("signup/",CreateCustomUserView.as_view(),name="signup"),
    path("login/",LoginView.as_view(),name="login"),
    path("refresh/",RefreshTokenView.as_view(),name="refresh"),
]