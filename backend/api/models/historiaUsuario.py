from django.db import models


class HistoriaUsuario(models.Model):
    
    titulo = models.CharField(verbose_name="Nome", max_length=50)
    role =  models.CharField(verbose_name="Como", max_length=256)
    goal = models.CharField(verbose_name="Quero", max_length=256)
    benefit = models.CharField(verbose_name="Para", max_length=256)
    
    def __str__(self):
        return self.titulo