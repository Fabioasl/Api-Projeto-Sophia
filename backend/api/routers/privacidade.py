from rest_framework import routers
from ..views.privacidade import PrivacidadeViewSet

privacidadeRouter = routers.DefaultRouter()
privacidadeRouter.register("privacidade", PrivacidadeViewSet)