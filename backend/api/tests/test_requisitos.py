import pytest
from api.models.requisitos import Requisitos
pytestmark = pytest.mark.django_db

URL_REQUISITOS = "/requisitos/"
FORMATO_PADRAO = "json"


def test_criar_requisito_com_descricao_retorna_descricao(api_client):
    resp = api_client.post(URL_REQUISITOS, {"nome":  "Criptografia", "descricao" : "Dados protegidos em repouso" }, format=FORMATO_PADRAO)

    assert resp.status_code == 201
    assert resp.data["descricao"] == "Dados protegidos em repouso"

def test_criar_requisito_sem_descricao_retorna_400(api_client):
    resp = api_client.post(URL_REQUISITOS, {"nome": "Criptografia"}, format=FORMATO_PADRAO)

    assert resp.status_code == 400
    assert "descricao" in resp.data

def test_deletar_requisito_retorna_204(api_client):
    requisito = Requisitos.objects.create(
        nome="Controle de Acesso", 
        descricao="Apenas usuários autorizados"
    )
    url_delete = f"{URL_REQUISITOS}{requisito.id}/"
    resp = api_client.delete(url_delete)

    assert resp.status_code == 204
    assert not Requisitos.objects.filter(id=requisito.id).exists()

def test_deletar_requisito_inexistente_retorna_404(api_client):

    id = None
    resp = api_client.delete(f"{URL_REQUISITOS}{id}/")
    assert resp.status_code == 404

def test_atualizar_por_completo_requisito_retorna_200(api_client):
    requisito = Requisitos.objects.create(
        nome="Andamento",
        descricao="Andamento do projeto"
    )   
    url = f"{URL_REQUISITOS}{requisito.id}/"
    resp = api_client.put(url, {"nome": "Andamento Atualizado", "descricao": "Andamento do projeto atualizado"}, format=FORMATO_PADRAO)
    assert resp.status_code == 200


def test_atualizar_parcial_requisito_retona_200(api_client):
    requisito = Requisitos.objects.create(
        nome="Rapidez",
    )

    resp = api_client.patch(f"{URL_REQUISITOS}{requisito.id}/", {"nome": "Rapidez", "descricao": "Projeto deve responder em menos de 1 segundo"})
    assert resp.status_code == 200
