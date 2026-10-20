import pytest

pytestmark = pytest.mark.django_db

def test_criar_requisito_retonar_201(api_client):
    resp = api_client.post("/requisitos/", {"nome": "Criptografia"}, format="json")

    assert resp.status_code == 201
    assert resp.data["nome"] == "Criptografia"