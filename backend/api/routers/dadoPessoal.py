from rest_framework import routers
from ..views.dadoPessoal import DadoPessoalViewSet

dadoPessoalRouter = routers.DefaultRouter()
dadoPessoalRouter.register("dadoPessoal", DadoPessoalViewSet)