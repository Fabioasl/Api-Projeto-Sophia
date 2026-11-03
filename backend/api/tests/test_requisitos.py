import pytest
from api.models.requisitos import Requisitos
pytestmark = pytest.mark.django_db

URL_REQUISITOS = "/requisitos/"
FORMATO_PADRAO = "json"

def test_criar_requisito_retorna_201(api_client):
    body =  {"nome":  "Criptografia", "descricao" : "Dados protegidos em repouso" }
    resp = api_client.post(URL_REQUISITOS,body, format=FORMATO_PADRAO)

    assert resp.status_code == 201, resp.content
    assert resp.data["descricao"] == "Dados protegidos em repouso"

def test_criar_requisito_com_nome_maior_que_80_retorna_400(api_client):

    resp = api_client.post("/requisitos/", {"nome": "Mecanismo Automatizado de Consentimento e Tratamento de Dados Pessoais Sensíveis.", "descricao": "Dados protegidos em repouso"}, format="json")

    assert resp.status_code == 400, resp.content


def test_criar_requisito_com_descricao_maior_que_256_retorna_400(api_client):

    resp = api_client.post("/requisitos/", {"nome": "Tratamento de Dados Pessoais Sensíveis", "descricao": "O sistema deve prover um mecanismo robusto de anonimização e criptografia ponta a ponta para todos os dados pessoais sensíveis armazenados na base de dados relacional, garantindo que mesmo em caso de acesso não autorizado, as informações permaneçam ilegíveis e totalmente protegidas contra vazamentos, em total conformidade com as diretrizes de segurança da informação e exigências regulatórias da Lei Geral de Proteção de Dados (LGPD)."}, format="json")

    assert resp.status_code == 400, resp.content



def test_criar_requisito_sem_descricao_retorna_400(api_client):
    body = {"nome": "Criptografia"}
    resp = api_client.post(URL_REQUISITOS, body, format=FORMATO_PADRAO)

    assert resp.status_code == 400, resp.content
    assert "descricao" in resp.data

def test_deletar_requisito_retorna_204(api_client):
    requisito = Requisitos.objects.create(
        nome="Controle de Acesso", 
        descricao="Apenas usuários autorizados"
    )
    url_delete = f"{URL_REQUISITOS}{requisito.id}/"
    resp = api_client.delete(url_delete)

    assert resp.status_code == 204, resp.content
    assert not Requisitos.objects.filter(id=requisito.id).exists()

def test_deletar_requisito_inexistente_retorna_404(api_client):

    id = None
    resp = api_client.delete(f"{URL_REQUISITOS}{id}/")
    assert resp.status_code == 404, resp.content

def test_atualizar_por_completo_requisito_retorna_200(api_client):
    requisito = Requisitos.objects.create(
        nome="Andamento",
        descricao="Andamento do projeto"
    )   
    url = f"{URL_REQUISITOS}{requisito.id}/"
    body = {"nome": "Andamento Atualizado", "descricao": "Andamento do projeto atualizado"}
    resp = api_client.put(url, body, format=FORMATO_PADRAO)
    assert resp.status_code == 200, resp.content


def test_atualizar_parcial_requisito_retona_200(api_client):
    requisito = Requisitos.objects.create(
        nome="Rapidez",
    )
    url = f"{URL_REQUISITOS}{requisito.id}/"
    body = { "descricao": "Projeto deve responder em menos de 1 segundo"}
    resp = api_client.patch(url, body, format=FORMATO_PADRAO)
    assert resp.status_code == 200, resp.content

def test_listar_requisitos_retorna_200(api_client):
    Requisitos.objects.create(
        nome="Segurança",
        descricao="Proteção de dados"
    )
    Requisitos.objects.create(
        nome="Confiabilidade",
        descricao="Sistema confiável"
    )
    resp = api_client.get(URL_REQUISITOS, format=FORMATO_PADRAO)
    assert resp.status_code == 200, resp.content
    assert len(resp.data) == 2