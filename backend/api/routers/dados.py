from rest_framework import routers
from ..views.dados import DadosViewSet

dadosRouter = routers.DefaultRouter()
dadosRouter.register("dados", DadosViewSet)