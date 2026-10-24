from django.urls import include, path

from .routers.requisitos import requisitosRouter
from .routers.elementoLGPD import elementoLGPDRouter

urlpatterns = [
    path("", include(requisitosRouter.urls)),
    path("", include(elementoLGPDRouter.urls)),

]