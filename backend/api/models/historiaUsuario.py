from django.db import models


class HistoriaUsuario(models.Model):
    
    titulo = models.CharField(verbose_name="Nome")
    role =  models.CharField(verbose_name="Como")
    goal = models.CharField(verbose_name="Quero")
    benefit = models.CharField(verbose_name="Par")

    def __str__(self):
        return self.titulo