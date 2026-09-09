from rest_framework import routers
from ..views.dadoPessoal import dadoPessoalViewSet

dadoPessoalRouter = routers.DefaultRouter()
dadoPessoalRouter.register("dadoPessoal", dadoPessoalViewSet)