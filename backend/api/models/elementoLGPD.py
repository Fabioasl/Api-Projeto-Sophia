from django.db import models


class ElementoLGPD(models.Model):
    
    nome = models.CharField(verbose_name="Nome", max_length=50)
    codigo = models.CharField(verbose_name="Código", max_length=50)
    descricao =  models.CharField(verbose_name="Descrição", max_length=200)
    referencia = models.CharField(verbose_name="Referência", max_length=16)

    def __str__(self):
        return self.nome