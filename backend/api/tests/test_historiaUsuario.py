import pytest
from api.models import HistoriaUsuario
pytestmark = pytest.mark.django_db

def test_criar_HU_retorna_201(api_client):

    resp = api_client.post("/historiaUsuario/", {"titulo": "Criar conta","role": "usuário","goal": "poder criar uma conta","benefit": "acessar o sistema e seus recursos",}, format="json")

    assert resp.status_code == 201


def test_listar_HU_retorna_200(api_client):  

    HistoriaUsuario.objects.create(titulo="Excluir requisito", role="administrador", goal="poder excluir um requisito criado de forma errada", benefit="manter a lista de requisitos correta, sem registros indevidos")

    resp = api_client.get("/historiaUsuario/", format="json")

    assert resp.status_code == 200

def test_deletar_HU_retorna_204(api_client):    
    Hu = HistoriaUsuario.objects.create(
        titulo="Criar conta",
        role="usuário",
        goal="poder criar uma conta",
        benefit="acessar o sistema e seus recursos",
    )
    
    resp = api_client.delete(f"/historiaUsuario/{Hu.id}/", format="json")
    assert resp.status_code == 204  

def test_deletar_HU_inexistente_retorna_404(api_client):    
    resp = api_client.delete("/historiaUsuario/9999/", format="json")      
    assert resp.status_code == 404


def test_atualizar_HU_retorna_200(api_client):
    Hu = HistoriaUsuario.objects.create(titulo="informação teste", role="informação teste", goal="informação teste", benefit="informação teste"  )
    resp = api_client.put(f"/historiaUsuario/{Hu.id}/", {"titulo": "Como usuário, quero poder fazer login para acessar minha conta", "role": "Como usuário, quero poder fazer login para acessar minha conta, para que eu possa acessar minhas informações pessoais e recursos exclusivos.", "goal": "Como usuário, quero poder fzer login para acessar minha conta, para que eu possa acessar minhas informações pessoais e recursos exclusivos.", "benefit": "Como usuário, quero poder fazer login para acessar minha conta"}, format="json")
    assert resp.status_code == 200
def test_atualizar_HU_parcialmente_retorna_200(api_client):

    Hu = HistoriaUsuario.objects.create(titulo="Como usuário, quero poder fazer login para acessar minha conta", role="Como usuário, quero poder fazer login para acessar minha conta", goal="informação teste", benefit="informação teste"  )
    resp = api_client.patch(f"/historiaUsuario/{Hu.id}/", {"goal": "Como usuário, quero poder fzer login para acessar minha conta, para que eu possa acessar minhas informações pessoais e recursos exclusivos.", "benefit": "Como usuário, quero poder fazer login para acessar minha conta"}, format="json")

    assert resp.status_code == 200