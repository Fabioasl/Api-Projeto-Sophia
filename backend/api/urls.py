from django.urls import include, path
from .routers.projeto import projetoRouter
from .routers.ator import atorRouter
from .routers.categoria import categoriaRouter
from .routers.dados import dadosRouter
from .routers.elementoLGPD import elementoLGPDRouter
from .routers.artefatoRequisito import artefatoRequisitoRouter
from .routers.cdu import cduRouter
from .routers.historiaUsuario import historiaUsuarioRouter
from .routers.tratamento import tratamentoRouter
from .routers.privacidade import privacidadeRouter
from .routers.requisitos import requisitosRouter

urlpatterns = [
    path("", include(projetoRouter.urls)),
    path("", include(atorRouter.urls)),
    path("", include(categoriaRouter.urls)),
    path("", include(dadosRouter.urls)),
    path("", include(elementoLGPDRouter.urls)),
    path("", include(artefatoRequisitoRouter.urls)),
    path("", include(cduRouter.urls)),
    path("", include(historiaUsuarioRouter.urls)),
    path("", include(tratamentoRouter.urls)),
    path("", include(privacidadeRouter.urls)),
    path("", include(requisitosRouter.urls)),

]