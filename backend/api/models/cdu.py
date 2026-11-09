from django.db import models


class Cdu(models.Model):
    
    nome = models.CharField(verbose_name="Nome", max_length=50)
    objetivo = models.CharField(verbose_name="Objetivo", max_length=256)
    pre_condicoes =  models.CharField(verbose_name="Pré-condições", max_length=256)
    pos_condicoes =  models.CharField(verbose_name="Pós-condições", max_length=256)

    def __str__(self):
        return self.nome