from django.db import models


class Cdu(models.Model):
    
    nome = models.CharField(verbose_name="Nome")
    objetivo = models.CharField(verbose_name="Objetivo")
    pre_condicoes =  models.CharField(verbose_name="Pré-condições")
    pos_condicoes =  models.CharField(verbose_name="Pós-condições")

    def __str__(self):
        return self.nome