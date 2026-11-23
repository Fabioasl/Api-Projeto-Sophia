import pytest
from api.models.artefatoRequisito import ArtefatoRequisito
from api.models import Privacidade
from api.models import Requisitos
from api.models import HistoriaUsuario
from api.models import Cdu
URL_PADRAO = "/artefatoRequisito/"
FORMATO_PADRAO = "json"
pytestmark = pytest.mark.django_db

def criar_privacidade():
    requisito = Requisitos.objects.create(nome="Criptografia", descricao="Dados protegidos")
    privacidade = Privacidade.objects.create(consentimento="sim", contribuicao_pos="aju", contribuicao_neg="pre")
    privacidade.requisitos.add(requisito)
    return privacidade


def criar_hu():
    return HistoriaUsuario.objects.create(titulo="Criar conta", role="usuário", goal="poder criar uma conta", benefit="acessar o sistema")


def criar_cdu():
    return Cdu.objects.create(nome="Autenticar usuário", objetivo="Permitir o acesso ao sistema", pre_condicoes="Usuário cadastrado", pos_condicoes="Sessão iniciada")


def criar_artefato_hu(**extras):
    return ArtefatoRequisito.objects.create(historia_usuario=criar_hu(), privacidade=criar_privacidade(), **extras)


def criar_artefato_cdu(**extras):
    return ArtefatoRequisito.objects.create(caso_de_uso=criar_cdu(), privacidade=criar_privacidade(), **extras)

def post_artefato(api_client, **campos):
    return api_client.post(URL_PADRAO, campos, format=FORMATO_PADRAO)

def patch_artefato(api_client, artefato, **campos):
    return api_client.patch(f"{URL_PADRAO}{artefato.id}/", campos, format=FORMATO_PADRAO)



def test_criar_artefato_retorna_201(api_client):
    hu = criar_hu()
    privacidade = criar_privacidade()

    resp = post_artefato(
        api_client,
        historia_usuario=hu.id, privacidade=privacidade.id,
        exibe_dado_pessoal=True, dados_pessoais_exibidos="Nome, RG, CPF",
        exibe_dado_sensivel=True, dados_sensiveis_exibidos="Resultados de exames",
    )

    assert resp.status_code == 201, resp.content
    assert ArtefatoRequisito.objects.count() == 1

def test_criar_artefato_com_hu_e_cdu_retorna_400(api_client):
    resp = post_artefato(
        api_client,
        historia_usuario=criar_hu().id, caso_de_uso=criar_cdu().id,
        privacidade=criar_privacidade().id,
    )

    assert resp.status_code == 400, resp.content
    assert "non_field_errors" in resp.data

def test_criar_artefato_sem_hu_e_cdu_retorna_400(api_client):
    resp = post_artefato(api_client, privacidade=criar_privacidade().id)

    assert resp.status_code == 400, resp.content
    assert "non_field_errors" in resp.data

def test_criar_artefato_selecionando_dados_pessoais_sem_informar_quais_retorna_400(api_client):
    privacidade = criar_privacidade()
    cdu = criar_cdu()
    body = {"caso_de_uso": cdu.id, "privacidade": privacidade.id, "exibe_dado_pessoal": True, "dados_pessoais_exibidos": "", "exibe_dado_sensivel": False}

    resp = api_client.post(URL_PADRAO,body,format=FORMATO_PADRAO)

    assert resp.status_code == 400, resp.content
    assert "dados_pessoais_exibidos" in resp.data

def test_criar_artefato_sem_dados_pessoais_e_informar_quais_retorna_400(api_client):
    privacidade = criar_privacidade()
    cdu = criar_cdu()
    body = {"caso_de_uso": cdu.id, "privacidade": privacidade.id, "exibe_dado_pessoal": False, "dados_pessoais_exibidos": "Nome, Senha", "exibe_dado_sensivel": False}

    resp = api_client.post(URL_PADRAO,body,format=FORMATO_PADRAO)

    assert resp.status_code == 400, resp.content
    assert "dados_pessoais_exibidos" in resp.data


def test_criar_artefato_selecionando_dados_sensiveis_sem_informar_quais_retorna_400(api_client):
    privacidade = criar_privacidade()
    cdu = criar_cdu()
    body =  {"caso_de_uso": cdu.id, "privacidade": privacidade.id,  "exibe_dado_pessoal": False,  "exibe_dado_sensivel": True, "dados_sensiveis_exibidos": ""}

    resp = api_client.post(URL_PADRAO, body, format=FORMATO_PADRAO)

    assert resp.status_code == 400, resp.content
    assert "dados_sensiveis_exibidos" in resp.data

def test_criar_artefato_sem_dados_sensiveis_e_informar_quais_retorna_400(api_client):
    privacidade = criar_privacidade()
    cdu = criar_cdu()
    body =  {"caso_de_uso": cdu.id, "privacidade": privacidade.id,  "exibe_dado_pessoal": False,  "exibe_dado_sensivel": False, "dados_sensiveis_exibidos": "RG, CPF, CNPJ"}

    resp = api_client.post(URL_PADRAO, body, format=FORMATO_PADRAO)

    assert resp.status_code == 400, resp.content
    assert "dados_sensiveis_exibidos" in resp.data

def test_listar_artefato_retorna_200(api_client):
    a1 = criar_artefato_hu()
    a2 = criar_artefato_cdu()

    resp = api_client.get(URL_PADRAO)

    assert resp.status_code == 200

def test_deletar_artefato_retorna_204(api_client):
    artefato = criar_artefato_hu()

    resp = api_client.delete(f"{URL_PADRAO}{artefato.id}/")

    assert resp.status_code == 204

def test_deletar_artefato_inexistente_retorna_404(api_client):
    resp = api_client.delete(f"{URL_PADRAO}9999/")

    assert resp.status_code == 404

def test_atualizar_artefato_completamente_retorna_200(api_client):
    artefato = criar_artefato_hu()

    resp = api_client.put(
        f"{URL_PADRAO}{artefato.id}/",
        {
            "historia_usuario": artefato.historia_usuario.id,
            "privacidade": artefato.privacidade.id,
            "exibe_dado_pessoal": True, "dados_pessoais_exibidos": "Nome, RG, CPF",
            "exibe_dado_sensivel": True, "dados_sensiveis_exibidos": "Resultados de exames",
        },
        format=FORMATO_PADRAO,
    )

    assert resp.status_code == 200, resp.content

def test_atualizar_artefato_com_cdu_parcialmente_retorna_200(api_client):
    artefato = criar_artefato_cdu()

    resp = api_client.patch(
        f"{URL_PADRAO}{artefato.id}/",
        {"exibe_dado_sensivel": True, "dados_sensiveis_exibidos": "Resultados de exames"},
        format=FORMATO_PADRAO,
    )

    assert resp.status_code == 200, resp.content

def test_str_do_artefato_com_hu_retorna_titulo_da_hu(db):
    hu = HistoriaUsuario.objects.create(titulo="Criar conta", role="usuário", goal="criar conta", benefit="acessar")
    privacidade = Privacidade.objects.create(consentimento="sim", contribuicao_pos="aju", contribuicao_neg="pre")
    artefato = ArtefatoRequisito.objects.create(historia_usuario=hu, privacidade=privacidade)

    assert str(artefato) == f"Artefato {artefato.pk}: Criar conta"


def test_str_do_artefato_com_cdu_retorna_nome_do_cdu(db):
    cdu = Cdu.objects.create(nome="Autenticar", objetivo="Acesso", pre_condicoes="Cadastrado", pos_condicoes="Logado")
    privacidade = Privacidade.objects.create(consentimento="sim", contribuicao_pos="aju", contribuicao_neg="pre")
    artefato = ArtefatoRequisito.objects.create(caso_de_uso=cdu, privacidade=privacidade)

    assert str(artefato) == f"Artefato {artefato.pk}: Autenticar"

def test_atualizar_artefato_com_hu_parcialmente_retorna_200(api_client):
    artefato = criar_artefato_hu()

    resp = api_client.patch(
        f"{URL_PADRAO}{artefato.id}/",
        {"exibe_dado_sensivel": True, "dados_sensiveis_exibidos": "Resultados de exames"},
        format=FORMATO_PADRAO,
    )

    assert resp.status_code == 200, resp.content

def test_atualizar_somente_dados_pessoais_mantem_flag_salva_retorna_200(api_client):
    artefato = criar_artefato_hu(exibe_dado_pessoal=True, dados_pessoais_exibidos="Nome, CPF")

    resp = patch_artefato(api_client, artefato, dados_pessoais_exibidos="Nome, CPF, RG")

    assert resp.status_code == 200, resp.content

def test_desmarcar_dado_pessoal_sem_limpar_texto_salvo_retorna_400(api_client):
    artefato = criar_artefato_hu(exibe_dado_pessoal=True, dados_pessoais_exibidos="Nome, CPF")

    resp = patch_artefato(api_client, artefato, exibe_dado_pessoal=False)

    assert resp.status_code == 400, resp.content
    assert "dados_pessoais_exibidos" in resp.data

def test_limpar_dados_pessoais_com_flag_salva_marcada_retorna_400(api_client):
    artefato = criar_artefato_hu(exibe_dado_pessoal=True, dados_pessoais_exibidos="Nome, CPF")

    resp = patch_artefato(api_client, artefato, dados_pessoais_exibidos="")

    assert resp.status_code == 400, resp.content
    assert "dados_pessoais_exibidos" in resp.data

def test_informar_dados_pessoais_com_flag_salva_desmarcada_retorna_400(api_client):
    artefato = criar_artefato_hu()

    resp = patch_artefato(api_client, artefato, dados_pessoais_exibidos="Nome, CPF")

    assert resp.status_code == 400, resp.content
    assert "dados_pessoais_exibidos" in resp.data

def test_atualizar_somente_dados_sensiveis_mantem_flag_salva_retorna_200(api_client):
    artefato = criar_artefato_hu(exibe_dado_sensivel=True, dados_sensiveis_exibidos="Resultados de exames")

    resp = patch_artefato(api_client, artefato, dados_sensiveis_exibidos="Resultados de exames, diagnósticos")

    assert resp.status_code == 200, resp.content

def test_desmarcar_dado_sensivel_sem_limpar_texto_salvo_retorna_400(api_client):
    artefato = criar_artefato_hu(exibe_dado_sensivel=True, dados_sensiveis_exibidos="Resultados de exames")

    resp = patch_artefato(api_client, artefato, exibe_dado_sensivel=False)

    assert resp.status_code == 400, resp.content
    assert "dados_sensiveis_exibidos" in resp.data

def test_limpar_dados_sensiveis_com_flag_salva_marcada_retorna_400(api_client):
    artefato = criar_artefato_hu(exibe_dado_sensivel=True, dados_sensiveis_exibidos="Resultados de exames")

    resp = patch_artefato(api_client, artefato, dados_sensiveis_exibidos="")

    assert resp.status_code == 400, resp.content
    assert "dados_sensiveis_exibidos" in resp.data

def test_informar_dados_sensiveis_com_flag_salva_desmarcada_retorna_400(api_client):
    artefato = criar_artefato_hu()

    resp = patch_artefato(api_client, artefato, dados_sensiveis_exibidos="Resultados de exames")

    assert resp.status_code == 400, resp.content
    assert "dados_sensiveis_exibidos" in resp.data


def test_criar_artefato_sem_informar_dados_pessoais_e_sensiveis_retorna_201(api_client):
    resp = post_artefato(
        api_client,
        historia_usuario=criar_hu().id,
        privacidade=criar_privacidade().id,
    )

    assert resp.status_code == 201, resp.content