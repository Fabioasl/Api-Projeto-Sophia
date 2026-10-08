from django.contrib import admin

from .models.artefatoRequisito import ArtefatoRequisito
from .models.cdu import Cdu
from .models.historiaUsuario import HistoriaUsuario
from .models.privacidade import Privacidade
from .models.requisitos import Requisitos
from .models.tratamento import Tratamento
from .models.elementoLGPD import ElementoLGPD  


admin.site.register(HistoriaUsuario)
admin.site.register(Cdu)
admin.site.register(Privacidade)
admin.site.register(Tratamento)
admin.site.register(Requisitos)
admin.site.register(ElementoLGPD)
admin.site.register(ArtefatoRequisito)