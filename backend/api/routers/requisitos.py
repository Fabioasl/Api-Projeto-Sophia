from rest_framework import routers
from ..views.requisitos import RequisitosViewSet

requisitosRouter = routers.DefaultRouter()
requisitosRouter.register("requisitos", RequisitosViewSet)