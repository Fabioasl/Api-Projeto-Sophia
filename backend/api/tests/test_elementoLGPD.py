import pytest
from api.models.elementoLGPD import ElementoLGPD
pytestmark = pytest.mark.django_db
URL_PADRAO = "/elementoLGPD/"
FORMATO_PADRAO = "json"

def test_criar_elementoLGPD_retorna_201(api_client):
    body =  { "nome": "Coleta", "codigo": "LGPD-TRAT-01", "descricao": "Operação de obtenção de dados pessoais junto ao titular ou a terceiros.", "referencia": "Art. 5º, X"}
    resp = api_client.post(URL_PADRAO,body, format=FORMATO_PADRAO)

    assert resp.status_code ==  201,resp.content

def test_criar_elementoLGPD_com_nome_maior_que_50_retorna_400(api_client):

    resp = api_client.post("/elementoLGPD/",{ "nome": "Mecanismo Automatizado de Consentimento e Tratamento de Dados Pessoais Sensíveis", "codigo": "LGPD-TRAT-01", "descricao": "Operação de obtenção de dados pessoais junto ao titular ou a terceiros.", "referencia": "Art. 5º, X"}, format="json")


    assert resp.status_code == 400, resp.content

def test_criar_elementoLGPD_com_codigo_maior_que_20_retorna_400(api_client):
    resp = api_client.post("/elementoLGPD/",{ "nome": "Mecanismo Automatizado de Consentimento e Tratamento de Dados Pessoais Sensíveis", "codigo": "REQ-SEC-LGPD-MODULO-01", "descricao": "Operação de obtenção de dados pessoais junto ao titular ou a terceiros.", "referencia": "Art. 5º, X"}, format="json")

    assert resp.status_code == 400, resp.content


def test_criar_elementoLGPD_com_descricao_maior_que_256_retorna_400(api_client):
    resp = api_client.post("/elementoLGPD/",{ "nome": "Mecanismo Automatizado de Consentimento e Tratamento de Dados Pessoais Sensíveis", "codigo": "LGPD-TRAT-01", "descricao": "Módulo de engenharia de software avançado, arquitetado especificamente para capturar, validar, criptografar e persistir o consentimento explícito do titular dos dados, mantendo uma trilha de auditoria imutável, cronológica e totalmente aderida aos requisitos estipulados pelos artigos normativos da Lei Geral de Proteção de Dados (LGPD).", "referencia": "Art. 5º, X"}, format="json")

    assert resp.status_code == 400, resp.content

def test_criar_elementoLGPD_com_referencia_maior_que_16_retorna_400(api_client):
    resp = api_client.post("/elementoLGPD/",{ "nome": "Coleta", "codigo": "LGPD-TRAT-01", "descricao": "Operação de obtenção de dados pessoais junto ao titular ou a terceiros.", "referencia": "Art. 7º, Inciso I da Lei 13.709"}, format="json")
    assert resp.status_code == 400, resp.content


def test_deletar_elementoLGPD_retona_204(api_client):

    elemento = ElementoLGPD.objects.create(nome="Coleta", codigo="LGPD-TRAT-01", descricao="Operação de obtenção de dados pessoais junto ao titular ou a terceiros.", referencia="Art. 5º, X")
    url = f"{URL_PADRAO}{elemento.id}/"
    resp = api_client.delete(url, format=FORMATO_PADRAO)

    assert resp.status_code ==  204,resp.content


def test_deletar_elementoLGPD_inexistente_retona_404(api_client):
    id = None
    url = f"{URL_PADRAO}{id}/"
    resp = api_client.delete(url, format=FORMATO_PADRAO)
    assert resp.status_code ==  404,resp.content


def test_atualizar_elementoLGPD_retonar_200(api_client):
    elemento = ElementoLGPD.objects.create(nome="w", codigo="x", descricao="y", referencia="z")
    url= f"{URL_PADRAO}{elemento.id}/"
    body = {"nome": "Armazenamento", "codigo": "LGPD-TRAT-02", "descricao": "Manutenção ou retenção de dados pessoais em repositório, físico ou digital.", "referencia": "Art. 5º, X"}
    resp = api_client.put(url,body, format=FORMATO_PADRAO)
    assert resp.status_code ==  200,resp.content

def test_atualizar_elemntoLGPD_parcialmente_retona_200(api_client):
    elemento = ElementoLGPD.objects.create(nome="Armazenamento", codigo="LGPD-TRAT-02", descricao="y", referencia="z")
    url = f"{URL_PADRAO}{elemento.id}/"
    body = {"descricao": "Manutenção ou retenção de dados pessoais em repositório, físico ou digital.", "referencia": "Art. 5º, X"}
    resp = api_client.patch(url, body, format=FORMATO_PADRAO)
    assert resp.status_code ==  200,resp.content

def test_listar_elemntoLGPD_retonar_200(api_client):
    ElementoLGPD.objects.create(nome="Eliminação", codigo="LGPD-TRAT-03", descricao="Exclusão de dados ou de conjunto de dados armazenados em banco de dados, independentemente do procedimento empregado.", referencia="Art. 5º, XIV")
    ElementoLGPD.objects.create(nome="Transmissão", codigo="LGPD-TRAT-04", descricao="Movimentação de dados pessoais por meio de redes ou canais de comunicação entre origem e destino.", referencia="Art. 5º, X")
    resp = api_client.get(URL_PADRAO, format=FORMATO_PADRAO)
    assert resp.status_code ==  200,resp.content