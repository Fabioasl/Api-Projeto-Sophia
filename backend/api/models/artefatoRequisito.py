from django.db import models


class ArtefatoRequisito(models.Model):
    
    titulo = models.CharField(verbose_name="Título", max_length=50)
    codigo = models.CharField(verbose_name="Código", max_length=50)
    status = models.CharField(verbose_name="Status", max_length=16)
    descricao =  models.CharField(verbose_name="Descrição", max_length=200)
    tipo_artefato = models.CharField(verbose_name="Tipo de Artefato", max_length=50) 
    versao = models.CharField(verbose_name="Versão", max_length=16)

    def __str__(self):
        return self.titulo