import pytest
from api.models.cdu import Cdu
pytestmark = pytest.mark.django_db
URL_PADRAO = "/cdu/"
FORMATO_PADRAO = "json"
CDU_VALIDO = {"nome": "Gerenciar Histórias de Usuário e LGPD","objetivo": "Capacitar os desenvolvedores e analistas de requisitos a cadastrar, estruturar e auditar histórias de usuário e artefatos de conformidade regulatória, assegurando o correto mapeamento de categorias de dados.","pre_condicoes": "O operador do sistema deve possuir privilégios administrativos ativos, e a base de dados corporativa já deve conter o catálogo oficial de diretrizes regulatórias previamente importado.","pos_condicoes": "A história de usuário é persistida de forma íntegra no repositório relacional, com suas respectivas categorias devidamente classificadas e gerando registro de auditoria."
}


def test_criar_cdu_retorna_201(api_client):
    body = {"nome": "artefato","objetivo": "criar artefato","pre_condicoes": "modelo estar criado","pos_condicoes": "rodar os comandos" }

    resp = api_client.post(URL_PADRAO,body, format=FORMATO_PADRAO)

    assert resp.status_code == 201, resp.content

def test_criar_cdu_com_nome_maior_que_50_retorna_400(api_client):
    body = {**CDU_VALIDO, "nome": "a" * 51}

    resp = api_client.post(URL_PADRAO,body ,format=FORMATO_PADRAO)

    assert resp.status_code == 400, resp.content

def test_criar_cdu_com_objetivo_maior_que_256_retorna_400(api_client):
    body = {**CDU_VALIDO, "objetivo": "a" * 257}

    resp = api_client.post(URL_PADRAO,body ,format=FORMATO_PADRAO)

    assert resp.status_code == 400, resp.content

def test_criar_cdu_com_pre_condicoes_maior_que_256_retorna_400(api_client):
    body = {**CDU_VALIDO, "pre_condicoes": "a" * 257}

    resp = api_client.post(URL_PADRAO,body ,format=FORMATO_PADRAO)

    assert resp.status_code == 400, resp.content

def test_criar_cdu_com_pos_condicoes_maior_que_256_retorna_400(api_client):
    body = {**CDU_VALIDO, "pos_condicoes": "a" * 257}

    resp = api_client.post(URL_PADRAO,body ,format=FORMATO_PADRAO)

    assert resp.status_code == 400, resp.content

def test_listar_cdu_retornr_200(api_client):
    Cdu.objects.create(nome="Autenticar usuário", objetivo="Permitir o acesso ao sistema", pre_condicoes="Usuário cadastrado", pos_condicoes="Sessão iniciada")
    Cdu.objects.create(nome="Cadastrar requisito", objetivo="Registrar um novo requisito no projeto", pre_condicoes="Usuário autenticado", pos_condicoes="Requisito salvo na lista")
    resp = api_client.get(URL_PADRAO)
    assert resp.status_code == 200, resp.content

def test_deletar_cdu_retorna_204(api_client):
    cdu = Cdu.objects.create(nome="Excluir requisito", objetivo="Remover um requisito criado por engano", pre_condicoes="Requisito existente", pos_condicoes="Requisito removido da lista")
    url = f"{URL_PADRAO}{cdu.id}/"
    resp = api_client.delete(url)

    assert resp.status_code == 204, resp.content

def test_deletar_cdu_inexistente_retorna_404(api_client):
    id = None
    url = f"{URL_PADRAO}{id}/"
    resp = api_client.delete(url)

    assert resp.status_code == 404, resp.content

def test_atualizar_cdu_retorna_200(api_client):
    cdu = Cdu.objects.create(nome="Listar requisitos", objetivo="Visualizar todos os requisitos do projeto", pre_condicoes="Usuário autenticado", pos_condicoes="Lista de requisitos exibida")

    body = {"nome": "Listar requisitos do projeto","objetivo": "Visualizar apenas os requisitos de um projeto específico","pre_condicoes": "Usuário autenticado e projeto selecionado","pos_condicoes": "Lista filtrada de requisitos exibida"}
    url = f"{URL_PADRAO}{cdu.id}/"
    resp = api_client.put(url,body, format=FORMATO_PADRAO)
    assert resp.status_code == 200, resp.content

def test_atualizar_cdu_parcialmente_retorna_200(api_client):
    cdu = Cdu.objects.create(nome="x", objetivo="Visualizar todos os requisitos do projeto", pre_condicoes="Usuário autenticado", pos_condicoes="Lista de requisitos exibida")
    body = {"nome": "Listar requisitos do projeto","objetivo": "Visualizar apenas os requisitos de um projeto específico"}
    url = f"{URL_PADRAO}{cdu.id}/"
    resp = api_client.patch(url, body, format=FORMATO_PADRAO)
    assert resp.status_code == 200, resp.content

def test_str_do_cdu_retorna_o_nome():
    cdu = Cdu(nome="Coletar dados pessoais")

    assert str(cdu) == "Coletar dados pessoais"