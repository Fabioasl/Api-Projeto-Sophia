import pytest
from api.models.dados import Dados
pytestmark = pytest.mark.django_db
URL_PADRAO = "/dados/"
FORMATO_PADRAO = "json"


def test_criar_dados_retorna_201(api_client):

    body = {"dado":True, "descricao":"dado sensível selecionado","tipo": "pes"} 
    resp = api_client.post(URL_PADRAO, body, format=FORMATO_PADRAO)

    assert resp.status_code == 201

def test_criar_dados_com_descricao_maior_que_256_retorna_400(api_client):

    resp = api_client.post("/dados/",{"dado":True, "descricao":"Dado sensível que identifica de forma única cada cidadão brasileiro perante a Receita Federal, sendo utilizado em cadastros, emissão de notas fiscais, contratos, serviços bancários e diversos outros processos que exigem a identificação precisa do titular, o que exige cuidados especiais de armazenamento, controle de acesso, registro de consultas e eliminação segura em conformidade com a LGPD.","tipo": "pes"},formato="json")

    assert resp.status_code == 400
def test_criar_dados_com_descricao_mas_sem_dado_pessoal_ou_sensivel(api_client):
    
    resp = api_client.post("/dados/",{"dado":False, "descricao":"Dado muito sensível","tipo": "pes"},formato="json")

    assert resp.status_code == 400

def test_listar_dados_retonar_200(api_client):
    Dados.objects.create(dado=True, descricao="Dado muito sensível inserido aqui",tipo= "pes")
    Dados.objects.create(dado=False, descricao="None", tipo="None")
    
    resp = api_client.get(URL_PADRAO)

    assert resp.status_code == 200



def test_deletar_dados_retorna_204(api_client):
    dado = Dados.objects.create(dado=False, descricao="None", tipo="None")

    url = f"{URL_PADRAO}{dado.id}/"

    resp = api_client.delete(url)

    assert resp.status_code == 204

def test_deletar_dados_inexistente_retonar_404(api_client):
    id = None
    url = f"{URL_PADRAO}{id}/"
    resp = api_client.delete(url)
    assert resp.status_code == 404


def test_atualizar_dados_retonar_200(api_client):
    dado = Dados.objects.create(dado=False, descricao="None", tipo="None")
    url = f"{URL_PADRAO}{dado.id}/"
    body = {"dado": True, "descricao": "CPF do usuário", "tipo": "sen"}

    resp = api_client.put(url,body,format=FORMATO_PADRAO)

    assert resp.status_code == 200

def test_atualizar_dados_parcialmente_retonar_200(api_client):

    dado = Dados.objects.create(dado=True, descricao="CPF do usuário", tipo="sen")
    url = f"{URL_PADRAO}{dado.id}/"
    body = {"descricao": "CNPJ do usuário", "tipo": "sen"}

    resp = api_client.patch(url,body,format=FORMATO_PADRAO)

    assert resp.status_code == 200