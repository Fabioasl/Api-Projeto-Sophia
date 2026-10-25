import pytest
from api.models import HistoriaUsuario
pytestmark = pytest.mark.django_db

URL_PADRAO = "/historiaUsuario/"
FORMATO_PADRAO = "json"
def test_criar_HU_retorna_201(api_client):

    body = {"titulo": "Criar conta","role": "usuário","goal": "poder criar uma conta","benefit": "acessar o sistema e seus recursos",}

    resp = api_client.post(URL_PADRAO, body, format=FORMATO_PADRAO)

    assert resp.status_code == 201


def test_listar_HU_retorna_200(api_client):  

    HistoriaUsuario.objects.create(titulo="Excluir requisito", role="administrador", goal="poder excluir um requisito criado de forma errada", benefit="manter a lista de requisitos correta, sem registros indevidos")

    resp = api_client.get(URL_PADRAO, format=FORMATO_PADRAO)

    assert resp.status_code == 200

def test_deletar_HU_retorna_204(api_client):    
    Hu = HistoriaUsuario.objects.create(
        titulo="Criar conta",
        role="usuário",
        goal="poder criar uma conta",
        benefit="acessar o sistema e seus recursos",
    )
    url = f"{URL_PADRAO}{Hu.id}/"
    resp = api_client.delete(url, format=FORMATO_PADRAO)
    assert resp.status_code == 204  

def test_deletar_HU_inexistente_retorna_404(api_client):  
    id = None
    url = f"{URL_PADRAO}{id}/"  
    resp = api_client.delete(url, format=FORMATO_PADRAO)      
    assert resp.status_code == 404


def test_atualizar_HU_retorna_200(api_client):
    Hu = HistoriaUsuario.objects.create(titulo="informação teste", role="informação teste", goal="informação teste", benefit="informação teste"  )
    url = f"{URL_PADRAO}{Hu.id}/"
    body =  {"titulo": "Como usuário, quero poder fazer login para acessar minha conta", "role": "Como usuário, quero poder fazer login para acessar minha conta, para que eu possa acessar minhas informações pessoais e recursos exclusivos.", "goal": "Como usuário, quero poder fzer login para acessar minha conta, para que eu possa acessar minhas informações pessoais e recursos exclusivos.", "benefit": "Como usuário, quero poder fazer login para acessar minha conta"}
    
    resp = api_client.put(url, body, format=FORMATO_PADRAO)

    assert resp.status_code == 200
def test_atualizar_HU_parcialmente_retorna_200(api_client):

    Hu = HistoriaUsuario.objects.create(titulo="Como usuário, quero poder fazer login para acessar minha conta", role="Como usuário, quero poder fazer login para acessar minha conta", goal="informação teste", benefit="informação teste"  )
    body = {"goal": "Como usuário, quero poder fzer login para acessar minha conta, para que eu possa acessar minhas informações pessoais e recursos exclusivos.", "benefit": "Como usuário, quero poder fazer login para acessar minha conta"}
    url  = f"{URL_PADRAO}{Hu.id}/"
    resp = api_client.patch(url, body, format=FORMATO_PADRAO)

    assert resp.status_code == 200