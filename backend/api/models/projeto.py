from django.db import models


class Projeto(models.Model):
    
    nome = models.CharField(verbose_name="Nome", max_length=50,)
    descricao =  models.CharField(verbose_name="Descrição", max_length=200)
    dt_criacao = models.DateTimeField(verbose_name="Data de criação")
    status = models.CharField(verbose_name="Status", max_length=16)

    def __str__(self):
        return self.nome