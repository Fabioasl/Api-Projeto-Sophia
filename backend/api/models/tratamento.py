from django.db import models

from .artefatoRequisito import ArtefatoRequisito
from .requisitos import Requisitos

from .elementoLGPD import ElementoLGPD
class Tratamento(models.Model):
    artefato = models.ForeignKey(
        ArtefatoRequisito,
        related_name="tratamentos",
        on_delete=models.CASCADE,
    )
    finalidade = models.CharField(verbose_name="Finalidade")
    observacao = models.CharField(verbose_name="Observação")
    elementos = models.ManyToManyField(ElementoLGPD)
    requisitos = models.ManyToManyField(Requisitos)