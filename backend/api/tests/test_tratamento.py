import pytest
from api.models.privacidade import Privacidade
from api.models.historiaUsuario import HistoriaUsuario
from api.models.artefatoRequisito import ArtefatoRequisito
from api.models.elementoLGPD import ElementoLGPD
from api.models.requisitos import Requisitos
from api.models.tratamento import Tratamento
URL_PADRAO = "/tratamento/"
FORMATO_PADRAO = "json"

def criar_requisito(nome="Criptografia", descricao="Dados protegidos"):
    return Requisitos.objects.create(nome=nome, descricao=descricao)

def criar_privacidade():
    requisito = criar_requisito()
    privacidade = Privacidade.objects.create(consentimento="sim", contribuicao_pos="aju", contribuicao_neg="pre")
    privacidade.requisitos.add(requisito)
    return privacidade

def criar_hu():
    return HistoriaUsuario.objects.create(titulo="Criar conta", role="usuário", goal="poder criar uma conta", benefit="acessar o sistema")

def criar_artefato_hu(**extras):
    return ArtefatoRequisito.objects.create(historia_usuario=criar_hu(), privacidade=criar_privacidade(), **extras)
def criar_elemento_lgpd(nome="Coleta", codigo="LGPD-TRAT-01"):
    return ElementoLGPD.objects.create(nome=nome, codigo=codigo, descricao="Obtenção de dados pessoais.", referencia="Art. 5º, X")


pytestmark = pytest.mark.django_db

def test_criar_tratamento_retorna_201(api_client):
    artefato = criar_artefato_hu()
    elemento = criar_elemento_lgpd()
    requisito = criar_requisito()
    body = {"artefato": artefato.id, "finalidade": "emitir nota fiscal", "observacao": "dados mantidos por 5 anos", "elementos": [elemento.id],"requisitos": [requisito.id]}
    resp = api_client.post(URL_PADRAO, body, format=FORMATO_PADRAO)

    assert resp.status_code == 201, resp.content
def test_criar_tratamento_com_finalidade_maior_que_256_retorna_400(api_client):
    artefato = criar_artefato_hu()
    elemento = criar_elemento_lgpd()
    requisito = criar_requisito()
    body = {"artefato": artefato.id, "finalidade": "a" * 257, "observacao": "dados mantidos por 5 anos", "elementos": [elemento.id],"requisitos": [requisito.id]}

    resp = api_client.post(URL_PADRAO, body, format=FORMATO_PADRAO)

    assert resp.status_code == 400, resp.content

def test_criar_tratamento_com_observacao_maior_que_256_retorna_400(api_client):
    artefato = criar_artefato_hu()
    elemento = criar_elemento_lgpd()
    requisito = criar_requisito()
    body = {"artefato": artefato.id, "finalidade": "alcançar o limite do teste", "observacao": "a" * 257, "elementos": [elemento.id],"requisitos": [requisito.id]}
    resp = api_client.post(URL_PADRAO, body, format=FORMATO_PADRAO)

    assert resp.status_code == 400, resp.content

def test_criar_tratamento_sem_elementos_retorna_201(api_client):
    artefato = criar_artefato_hu()
    requisito = criar_requisito()
    body = {"artefato": artefato.id, "finalidade": "emitir nota fiscal", "observacao": "dados mantidos por 5 anos", "elementos": [], "requisitos": [requisito.id]}
    resp = api_client.post(URL_PADRAO, body, format=FORMATO_PADRAO)

    assert resp.status_code == 201, resp.content

def test_criar_tratamento_sem_requisitos_retorna_201(api_client):
    artefato = criar_artefato_hu()
    elemento = criar_elemento_lgpd()
    body = {"artefato": artefato.id, "finalidade": "emitir nota fiscal", "observacao": "dados mantidos por 5 anos", "elementos": [elemento.id], "requisitos": []}
    resp = api_client.post(URL_PADRAO, body, format=FORMATO_PADRAO)

    assert resp.status_code == 201, resp.content
def test_criar_tratamento_sem_observacao_retona_201(api_client):
    artefato = criar_artefato_hu()
    elemento = criar_elemento_lgpd()
    requisito = criar_requisito()
    body = {"artefato": artefato.id, "finalidade": "emitir nota fiscal", "elementos": [elemento.id], "requisitos": [requisito.id]}
    resp = api_client.post(URL_PADRAO, body, format=FORMATO_PADRAO)

    assert resp.status_code == 201, resp.content

def test_deletar_tratamento_retorna_204(api_client):
    artefato = criar_artefato_hu()
    elemento = criar_elemento_lgpd()
    requisito = criar_requisito()

    tratamento = Tratamento.objects.create(artefato=artefato, finalidade="Emitir nota fiscal")
    tratamento.elementos.set([elemento])
    tratamento.requisitos.set([requisito])
    url = f"{URL_PADRAO}{tratamento.id}/"
    resp = api_client.delete(url)

    assert resp.status_code == 204, resp.content


def test_listar_tratamento_retorna_200(api_client):
    artefato = criar_artefato_hu()
    elemento = criar_elemento_lgpd()
    requisito = criar_requisito()
    tratamento = Tratamento.objects.create(artefato=artefato, finalidade="Emitir nota fiscal")
    tratamento.elementos.set([elemento])
    tratamento.requisitos.set([requisito])

    resp = api_client.get(URL_PADRAO)

    assert resp.status_code == 200, resp.content
def test_atualizar_tratamento_completo_retorna_200(api_client):
    artefato = criar_artefato_hu()
    elemento_antigo = criar_elemento_lgpd()
    elemento_novo = criar_elemento_lgpd(nome="Armazenamento", codigo="LGPD-TRAT-02")
    requisito_antigo = criar_requisito()
    requisito_novo = criar_requisito(nome="Controle de acesso", descricao="Acesso restrito")
    tratamento = Tratamento.objects.create(artefato=artefato, finalidade="Emitir nota fiscal", observacao="Dados mantidos por 5 anos")
    tratamento.elementos.set([elemento_antigo])
    tratamento.requisitos.set([requisito_antigo])

    body = { "artefato": artefato.id, "finalidade": "Armazenar dados de clientes", "observacao": "Retenção por 10 anos", "elementos": [elemento_novo.id], "requisitos": [requisito_novo.id],
    }
    url = f"{URL_PADRAO}{tratamento.id}/"
    resp = api_client.put(url, body, format=FORMATO_PADRAO)

    assert resp.status_code == 200, resp.content

def test_atualizar_tratamento_parcialmente_retorna_200(api_client):
    artefato = criar_artefato_hu()
    elemento = criar_elemento_lgpd()
    requisito = criar_requisito()
    tratamento = Tratamento.objects.create(artefato=artefato, finalidade="emitir nota fiscal", observacao="dados mantidos por 5 anos")
    tratamento.elementos.set([elemento])
    tratamento.requisitos.set([requisito])
    url = f"{URL_PADRAO}{tratamento.id}/"

    body = {"finalidade": "emitir boleto", "observacao": "dado mantido por 3 anos"}
    resp = api_client.patch(url, body, format=FORMATO_PADRAO)

    assert resp.status_code == 200, resp.content

def test_str_de_dados_retorna_a_descricao():
    tratamento = Tratamento(finalidade="Coletar cpf do usuário")

    assert str(tratamento) == "Coletar cpf do usuário"