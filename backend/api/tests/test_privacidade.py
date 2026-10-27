import pytest
from api.models.privacidade import Privacidade
from api.models.requisitos import Requisitos
pytestmark = pytest.mark.django_db


def test_criar_privacidade_retorna_201(api_client):
    requisito = Requisitos.objects.create(nome="Criptografia", descricao="Dados protegidos"),
    

    resp = api_client.post("/privacidade/",{"consentimento ": "sim","requisitos ": [requisito.id]," contribuicao_pos": "aju"," contribuicao_neg": "pre" }, format="json")

    assert resp.status_code == 201

def test_listar_privacidade_retorna_200(api_client):
    re1 = Requisitos.objects.create(nome="Controle de acesso", descricao="Acesso restrito a usuários autorizados")
    re2 = Requisitos.objects.create(nome="Criptografia", descricao="Dados protegidos em repouso e em trânsito")
    p1 = Privacidade.objects.create(consentimento="sim", contribuicao_pos="aju", contribuicao_neg="pre")
    p1.requisitos.add(re1)
    p1.requisitos.add(re2)

    p2 = Privacidade.objects.create(consentimento="nao", contribuicao_pos="gar", contribuicao_neg="com")
    p2.requisitos.add(re2)
    resp = api_client.get("/privacidade/", format="json")
    assert resp.status_code == 200

def test_deletar_privacidade_retorna_204(api_client):
    requisito = Requisitos.objects.create(nome="Minimização de dados", descricao="Coletar apenas os dados estritamente necessários")
    privacidade = Privacidade.objects.create(consentimento="sim", contribuicao_pos="gar", contribuicao_neg="com")
    privacidade.requisitos.add(requisito)
    resp = api_client.delete(f"/privacidade/{privacidade.id}/")

    assert resp.status_code == 204

def test_deletar_privacidade_inexistente_retorna_404(api_client):
    resp = api_client.delete(f"/privacidade/9999/")

    assert resp.status_code == 404

def test_atualizar_privacidade_retorna_200(api_client):
    privacidade = Privacidade.objects.create(consentimento="sim", contribuicao_pos="aju", contribuicao_neg="pre")
    requisito = Requisitos.objects.create(nome="Rastreabilidade", descricao="Vínculo entre cada requisito e sua origem no projeto")
    privacidade.add(requisito)

    resp = api_client.put(f"/privacidade/{requisito.id}/",{"consentimento ": "nao","requisitos ": []," contribuicao_pos": "gar"," contribuicao_neg": "com" }, format="json")
    assert resp.status_code == 200

def test_atualizar_privacidade_parcialmente_retorna_200(api_client):
    privacidade = Privacidade.objects.create(consentimento="sim", contribuicao_pos="aju", contribuicao_neg="pre")
    requisito = Requisitos.objects.create(nome="Rastreabilidade", descricao="Vínculo entre cada requisito e sua origem no projeto")
    privacidade.add(requisito)

    resp = api_client.put(f"/privacidade/{requisito.id}/",{"contribuicao_pos": "gar"}, format="json")
    assert resp.status_code == 200

    assert resp.status_code == 200

