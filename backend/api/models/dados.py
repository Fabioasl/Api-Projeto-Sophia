from django.db import models
from .categoria import Categoria


class DadoPessoal(models.Model):

    TIPOS = (("pes", "Pessoal"), ("sen", "Sensível"))
    dado = models.BooleanField(verbose_name="Existe dado pessoal/sensível", max_length=16)
    descricao =  models.CharField(verbose_name="Descrição")
    tipoDado = models.BooleanField(verbose_name="Sensível", default=False, choices=TIPOS)


    def __str__(self):
        return self.dado