from django.urls import include, path

from .routers.requisitos import requisitosRouter
from .routers.elementoLGPD import elementoLGPDRouter
from .routers.historiaUsuario import historiaUsuarioRouter

urlpatterns = [
    path("", include(requisitosRouter.urls)),
    path("", include(elementoLGPDRouter.urls)),
    path("", include(historiaUsuarioRouter.urls)),

]