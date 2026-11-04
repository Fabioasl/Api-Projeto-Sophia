from django.urls import include, path

from .routers.requisitos import requisitosRouter
from .routers.elementoLGPD import elementoLGPDRouter
from .routers.historiaUsuario import historiaUsuarioRouter
from .routers.cdu import cduRouter
from .routers.dados import dadosRouter
from .routers.privacidade import privacidadeRouter
from .routers.artefatoRequisito import artefatoRequisitoRouter
from .routers.tratamento import tratamentoRouter

urlpatterns = [
    path("", include(requisitosRouter.urls)),
    path("", include(elementoLGPDRouter.urls)),
    path("", include(historiaUsuarioRouter.urls)),
    path("", include(cduRouter.urls)),
    path("", include(dadosRouter.urls)),
    path("", include(privacidadeRouter.urls)),
    path("", include(artefatoRequisitoRouter.urls)),
    path("", include(tratamentoRouter.urls))
]