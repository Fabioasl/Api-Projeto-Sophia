from django.db import models

class Requisitos(models.Model):
    nome =  models.CharField(max_length=255)
    descricao = models.TextField(max_length=255)