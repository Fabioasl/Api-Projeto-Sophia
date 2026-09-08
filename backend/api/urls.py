from django.urls import include, path
from .routers.projeto import projetoRouter

urlpatterns = [
    path("", include(projetoRouter.urls)),
]