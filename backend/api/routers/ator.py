from rest_framework import routers
from ..views.ator import AtorViewSet

atorRouter = routers.DefaultRouter()
atorRouter.register("ator", AtorViewSet)