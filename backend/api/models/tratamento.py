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
    finalidade = models.CharField(verbose_name="Finalidade", max_length=256)
    observacao = models.CharField(verbose_name="Observação", max_length=256, blank=True)
    elementos = models.ManyToManyField(ElementoLGPD, blank=True, null=True)
    requisitos = models.ManyToManyField(Requisitos, blank=True, null=True)

    def __str__(self):
        return self.finalidade