from django.db import models


class Dados(models.Model):

    TIPOS = (("pes", "Pessoal"), ("sen", "Sensível"))
    dado = models.BooleanField(verbose_name="Existe dado pessoal/sensível")
    descricao =  models.CharField(verbose_name="Descrição", max_length=256)
    tipo = models.CharField(verbose_name="tipoDado", default=False, choices=TIPOS)

    def __str__(self):
        return self.descricao