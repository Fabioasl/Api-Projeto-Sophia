from rest_framework import routers
from ..views.projeto import ProjetoViewSet

projetoRouter = routers.DefaultRouter()
projetoRouter.register("projeto", ProjetoViewSet)