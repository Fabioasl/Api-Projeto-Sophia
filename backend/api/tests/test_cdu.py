import pytest
from api.models.cdu import Cdu
pytestmark = pytest.mark.django_db
URL_PADRAO = "/cdu/"
FORMATO_PADRAO = "json"


def test_criar_cdu_retorna_201(api_client):
    body = {"nome": "artefato","objetivo": "criar artefato","pre_condicoes": "modelo estar criado","pos_condicoes": "rodar os comandos" }

    resp = api_client.post(URL_PADRAO,body, format=FORMATO_PADRAO)

    assert resp.status_code == 201

def test_listar_cdu_retornr_200(api_client):
    Cdu.objects.create(nome="Autenticar usuário", objetivo="Permitir o acesso ao sistema", pre_condicoes="Usuário cadastrado", pos_condicoes="Sessão iniciada")
    Cdu.objects.create(nome="Cadastrar requisito", objetivo="Registrar um novo requisito no projeto", pre_condicoes="Usuário autenticado", pos_condicoes="Requisito salvo na lista")
    resp = api_client.get(URL_PADRAO)
    assert resp.status_code == 200

def test_deletar_cdu_retorna_204(api_client):
    cdu = Cdu.objects.create(nome="Excluir requisito", objetivo="Remover um requisito criado por engano", pre_condicoes="Requisito existente", pos_condicoes="Requisito removido da lista")
    url = f"{URL_PADRAO}{cdu.id}/"
    resp = api_client.delete(url)

    assert resp.status_code == 204

def test_deletar_cdu_inexistente_retorna_404(api_client):
    id = None
    url = f"{URL_PADRAO}{id}/"
    resp = api_client.delete(url)

    assert resp.status_code == 404

def test_atualizar_cdu_retorna_200(api_client):
    cdu = Cdu.objects.create(nome="Listar requisitos", objetivo="Visualizar todos os requisitos do projeto", pre_condicoes="Usuário autenticado", pos_condicoes="Lista de requisitos exibida")

    body = {"nome": "Listar requisitos do projeto","objetivo": "Visualizar apenas os requisitos de um projeto específico","pre_condicoes": "Usuário autenticado e projeto selecionado","pos_condicoes": "Lista filtrada de requisitos exibida"}
    url = f"{URL_PADRAO}{cdu.id}/"
    resp = api_client.put(url,body, format=FORMATO_PADRAO)
    assert resp.status_code == 200

def test_atualizar_cdu_parcialmente_retorna_200(api_client):
    cdu = Cdu.objects.create(nome="x", objetivo="Visualizar todos os requisitos do projeto", pre_condicoes="Usuário autenticado", pos_condicoes="Lista de requisitos exibida")
    body = {"nome": "Listar requisitos do projeto","objetivo": "Visualizar apenas os requisitos de um projeto específico","pre_condicoes": "Usuário autenticado e projeto selecionado","pos_condicoes": "Lista filtrada de requisitos exibida"}
    url = f"{URL_PADRAO}{cdu.id}/"
    resp = api_client.put(url, body, format=FORMATO_PADRAO)
    assert resp.status_code == 200

