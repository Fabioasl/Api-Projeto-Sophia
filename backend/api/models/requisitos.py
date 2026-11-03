from django.db import models

class Requisitos(models.Model):
    nome =  models.CharField(verbose_name="Nome do requisito")
    descricao = models.TextField(verbose_name="Descrição do requisito")

    def __str__(self):
        return self.nome