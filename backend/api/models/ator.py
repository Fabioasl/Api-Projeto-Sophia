from django.db import models


class Ator(models.Model):
    
    nome = models.CharField(verbose_name="Ator", max_length=16)
    descricao =  models.CharField(verbose_name="Descrição")

    def __str__(self):
        return self.nome