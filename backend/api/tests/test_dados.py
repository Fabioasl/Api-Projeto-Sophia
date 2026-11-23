import pytest
from api.models.dados import Dados
pytestmark = pytest.mark.django_db
URL_PADRAO = "/dados/"
FORMATO_PADRAO = "json"


def test_criar_dados_retorna_201(api_client):

    body = {"dado":True, "descricao":"dado sensível selecionado","tipo": "pes"} 
    resp = api_client.post(URL_PADRAO, body, format=FORMATO_PADRAO)

    assert resp.status_code == 201,resp.content

def test_criar_dados_com_descricao_maior_que_256_retorna_400(api_client):
    body = {"dado":True, "descricao":"a" * 257,"tipo": "pes"}

    resp = api_client.post(URL_PADRAO,body,formato=FORMATO_PADRAO)

    assert resp.status_code == 400,resp.content
def test_criar_dados_com_descricao_mas_sem_dado(api_client):
    body = {"dado":False, "descricao":"Dado muito sensível","tipo": "pes"}
    
    resp = api_client.post(URL_PADRAO , body, formato=FORMATO_PADRAO)

    assert resp.status_code == 400,resp.content
    assert resp.data["non_field_errors"][0] == "Descrição enviada, porém não existe dado pessoal ou sensível"

def test_listar_dados_retonar_200(api_client):
    Dados.objects.create(dado=True, descricao="Dado muito sensível inserido aqui",tipo= "pes")
    Dados.objects.create(dado=False, descricao="None", tipo="None")
    
    resp = api_client.get(URL_PADRAO)

    assert resp.status_code == 200,resp.content

def test_deletar_dados_retorna_204(api_client):
    dado = Dados.objects.create(dado=False, descricao="None", tipo="None")

    url = f"{URL_PADRAO}{dado.id}/"

    resp = api_client.delete(url)

    assert resp.status_code == 204, resp.content


def test_atualizar_dados_retonar_200(api_client):
    dado = Dados.objects.create(dado=False, descricao="None", tipo="None")
    url = f"{URL_PADRAO}{dado.id}/"
    body = {"dado": True, "descricao": "CPF do usuário", "tipo": "sen"}

    resp = api_client.put(url,body,format=FORMATO_PADRAO)

    assert resp.status_code == 200, resp.content

def test_atualizar_dados_parcialmente_retorna_200(api_client):

    dado = Dados.objects.create(dado=True, descricao="CPF do usuário", tipo="sen")
    url = f"{URL_PADRAO}{dado.id}/"
    body = {"descricao": "CNPJ do usuário", "tipo": "sen"}

    resp = api_client.patch(url,body,format=FORMATO_PADRAO)

    assert resp.status_code == 200, resp.content

def test_str_de_dados_retorna_a_descricao():
    dado = Dados(descricao="CPF do usuário")

    assert str(dado) == "CPF do usuário"

def test_atualizar_dados_parcialmente_sem_informar_descricao_com_dado_falso_retorna_400(api_client):
    registro = Dados.objects.create(dado=True, descricao="CPF")   

    resp = api_client.patch(f"{URL_PADRAO}{registro.id}/", {"dado": False}, format=FORMATO_PADRAO)

    assert resp.status_code == 400, resp.content