from rest_framework import routers
from ..views.artefatoRequisito import ArtefatoRequisitoViewSet

artefatoRequisitoRouter = routers.DefaultRouter()
artefatoRequisitoRouter.register("ArtefatoRequisito", ArtefatoRequisitoViewSet)