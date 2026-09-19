from rest_framework import routers
from ..views.cdu import CduViewSet

cduRouter = routers.DefaultRouter()
cduRouter.register("cdu", CduViewSet)