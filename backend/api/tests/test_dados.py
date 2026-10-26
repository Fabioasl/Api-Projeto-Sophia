import pytest
from api.models.dados import Dados
pytestmark = pytest.mark.django_db


def test_criar_dados_retorna_201(api_client):

    resp = api_client.post("/dados/",{"dado":True, "descricao":"dado sensível selecionado","tipo": "pes", } ,format="json")

    assert resp.status_code == 201


def test_listar_dados_retonar_200(api_client):
    Dados.objects.create(dado=True, descricao="Dado muito sensível inserido aqui",tipo= "pes")
    Dados.objects.create(dado=False, descricao="None", tipo="None")
    
    resp = api_client.get("/dados/")

    assert resp.status_code == 200

def test_deletar_dados_retorna_204(api_client):
    dado = Dados.objects.create(dado=False, descricao="None", tipo="None")

    resp = api_client.delete(f"/dados/{dado.id}/")

    assert resp.status_code == 204

def test_deletar_dados_inexistente_retonar_404(api_client):
    resp = api_client.delete(f"/dados/9999/")
    assert resp.status_code == 404


def test_atualizar_dados_retonar_200(api_client):
    dado = Dados.objects.create(dado=False, descricao="None", tipo="None")

    resp = api_client.put(f"/dados/{dado.id}/",{"dado": True, "descricao": "CPF do usuário", "tipo": "sen"},format="json")

    assert resp.status_code == 200

def test_atualizar_dados_parcialmente_retonar_200(api_client):

    dado = Dados.objects.create(dado=True, descricao="CPF do usuário", tipo="sen")

    resp = api_client.patch(f"/dados/{dado.id}/",{"dado": True, "descricao": "CNPJ do usuário", "tipo": "sen"},format="json")

    assert resp.status_code == 200