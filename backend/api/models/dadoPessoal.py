from django.db import models
from ..models.categoria import Categoria


class DadoPessoal(models.Model):
    
    dado = models.CharField(verbose_name="Tipo de Dado", max_length=16)
    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.CASCADE
    )

    def __str__(self):
        return self.dado