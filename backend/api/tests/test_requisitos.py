import pytest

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

