import pytest
from api.models.artefatoRequisito import ArtefatoRequisito
from api.models import Privacidade
from api.models import Requisitos
from api.models import HistoriaUsuario
from api.models import Cdu
URL_PADRAO = "/artefatoRequisito/"
FORMATO_PADRAO = "json"
pytestmark = pytest.mark.django_db


def test_criar_artefato_retorna_201(api_client):
    requisito = Requisitos.objects.create(nome="Criptografia", descricao="Dados protegidos")
    privacidade = Privacidade.objects.create(consentimento="sim", contribuicao_pos="aju", contribuicao_neg="pre")
    privacidade.requisitos.add(requisito)
    hu = HistoriaUsuario.objects.create(titulo="Autenticar usuário", role="Permitir o acesso ao sistema", goal="Usuário cadastrado", benefit="Sessão iniciada")
    body = {"historia_usuario": hu.id,"privacidade": privacidade.id, "caso_de_uso": None, "exibe_dado_pessoal": True,"dados_pessoais_exibidos": "Nome, RG, CPF","exibe_dado_sensivel": True,"dados_sensiveis_exibidos": "Resultados de exames, diagnósticos"}
    resp = api_client.post(URL_PADRAO ,  body, format=FORMATO_PADRAO)

    assert resp.status_code == 201

def test_criar_artefato_com_hu_e_cdu_retorna_400(api_client):
    requisito = Requisitos.objects.create(nome="Criptografia", descricao="Dados protegidos")
    privacidade = Privacidade.objects.create(consentimento="sim", contribuicao_pos="aju", contribuicao_neg="pre")
    privacidade.requisitos.add(requisito)
    hu = HistoriaUsuario.objects.create(titulo="Criar conta", role="usuário", goal="poder criar uma conta", benefit="acessar o sistema")
    cdu = Cdu.objects.create(nome="Autenticar usuário", objetivo="Permitir o acesso ao sistema", pre_condicoes="Usuário cadastrado", pos_condicoes="Sessão iniciada")
    body = {"historia_usuario": hu.id,"privacidade": privacidade.id, "caso_de_uso": cdu.id, "exibe_dado_pessoal": True,"dados_pessoais_exibidos": "Nome, RG, CPF","exibe_dado_sensivel": True,"dados_sensiveis_exibidos": "Resultados de exames, diagnósticos"}
    resp = api_client.post(URL_PADRAO, body, format=FORMATO_PADRAO)

    assert resp.status_code == 400

def test_criar_artefato_sem_hu_e_cdu_retonar_400(api_client):
    requisito = Requisitos.objects.create(nome="Criptografia", descricao="Dados protegidos")
    privacidade = Privacidade.objects.create(consentimento="sim", contribuicao_pos="aju", contribuicao_neg="pre")
    privacidade.requisitos.add(requisito)

    
    resp = api_client.post("/artefatoRequisito/",{"historia_usuario": None,"privacidade": privacidade.id, "caso_de_uso": None, "exibe_dado_pessoal": True,"dados_pessoais_exibidos": "Nome, RG, CPF","exibe_dado_sensivel": True,"dados_sensiveis_exibidos": "Resultados de exames, diagnósticos"} , format="json")
    assert resp.status_code == 400

def test_criar_artefato_selecionando_dados_pessoais_sem_informar_quais_retorna_400(api_client):
    requisito = Requisitos.objects.create(nome="Criptografia", descricao="Dados protegidos")
    privacidade = Privacidade.objects.create(consentimento="sim", contribuicao_pos="aju", contribuicao_neg="pre")
    privacidade.requisitos.add(requisito)
    cdu = Cdu.objects.create(nome="Autenticar usuário", objetivo="Permitir o acesso ao sistema", pre_condicoes="Usuário cadastrado", pos_condicoes="Sessão iniciada")
    body = {"caso_de_uso": cdu.id, "privacidade": privacidade.id, "exibe_dado_pessoal": True, "dados_pessoais_exibidos": "", "exibe_dado_sensivel": False}

    resp = api_client.post(URL_PADRAO,body,format=FORMATO_PADRAO)

    assert resp.status_code == 400, resp.content
    assert "dados_pessoais_exibidos" in resp.data

def test_criar_artefato_sem_dados_pessoais_e_informar_quais_retorna_400(api_client):
    requisito = Requisitos.objects.create(nome="Criptografia", descricao="Dados protegidos")
    privacidade = Privacidade.objects.create(consentimento="sim", contribuicao_pos="aju", contribuicao_neg="pre")
    privacidade.requisitos.add(requisito)
    cdu = Cdu.objects.create(nome="Autenticar usuário", objetivo="Permitir o acesso ao sistema", pre_condicoes="Usuário cadastrado", pos_condicoes="Sessão iniciada")
    body = {"caso_de_uso": cdu.id, "privacidade": privacidade.id, "exibe_dado_pessoal": False, "dados_pessoais_exibidos": "Nome, Senha", "exibe_dado_sensivel": False}

    resp = api_client.post(URL_PADRAO,body,format=FORMATO_PADRAO)

    assert resp.status_code == 400, resp.content
    assert "dados_pessoais_exibidos" in resp.data


def test_criar_artefato_selecionando_dados_sensiveis_sem_informar_quais_retorna_400(api_client):
    requisito = Requisitos.objects.create(nome="Auditoria", descricao="Registro das ações realizadas no sistema")
    privacidade = Privacidade.objects.create(consentimento="nao", contribuicao_pos="gar", contribuicao_neg="com")
    privacidade.requisitos.add(requisito)
    cdu = Cdu.objects.create(nome="Excluir requisito", objetivo="Remover um requisito criado por engano", pre_condicoes="Requisito existente", pos_condicoes="Requisito removido da lista")
    body =  {"caso_de_uso": cdu.id, "privacidade": privacidade.id,  "exibe_dado_pessoal": False,  "exibe_dado_sensivel": True, "dados_sensiveis_exibidos": ""}

    resp = api_client.post(URL_PADRAO, body, format=FORMATO_PADRAO)

    assert resp.status_code == 400, resp.content
    assert "dados_sensiveis_exibidos" in resp.data



def test_criar_artefato_sem_dados_sensiveis_e_informar_quais_retorna_400(api_client):
    requisito = Requisitos.objects.create(nome="Auditoria", descricao="Registro das ações realizadas no sistema")
    privacidade = Privacidade.objects.create(consentimento="nao", contribuicao_pos="gar", contribuicao_neg="com")
    privacidade.requisitos.add(requisito)
    cdu = Cdu.objects.create(nome="Excluir requisito", objetivo="Remover um requisito criado por engano", pre_condicoes="Requisito existente", pos_condicoes="Requisito removido da lista")
    body =  {"caso_de_uso": cdu.id, "privacidade": privacidade.id,  "exibe_dado_pessoal": False,  "exibe_dado_sensivel": False, "dados_sensiveis_exibidos": "RG, CPF, CNPJ"}

    resp = api_client.post(URL_PADRAO, body, format=FORMATO_PADRAO)

    assert resp.status_code == 400, resp.content
    assert "dados_sensiveis_exibidos" in resp.data

def test_listar_artefato_retorna_200(api_client):
    requisito = Requisitos.objects.create(nome="Criptografia", descricao="Dados protegidos")
    privacidade = Privacidade.objects.create(consentimento="sim", contribuicao_pos="aju", contribuicao_neg="pre")
    privacidade.requisitos.add(requisito)
    cdu = Cdu.objects.create(nome="Listar requisitos", objetivo="Visualizar todos os requisitos do projeto", pre_condicoes="Usuário autenticado", pos_condicoes="Lista de requisitos exibida")


    ArtefatoRequisito.objects.create(caso_de_uso=cdu, privacidade=privacidade,historia_usuario =None,  exibe_dado_pessoal=True, dados_pessoais_exibidos="Nome, RG, CPF", exibe_dado_sensivel=True, dados_sensiveis_exibidos="Resultados de exames, diagnósticos")
    
    resp = api_client.get(URL_PADRAO)
    assert resp.status_code == 200

def test_deletar_artefato_retorna_204(api_client):
    requisito = Requisitos.objects.create(nome="Criptografia", descricao="Dados protegidos")
    privacidade = Privacidade.objects.create(consentimento="sim", contribuicao_pos="aju", contribuicao_neg="pre")
    privacidade.requisitos.add(requisito)
    hu = HistoriaUsuario.objects.create(titulo="Autenticar usuário", role="Permitir o acesso ao sistema", goal="Usuário cadastrado", benefit="Sessão iniciada")
    artefato = ArtefatoRequisito.objects.create(historia_usuario=hu, privacidade=privacidade, exibe_dado_pessoal=True, dados_pessoais_exibidos="Nome, RG, CPF", exibe_dado_sensivel=True,dados_sensiveis_exibidos="Resultados de exames, diagnósticos")
    url = f"{URL_PADRAO}{artefato.id}/"
    resp = api_client.delete(url)

    assert resp.status_code == 204

def test_deletar_artefato_inexistente_retorna_404(api_client):
    id = 9999
    url = f"{URL_PADRAO}{id}/"
 
    resp = api_client.delete(url)

    assert resp.status_code == 404

def test_atualizar_artefato_completamente_retorna_200(api_client):
    hu = HistoriaUsuario.objects.create(titulo="Criar conta", role="usuário", goal="poder criar uma conta", benefit="acessar o sistema")
    privacidade = Privacidade.objects.create(consentimento="sim", contribuicao_pos="aju", contribuicao_neg="pre")
    artefato = ArtefatoRequisito.objects.create(historia_usuario=hu, privacidade=privacidade)
    url = f"{URL_PADRAO}{artefato.id}/"
    body = {"historia_usuario": hu.id,"privacidade": privacidade.id,"exibe_dado_pessoal": True,"dados_pessoais_exibidos": "Nome, RG, CPF","exibe_dado_sensivel": True,"dados_sensiveis_exibidos": "Resultados de exames, diagnósticos"}
    resp = api_client.put(url,body,format=FORMATO_PADRAO)

    assert resp.status_code == 200

def test_atualizar_artefato_com_cdu_parcialmente_retorna_200(api_client):
    cdu = Cdu.objects.create(nome="Autenticar usuário", objetivo="Permitir o acesso ao sistema", pre_condicoes="Usuário cadastrado", pos_condicoes="Sessão iniciada")
    privacidade = Privacidade.objects.create(consentimento="sim", contribuicao_pos="aju", contribuicao_neg="pre")
    artefato = ArtefatoRequisito.objects.create(caso_de_uso=cdu, privacidade=privacidade)
    url = f"{URL_PADRAO}{artefato.id}/"
    body = {"exibe_dado_sensivel": True, "dados_sensiveis_exibidos": "Resultados de exames"}
    resp = api_client.patch(url,body,format=FORMATO_PADRAO)

    assert resp.status_code == 200,resp.content
