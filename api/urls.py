from django.urls import path
from .views import ejemplo_view, MaestroViewSet
from rest_framework.routers import SimpleRouter

router = SimpleRouter()
router.register(r'maestros', MaestroViewSet)

urlpatterns = [
    path("ejemplo/",ejemplo_view,name="ejemplo"),
] + router.urls
