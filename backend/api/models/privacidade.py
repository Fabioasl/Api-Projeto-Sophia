from django.db import models
from .requisitos import Requisitos


class Privacidade(models.Model):
    pos = (("aju", "Ajudar"), ("gar", "Garantir"))
    neg = (("pre", "Prejudicar"), ("com", "Comprometer"))
    valida_consentimento = (("sim", "Sim"), ("nao", "Não"))

    consentimento = models.CharField(verbose_name="Consentimento",choices=valida_consentimento)
    requisitos = models.ManyToManyField(Requisitos, blank=True, related_name="privacidade_requisitos")
    contribuicao_pos = models.CharField(verbose_name="Contribuição Positiva",choices=pos)
    contribuicao_neg = models.CharField(verbose_name="Contribuição Negativa", choices=neg)
    
    def __str__(self):
        return f"Consentimento: {self.consentimento}, Contribuição Positiva: {self.contribuicao_pos}, Contribuição Negativa: {self.contribuicao_neg}"