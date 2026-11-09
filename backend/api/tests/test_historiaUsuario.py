import pytest
from api.models import HistoriaUsuario
pytestmark = pytest.mark.django_db

URL_PADRAO = "/historiaUsuario/"
FORMATO_PADRAO = "json"
HU_VALIDA = {"titulo": "Criar conta", "role": "usuário", "goal": "poder criar uma conta", "benefit": "acessar o sistema e seus recursos"}
def test_criar_HU_retorna_201(api_client):

    resp = api_client.post(URL_PADRAO, HU_VALIDA , format=FORMATO_PADRAO)

    assert resp.status_code == 201,resp.content
def test_criar_HU_com_titulo_maior_que_50_retorna_400(api_client):
    body = {**HU_VALIDA, "titulo": "a" * 51}

    resp = api_client.post(URL_PADRAO, body,format=FORMATO_PADRAO)

    assert resp.status_code == 400, resp.content
def test_criar_HU_com_role_maior_que_256_retorna_400(api_client):
    body = {**HU_VALIDA, "role": "a" * 257}

    resp = api_client.post(URL_PADRAO, body, format=FORMATO_PADRAO)
    assert resp.status_code == 400, resp.content
    
def test_criar_HU_com_goal_maior_que_256_retorna_400(api_client):
    body = {**HU_VALIDA, "goal": "a" * 257}

    resp = api_client.post(URL_PADRAO, body, format=FORMATO_PADRAO)
    assert resp.status_code == 400, resp.content

def test_criar_HU_com_benefit_maior_que_256_retorna_400(api_client):
    body = {**HU_VALIDA, "benefit": "a" * 257}

    resp = api_client.post(URL_PADRAO, body, format=FORMATO_PADRAO)
    assert resp.status_code == 400, resp.content

def test_listar_HU_retorna_200(api_client):  

    HistoriaUsuario.objects.create(titulo="Excluir requisito", role="administrador", goal="poder excluir um requisito criado de forma errada", benefit="manter a lista de requisitos correta, sem registros indevidos")

    resp = api_client.get(URL_PADRAO)

    assert resp.status_code == 200,resp.content

def test_deletar_HU_retorna_204(api_client):    
    Hu = HistoriaUsuario.objects.create(titulo="Criar conta",role="usuário",goal="poder criar uma conta",benefit="acessar o sistema e seus recursos",
    )
    url = f"{URL_PADRAO}{Hu.id}/"
    resp = api_client.delete(url)
    assert resp.status_code == 204,resp.content  

def test_deletar_HU_inexistente_retorna_404(api_client):  
    url = f"{URL_PADRAO}9999/"  
    resp = api_client.delete(url)      
    assert resp.status_code == 404,resp.content


def test_atualizar_HU_retorna_200(api_client):
    Hu = HistoriaUsuario.objects.create(titulo="informação teste", role="informação teste", goal="informação teste", benefit="informação teste"  )
    url = f"{URL_PADRAO}{Hu.id}/"
    body =  {"titulo": "Como usuário, quero poder fazer login", "role": "Como usuário, quero poder fazer login para acessar minha conta, para que eu possa acessar minhas informações pessoais e recursos exclusivos.", "goal": "Como usuário, quero poder fzer login para acessar minha conta, para que eu possa acessar minhas informações pessoais e recursos exclusivos.", "benefit": "Como usuário, quero poder fazer login para acessar minha conta"}
    
    resp = api_client.put(url, body, format=FORMATO_PADRAO)

    assert resp.status_code == 200,resp.content
def test_atualizar_HU_parcialmente_retorna_200(api_client):

    Hu = HistoriaUsuario.objects.create(titulo="Como usuário, quero poder fazer login", role="Como usuário, quero poder fazer login para acessar minha conta", goal="informação teste", benefit="informação teste"  )
    body = {"goal": "Como usuário, quero poder fzer login para acessar minha conta, para que eu possa acessar minhas informações pessoais e recursos exclusivos.", "benefit": "Como usuário, quero poder fazer login para acessar minha conta"}
    url  = f"{URL_PADRAO}{Hu.id}/"
    resp = api_client.patch(url, body, format=FORMATO_PADRAO)

    assert resp.status_code == 200,resp.content

def test_str_da_HU_retorna_o_titulo():
    hu = HistoriaUsuario(titulo="Como usuário, quero poder fazer login")

    assert str(hu) == "Como usuário, quero poder fazer login"