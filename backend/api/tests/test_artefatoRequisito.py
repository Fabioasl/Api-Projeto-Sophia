import pytest
from api.models.artefatoRequisito import ArtefatoRequisito
from api.models import Privacidade
from api.models import Requisitos
from api.models import HistoriaUsuario
from api.models import Cdu

pytestmark = pytest.mark.django_db


def test_criar_artefato_retorna_201(api_client):
    requisito = Requisitos.objects.create(nome="Criptografia", descricao="Dados protegidos")
    privacidade = Privacidade.objects.create(consentimento="sim", contribuicao_pos="aju", contribuicao_neg="pre")
    privacidade.requisitos.add(requisito)
    hu = HistoriaUsuario.objects.create(titulo="Autenticar usuário", role="Permitir o acesso ao sistema", goal="Usuário cadastrado", benefit="Sessão iniciada")
    resp = api_client.post("/artefatoRequisito/",  {"historia_usuario": hu.id,"privacidade": privacidade.id, "caso_de_uso": None, "exibe_dado_pessoal": True,"dados_pessoais_exibidos": "Nome, RG, CPF","exibe_dado_sensivel": True,"dados_sensiveis_exibidos": "Resultados de exames, diagnósticos"}, format="json")

    assert resp.status_code == 201


def test_listar_artefato_retorna_200(api_client):
    requisito = Requisitos.objects.create(nome="Criptografia", descricao="Dados protegidos")
    privacidade = Privacidade.objects.create(consentimento="sim", contribuicao_pos="aju", contribuicao_neg="pre")
    privacidade.requisitos.add(requisito)
    cdu = Cdu.objects.create(nome="Listar requisitos", objetivo="Visualizar todos os requisitos do projeto", pre_condicoes="Usuário autenticado", pos_condicoes="Lista de requisitos exibida")


    ArtefatoRequisito.objects.create(caso_de_uso=cdu, privacidade=privacidade,historia_usuario =None,  exibe_dado_pessoal=True, dados_pessoais_exibidos="Nome, RG, CPF", exibe_dado_sensivel=True, dados_sensiveis_exibidos="Resultados de exames, diagnósticos")
    
    resp = api_client.get("/artefatoRequisito/")
    assert resp.status_code == 200

def test_deletar_artefato_retorna_204(api_client):
    requisito = Requisitos.objects.create(nome="Criptografia", descricao="Dados protegidos")
    privacidade = Privacidade.objects.create(consentimento="sim", contribuicao_pos="aju", contribuicao_neg="pre")
    privacidade.requisitos.add(requisito)
    hu = HistoriaUsuario.objects.create(titulo="Autenticar usuário", role="Permitir o acesso ao sistema", goal="Usuário cadastrado", benefit="Sessão iniciada")
    artefato = ArtefatoRequisito.objects.create(historia_usuario=hu, privacidade=privacidade, exibe_dado_pessoal=True, dados_pessoais_exibidos="Nome, RG, CPF", exibe_dado_sensivel=True,dados_sensiveis_exibidos="Resultados de exames, diagnósticos")
    resp = api_client.delete(f"/artefatoRequisito/{artefato.id}/")

    assert resp.status_code == 204

def test_deletar_artefato_inexistente_retorna_404(api_client):
 
    resp = api_client.delete("/artefatoRequisito/9999/")

    assert resp.status_code == 404

def test_atualizar_artefato_completamente_retorna_200(api_client):
    hu = HistoriaUsuario.objects.create(titulo="Criar conta", role="usuário", goal="poder criar uma conta", benefit="acessar o sistema")
    privacidade = Privacidade.objects.create(consentimento="sim", contribuicao_pos="aju", contribuicao_neg="pre")
    artefato = ArtefatoRequisito.objects.create(historia_usuario=hu, privacidade=privacidade)

    resp = api_client.put(
        f"/artefatoRequisito/{artefato.id}/",
        {
            "historia_usuario": hu.id,
            "privacidade": privacidade.id,
            "exibe_dado_pessoal": True,
            "dados_pessoais_exibidos": "Nome, RG, CPF",
            "exibe_dado_sensivel": True,
            "dados_sensiveis_exibidos": "Resultados de exames, diagnósticos",
        },
        format="json",
    )

    assert resp.status_code == 200

def test_atualizar_artefato_com_cdu_parcialmente_retorna_200(api_client):
    cdu = Cdu.objects.create(nome="Autenticar usuário", objetivo="Permitir o acesso ao sistema", pre_condicoes="Usuário cadastrado", pos_condicoes="Sessão iniciada")
    privacidade = Privacidade.objects.create(consentimento="sim", contribuicao_pos="aju", contribuicao_neg="pre")
    artefato = ArtefatoRequisito.objects.create(caso_de_uso=cdu, privacidade=privacidade)

    resp = api_client.patch(
        f"/artefatoRequisito/{artefato.id}/",
        {"exibe_dado_sensivel": True, "dados_sensiveis_exibidos": "Resultados de exames"},
        format="json",
    )

    assert resp.status_code == 200
