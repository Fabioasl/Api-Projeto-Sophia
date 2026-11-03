from django.db import models

class ElementoLGPD(models.Model):
    
    nome = models.CharField(verbose_name="Nome")
    codigo = models.CharField(verbose_name="Código")
    descricao =  models.CharField(verbose_name="Descrição")
    referencia = models.CharField(verbose_name="Referência")

    def __str__(self):
        return self.nome