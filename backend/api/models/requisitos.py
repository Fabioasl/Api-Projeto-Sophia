from django.db import models


class Requisitos(models.Model):
    
    nome = models.CharField(verbose_name="Nome do requisito", max_length=100)

    def __str__(self):
        return self.nome