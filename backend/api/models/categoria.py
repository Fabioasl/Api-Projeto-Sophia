from django.db import models


class Categoria(models.Model):

    TIPOS = (("pes", "Pessoal"), ("sen", "Sensível"))
    nome = models.CharField(verbose_name="Nome", max_length=50,)
    descricao =  models.CharField(verbose_name="Descrição", max_length=200)
    tipoDado = models.BooleanField(verbose_name="Sensível", default=False, choices=TIPOS)

    def __str__(self):
        return self.nome