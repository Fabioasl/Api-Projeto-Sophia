from django.urls import include, path

from .routers.requisitos import requisitosRouter

urlpatterns = [
    path("", include(requisitosRouter.urls)),

]