from rest_framework import routers
from ..views.historiaUsuario import HistoriaUsuarioViewSet

historiaUsuarioRouter = routers.DefaultRouter()
historiaUsuarioRouter.register("historiaUsuario", HistoriaUsuarioViewSet)