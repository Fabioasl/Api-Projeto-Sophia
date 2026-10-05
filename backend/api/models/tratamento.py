from django.db import models
# Esse modelo e para segurança
class Tratamento(models.Model):

    finalidade = models.CharField(verbose_name="Finalidade",max_length=256)
    observacao = models.CharField(verbose_name="Observação",max_length=256, blank=True)
    def __str__(self):
        return self.finalidade