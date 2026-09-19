from django.urls import include, path
from .routers.projeto import projetoRouter
from .routers.ator import atorRouter
from .routers.categoria import categoriaRouter
from .routers.dadoPessoal import dadoPessoalRouter
from .routers.elementoLGPD import elementoLGPDRouter
from .routers.artefatoRequisito import artefatoRequisitoRouter
from .routers.cdu import cduRouter


urlpatterns = [
    path("", include(projetoRouter.urls)),
    path("", include(atorRouter.urls)),
    path("", include(categoriaRouter.urls)),
    path("", include(dadoPessoalRouter.urls)),
    path("", include(elementoLGPDRouter.urls)),
    path("", include(artefatoRequisitoRouter.urls)),
    path("", include(cduRouter.urls)),
]