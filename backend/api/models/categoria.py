from django.db import models


class Categoria(models.Model):
    
    nome = models.CharField(verbose_name="Nome", max_length=50,)
    descricao =  models.CharField(verbose_name="Descrição", max_length=200)
    sensivel = models.BooleanField(verbose_name="Sensível", default=False)

    def __str__(self):
        return self.nome