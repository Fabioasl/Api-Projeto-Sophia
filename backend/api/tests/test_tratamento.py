import pytest
from api.models.privacidade import Privacidade
from api.models.historiaUsuario import HistoriaUsuario
from api.models.artefatoRequisito import ArtefatoRequisito
from api.models.elementoLGPD import ElementoLGPD
from api.models.requisitos import Requisitos
from api.models.tratamento import Tratamento
pytestmark = pytest.mark.django_db

def test_criar_tratamento_retorna_201(api_client):
    privacidade = Privacidade.objects.create(consentimento="sim", contribuicao_pos="aju", contribuicao_neg="pre")
    hu = HistoriaUsuario.objects.create(titulo="Criar conta", role="usuário", goal="poder criar uma conta", benefit="acessar o sistema")
    elemento = ElementoLGPD.objects.create(nome="Coleta", codigo="LGPD-TRAT-01", descricao="Obtenção de dados pessoais.", referencia="Art. 5º, X")
    artefato = ArtefatoRequisito.objects.create(historia_usuario=hu, privacidade=privacidade)
    requisito = Requisitos.objects.create(nome="Criptografia", descricao="Dados protegidos")

    resp = api_client.post("/tratamento/", {"artefato": artefato.id, "finalidade": "emitir nota fiscal", "observacao": "dados mantidos por 5 anos", "elementos": [elemento.id],"requisitos": [requisito.id]}, format="json")

    assert resp.status_code == 201, resp.content
def test_criar_tratamento_com_finalidade_maior_que_256_retorna_400(api_client):
    privacidade = Privacidade.objects.create(consentimento="sim", contribuicao_pos="aju", contribuicao_neg="pre")
    hu = HistoriaUsuario.objects.create(titulo="Criar conta", role="usuário", goal="poder criar uma conta", benefit="acessar o sistema")
    elemento = ElementoLGPD.objects.create(nome="Coleta", codigo="LGPD-TRAT-01", descricao="Obtenção de dados pessoais.", referencia="Art. 5º, X")
    artefato = ArtefatoRequisito.objects.create(historia_usuario=hu, privacidade=privacidade)
    requisito = Requisitos.objects.create(nome="Criptografia", descricao="Dados protegidos")

    resp = api_client.post("/tratamento/", {"artefato": artefato.id, "finalidade": "aqui vai um exemplo de finalidade bem grande para que possamos atingir o limite de 256 caracteres e validar o funcionamento proposto pelo teste acima, com isso em mente tenho que enrolar para esse teste crescer mais ainda e alcançar o limite exigido pelo teste", "observacao": "dados mantidos por 5 anos", "elementos": [elemento.id],"requisitos": [requisito.id]}, format="json")

    assert resp.status_code == 400, resp.content

def test_criar_tratamento_com_observacao_maior_que_256_retorna_400(api_client):
    privacidade = Privacidade.objects.create(consentimento="sim", contribuicao_pos="aju", contribuicao_neg="pre")
    hu = HistoriaUsuario.objects.create(titulo="Criar conta", role="usuário", goal="poder criar uma conta", benefit="acessar o sistema")
    elemento = ElementoLGPD.objects.create(nome="Coleta", codigo="LGPD-TRAT-01", descricao="Obtenção de dados pessoais.", referencia="Art. 5º, X")
    artefato = ArtefatoRequisito.objects.create(historia_usuario=hu, privacidade=privacidade)
    requisito = Requisitos.objects.create(nome="Criptografia", descricao="Dados protegidos")

    resp = api_client.post("/tratamento/", {"artefato": artefato.id, "finalidade": "alcançar o limite do teste", "observacao": "aqui vai um exemplo de observacao bem grande para que possamos atingir o limite de 256 caracteres e validar o funcionamento proposto pelo teste acima, com isso em mente tenho que enrolar para esse teste crescer mais ainda e alcançar o limite exigido pelo teste", "elementos": [elemento.id],"requisitos": [requisito.id]}, format="json")

    assert resp.status_code == 400, resp.content


def test_deletar_tratamento_retorna_204(api_client):
    privacidade = Privacidade.objects.create(consentimento="sim", contribuicao_pos="aju", contribuicao_neg="pre")
    hu = HistoriaUsuario.objects.create(titulo="Criar conta", role="usuário", goal="poder criar uma conta", benefit="acessar o sistema")
    artefato = ArtefatoRequisito.objects.create(historia_usuario=hu, privacidade=privacidade)
    elemento = ElementoLGPD.objects.create(nome="Coleta", codigo="LGPD-TRAT-01", descricao="Obtenção de dados pessoais.", referencia="Art. 5º, X")
    requisito = Requisitos.objects.create(nome="Criptografia", descricao="Dados protegidos")

    tratamento = Tratamento.objects.create(artefato=artefato, finalidade="Emitir nota fiscal")
    tratamento.elementos.set([elemento])
    tratamento.requisitos.set([requisito])

    resp = api_client.delete(f"/tratamento/{tratamento.id}/")

    assert resp.status_code == 204, resp.content



def test_listar_tratamento_retorna_200(api_client):
    privacidade = Privacidade.objects.create(consentimento="sim", contribuicao_pos="aju", contribuicao_neg="pre")
    hu = HistoriaUsuario.objects.create(titulo="Criar conta", role="usuário", goal="poder criar uma conta", benefit="acessar o sistema")
    artefato = ArtefatoRequisito.objects.create(historia_usuario=hu, privacidade=privacidade)
    elemento = ElementoLGPD.objects.create(nome="Coleta", codigo="LGPD-TRAT-01", descricao="Obtenção de dados pessoais.", referencia="Art. 5º, X")
    requisito = Requisitos.objects.create(nome="Criptografia", descricao="Dados protegidos")
    tratamento = Tratamento.objects.create(artefato=artefato, finalidade="Emitir nota fiscal")
    tratamento.elementos.set([elemento])
    tratamento.requisitos.set([requisito])

    resp = api_client.get("/tratamento/")

    assert resp.status_code == 200, resp.content

def test_atualizar_tratamento_completo_retorna_200(api_client):
    privacidade = Privacidade.objects.create(consentimento="sim", contribuicao_pos="aju", contribuicao_neg="pre")
    hu = HistoriaUsuario.objects.create(titulo="Criar conta", role="usuário", goal="poder criar uma conta", benefit="acessar o sistema")
    artefato = ArtefatoRequisito.objects.create(historia_usuario=hu, privacidade=privacidade)
    elemento1 = ElementoLGPD.objects.create(nome="Coleta", codigo="LGPD-TRAT-01", descricao="Obtenção de dados pessoais.", referencia="Art. 5º, X")
    elemento2 = ElementoLGPD.objects.create(nome="Armazenamento", codigo="LGPD-TRAT-02", descricao="Retenção de dados pessoais.", referencia="Art. 5º, X")
    requisito1 = Requisitos.objects.create(nome="Criptografia", descricao="Dados protegidos")
    requisito2 = Requisitos.objects.create(nome="Controle de acesso", descricao="Acesso restrito")
    tratamento = Tratamento.objects.create(artefato=artefato, finalidade="Emitir nota fiscal", observacao="Dados mantidos por 5 anos")
    tratamento.elementos.set([elemento1])
    tratamento.requisitos.set([requisito1])

    resp = api_client.put(f"/tratamento/{tratamento.id}/",{ "artefato": artefato.id, "finalidade": "Armazenar dados de clientes", "observacao": "Retenção por 10 anos", "elementos": [elemento2.id], "requisitos": [requisito2.id],
        }, format="json")

    assert resp.status_code == 200, resp.content




def test_atualizar_tratamento_parcialmente_retorna_200(api_client):
    privacidade = Privacidade.objects.create(consentimento="sim", contribuicao_pos="aju", contribuicao_neg="pre")
    hu = HistoriaUsuario.objects.create(titulo="Criar conta", role="usuário", goal="poder criar uma conta", benefit="acessar o sistema")
    elemento = ElementoLGPD.objects.create(nome="Coleta", codigo="LGPD-TRAT-01", descricao="Obtenção de dados pessoais.", referencia="Art. 5º, X")
    artefato = ArtefatoRequisito.objects.create(historia_usuario=hu, privacidade=privacidade)
    requisito = Requisitos.objects.create(nome="Criptografia", descricao="Dados protegidos")
    tratamento = Tratamento.objects.create(artefato=artefato, finalidade="emitir nota fiscal", observacao="dados mantidos por 5 anos")
    tratamento.elementos.set([elemento])
    tratamento.requisitos.set([requisito])

    body = {"finalidade": "emitir boleto", "observacao": "dado mantido por 3 anos"}
    resp = api_client.patch(f"/tratamento/{tratamento.id}/", body, format="json")

    assert resp.status_code == 200, resp.content
