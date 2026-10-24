import pytest
from api.models.elementoLGPD import ElementoLGPD
pytestmark = pytest.mark.django_db


def test_criar_elementoLGPD_retorna_201(api_client):
    resp = api_client.post("/elementoLGPD/", { "nome": "Coleta", "codigo": "LGPD-TRAT-01", "descricao": "Operação de obtenção de dados pessoais junto ao titular ou a terceiros.", "referencia": "Art. 5º, X"}, format="json")

    assert resp.status_code ==  201


def test_deletar_elementoLGPD_retona_204(api_client):

    elemento = ElementoLGPD.objects.create(nome="Coleta", codigo="LGPD-TRAT-01", descricao="Operação de obtenção de dados pessoais junto ao titular ou a terceiros.", referencia="Art. 5º, X")

    resp = api_client.delete(f"/elementoLGPD/{elemento.id}/", format="json")

    assert resp.status_code ==  204


def test_deletar_elementoLGPD_inexistente_retona_404(api_client):
    resp = api_client.delete("/elementoLGPD/999/", format="json")
    assert resp.status_code ==  404


def test_atualizar_elementoLGPD_retonar_200(api_client):
    elemento = ElementoLGPD.objects.create(nome="w", codigo="x", descricao="y", referencia="z")
    resp = api_client.put(f"{"/elementoLGPD/"}{elemento.id}/", { "nome": "Armazenamento", "codigo": "LGPD-TRAT-02", "descricao": "Manutenção ou retenção de dados pessoais em repositório, físico ou digital.", "referencia": "Art. 5º, X"}, format="json")
    assert resp.status_code ==  200

def test_atualizar_elemntoLGPD_parcialmente_retona_200(api_client):
    elemento = ElementoLGPD.objects.create(nome="Armazenamento", codigo="LGPD-TRAT-02", descricao="y", referencia="z")
    resp = api_client.patch(f"{"/elementoLGPD/"}{elemento.id}/", { "nome": "Armazenamento", "codigo": "LGPD-TRAT-02", "descricao": "Manutenção ou retenção de dados pessoais em repositório, físico ou digital.", "referencia": "Art. 5º, X"}, format="json")
    assert resp.status_code ==  200

def test_listar_elemntoLGPD_retonar_200(api_client):
    ElementoLGPD.objects.create(nome="Eliminação", codigo="LGPD-TRAT-03", descricao="Exclusão de dados ou de conjunto de dados armazenados em banco de dados, independentemente do procedimento empregado.", referencia="Art. 5º, XIV")
    ElementoLGPD.objects.create(nome="Transmissão", codigo="LGPD-TRAT-04", descricao="Movimentação de dados pessoais por meio de redes ou canais de comunicação entre origem e destino.", referencia="Art. 5º, X")
    resp = api_client.get("/elementoLGPD/", format="json")
    assert resp.status_code ==  200