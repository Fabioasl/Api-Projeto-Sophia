import pytest

pytestmark = pytest.mark.django_db

def test_criar_requisito_com_descricao_retorna_descricao(api_client):
    resp = api_client.post("/requisitos/", {"nome":  "Criptografia", "descricao" : "Dados protegidos em repouso" }, format="json")

    assert resp.status_code == 201
    assert resp.data["descricao"] == "Dados protegidos em repouso"
    
def test_criar_requisito_sem_descricao_retorna_400(api_client):
    resp = api_client.post("/requisitos/", {"nome": "Criptografia"}, format="json")

    assert resp.status_code == 400
    assert "descricao" in resp.data

