from rest_framework import routers
from ..views.elementoLGPD import ElementoLGPDViewSet

elementoLGPDRouter = routers.DefaultRouter()
elementoLGPDRouter.register("elementoLGPD", ElementoLGPDViewSet)