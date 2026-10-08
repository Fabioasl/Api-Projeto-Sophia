from django.db import models


class Requisitos(models.Model):
    
    nome = models.CharField(verbose_name="Nome do requisito", max_length=100)
    descricao = models.CharField(verbose_name="Descrição do requisito", max_length=256, blank=True)

    def __str__(self):
        return self.nome