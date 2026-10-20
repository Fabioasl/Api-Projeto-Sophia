from django.db import models

class Requisitos(models.Model):
    nome =  models.CharField(verbose_name="Nome do requisito",max_length=255)
    descricao = models.TextField(verbose_name="Descrição do requisito",max_length=255)

    def __str__(self):
        return self.nome