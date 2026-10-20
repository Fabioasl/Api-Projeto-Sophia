from django.urls import include, path

from api.views.requisitos import RequisitosView
urlpatterns = [
    path("requisitos/", RequisitosView.as_view()),
]