from django.contrib import admin

from .models.artefatoRequisito import ArtefatoRequisito
from .models.cdu import Cdu
from .models.historiaUsuario import HistoriaUsuario
from .models.privacidade import Privacidade
from .models.requisitos import Requisitos


admin.site.register(HistoriaUsuario)
admin.site.register(Cdu)
admin.site.register(Privacidade)
admin.site.register(Requisitos)
admin.site.register(ArtefatoRequisito)