from rest_framework import routers
from ..views.tratamento import TratamentoViewSet

tratamentoRouter = routers.DefaultRouter()
tratamentoRouter.register("tratamento", TratamentoViewSet)