from rest_framework import routers
from ..views.dados import DadoPessoalViewSet

dadosRouter = routers.DefaultRouter()
dadosRouter.register("dadoPessoal", DadoPessoalViewSet)