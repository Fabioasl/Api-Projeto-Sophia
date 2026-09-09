from rest_framework import routers
from ..views.categoria import CategoriaViewSet

categoriaRouter = routers.DefaultRouter()
categoriaRouter.register("categoria", CategoriaViewSet)