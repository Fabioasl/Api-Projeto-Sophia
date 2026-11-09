from django.core import serializers
from django.db import models
from django.db.models import Q
from jsonschema import ValidationError
from .historiaUsuario import HistoriaUsuario
from .cdu import Cdu
from .privacidade import Privacidade


class ArtefatoRequisito(models.Model):    
    historia_usuario = models.OneToOneField(HistoriaUsuario, null=True, blank=True, on_delete=models.CASCADE)
    caso_de_uso = models.OneToOneField(Cdu, null=True, blank=True, on_delete=models.CASCADE)
    privacidade = models.OneToOneField(Privacidade, null=False, blank=False, on_delete=models.CASCADE)

    exibe_dado_pessoal = models.BooleanField(default=False)
    dados_pessoais_exibidos = models.TextField(blank=True)

    exibe_dado_sensivel = models.BooleanField(default=False)
    dados_sensiveis_exibidos = models.TextField(blank=True)

    criado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        conteudo = self.historia_usuario or self.caso_de_uso
        return f"Artefato {self.pk}: {conteudo}"    