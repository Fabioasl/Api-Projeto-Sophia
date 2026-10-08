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
    class Meta:
        constraints = [
            models.CheckConstraint(
                name="artefato_exatamente_um_conteudo",
                condition=(Q(historia_usuario__isnull=False, caso_de_uso__isnull=True) | Q(historia_usuario__isnull=True, caso_de_uso__isnull=False)),
            ),
        ]

    def clean(self):
        super().clean()
        tem_hu = self.historia_usuario_id is not None
        tem_cdu = self.caso_de_uso_id is not None

        if tem_hu and tem_cdu:
            raise ValidationError(
                "Escolha apenas uma história de usuário OU um caso de uso, não os dois."
            )
        if not tem_hu and not tem_cdu:
            raise ValidationError(
                "Informe uma história de usuário ou um caso de uso."
            )

        if self.exibe_dado_pessoal and not self.dados_pessoais_exibidos.strip():
            raise ValidationError(
                {"dados_pessoais_exibidos": "Informe quais dados pessoais são exibidos."}
            )
        if self.exibe_dado_sensivel and not self.dados_sensiveis_exibidos.strip():
            raise ValidationError(
                {"dados_sensiveis_exibidos": "Informe quais dados sensíveis são exibidos."}
            )


