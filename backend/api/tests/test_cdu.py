import pytest
from api.models.cdu import Cdu
pytestmark = pytest.mark.django_db


def test_criar_cdu_retorna_201(api_client):

    resp = api_client.post("/cdu/", {"nome": "artefato","objetivo": "criar artefato","pre_condicoes": "modelo estar criado","pos_condicoes": "rodar os comandos" }, format="json")

    assert resp.status_code == 201

def test_listar_cdu_retornr_200(api_client):
    Cdu.objects.create(nome="Autenticar usuário", objetivo="Permitir o acesso ao sistema", pre_condicoes="Usuário cadastrado", pos_condicoes="Sessão iniciada")
    Cdu.objects.create(nome="Cadastrar requisito", objetivo="Registrar um novo requisito no projeto", pre_condicoes="Usuário autenticado", pos_condicoes="Requisito salvo na lista")
    resp = api_client.get("/cdu/")
    assert resp.status_code == 200

def test_deletar_cdu_retorna_204(api_client):
    cdu = Cdu.objects.create(nome="Excluir requisito", objetivo="Remover um requisito criado por engano", pre_condicoes="Requisito existente", pos_condicoes="Requisito removido da lista")
    resp = api_client.delete(f"/cdu/{cdu.id}/")

    assert resp.status_code == 204

def test_deletar_cdu_inexistente_retorna_404(api_client):

    resp = api_client.delete(f"/cdu/9999/")

    assert resp.status_code == 404

def test_atualizar_cdu_retorna_200(api_client):
    cdu = Cdu.objects.create(nome="Listar requisitos", objetivo="Visualizar todos os requisitos do projeto", pre_condicoes="Usuário autenticado", pos_condicoes="Lista de requisitos exibida")

    resp = api_client.put(f"/cdu/{cdu.id}/", {"nome": "Listar requisitos do projeto","objetivo": "Visualizar apenas os requisitos de um projeto específico","pre_condicoes": "Usuário autenticado e projeto selecionado","pos_condicoes": "Lista filtrada de requisitos exibida"}, format="json")
    assert resp.status_code == 200

def test_atualizar_cdu_parcialmente_retorna_200(api_client):
    cdu = Cdu.objects.create(nome="Listar requisitos", objetivo="Visualizar todos os requisitos do projeto", pre_condicoes="Usuário autenticado", pos_condicoes="Lista de requisitos exibida")

    resp = api_client.put(f"/cdu/{cdu.id}/", {"nome": "Listar requisitos do projeto","objetivo": "Visualizar apenas os requisitos de um projeto específico","pre_condicoes": "Usuário autenticado e projeto selecionado","pos_condicoes": "Lista filtrada de requisitos exibida"}, format="json")
    assert resp.status_code == 200

