from django.urls import include, path
from .routers.projeto import projetoRouter
from .routers.ator import atorRouter

urlpatterns = [
    path("", include(projetoRouter.urls)),
    path("", include(atorRouter.urls))
]