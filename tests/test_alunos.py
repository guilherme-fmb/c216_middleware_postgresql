import httpx
import time

BASE_URL = "http://api:8000/api/v1/alunos"


def esperar_api():
    for _ in range(30):
        try:
            resposta = httpx.get("http://api:8000/")
            if resposta.status_code == 200:
                return
        except Exception:
            pass
        time.sleep(1)


def setup_module(module):
    esperar_api()
    httpx.delete(f"{BASE_URL}/")


def test_criar_alunos_ges():
    httpx.delete(f"{BASE_URL}/")

    for i in range(1, 4):
        resposta = httpx.post(f"{BASE_URL}/", json={
            "nome": f"Aluno GES {i}",
            "email": f"aluno_ges{i}@ges.inatel.br",
            "curso": "GES"
        })
        assert resposta.status_code == 200
        dados = resposta.json()
        assert dados["id"] == f"GES{i}"
        assert dados["curso"] == "GES"
        assert dados["matricula"] == i


def test_criar_alunos_gec():
    httpx.delete(f"{BASE_URL}/")

    for i in range(1, 4):
        resposta = httpx.post(f"{BASE_URL}/", json={
            "nome": f"Aluno GEC {i}",
            "email": f"aluno_gec{i}@gec.inatel.br",
            "curso": "GEC"
        })
        assert resposta.status_code == 200
        dados = resposta.json()
        assert dados["id"] == f"GEC{i}"
        assert dados["curso"] == "GEC"
        assert dados["matricula"] == i


def test_listar_alunos():
    httpx.delete(f"{BASE_URL}/")

    httpx.post(f"{BASE_URL}/", json={
        "nome": "Aluno 1",
        "email": "aluno1@ges.inatel.br",
        "curso": "GES"
    })
    httpx.post(f"{BASE_URL}/", json={
        "nome": "Aluno 2",
        "email": "aluno2@gec.inatel.br",
        "curso": "GEC"
    })

    resposta = httpx.get(f"{BASE_URL}/")
    assert resposta.status_code == 200
    assert len(resposta.json()) == 2


def test_buscar_aluno_por_id():
    httpx.delete(f"{BASE_URL}/")

    httpx.post(f"{BASE_URL}/", json={
        "nome": "Maria",
        "email": "maria@ges.inatel.br",
        "curso": "GES"
    })

    resposta = httpx.get(f"{BASE_URL}/GES1")
    assert resposta.status_code == 200
    assert resposta.json()["nome"] == "Maria"


def test_buscar_aluno_inexistente():
    resposta = httpx.get(f"{BASE_URL}/GES999")
    assert resposta.status_code == 404


def test_atualizar_aluno():
    httpx.delete(f"{BASE_URL}/")

    httpx.post(f"{BASE_URL}/", json={
        "nome": "Carlos",
        "email": "carlos@gec.inatel.br",
        "curso": "GEC"
    })

    resposta = httpx.patch(f"{BASE_URL}/GEC1", json={
        "nome": "Carlos Atualizado",
        "email": "carlos_novo@gec.inatel.br"
    })
    assert resposta.status_code == 200
    assert resposta.json()["nome"] == "Carlos Atualizado"
    assert resposta.json()["email"] == "carlos_novo@gec.inatel.br"


def test_deletar_aluno():
    httpx.delete(f"{BASE_URL}/")

    httpx.post(f"{BASE_URL}/", json={
        "nome": "Pedro",
        "email": "pedro@ges.inatel.br",
        "curso": "GES"
    })

    resposta = httpx.delete(f"{BASE_URL}/GES1")
    assert resposta.status_code == 200
    assert resposta.json()["mensagem"] == "Aluno deletado com sucesso"

    resposta = httpx.get(f"{BASE_URL}/GES1")
    assert resposta.status_code == 404


def test_id_nao_reutilizado():
    httpx.delete(f"{BASE_URL}/")

    httpx.post(f"{BASE_URL}/", json={
        "nome": "Aluno 1",
        "email": "aluno1@ges.inatel.br",
        "curso": "GES"
    })
    httpx.delete(f"{BASE_URL}/GES1")

    resposta = httpx.post(f"{BASE_URL}/", json={
        "nome": "Aluno 2",
        "email": "aluno2@ges.inatel.br",
        "curso": "GES"
    })
    assert resposta.status_code == 200
    assert resposta.json()["id"] == "GES2"


def test_persistencia():
    httpx.delete(f"{BASE_URL}/")

    httpx.post(f"{BASE_URL}/", json={
        "nome": "Persistente",
        "email": "persistente@ges.inatel.br",
        "curso": "GES"
    })

    resposta = httpx.get(f"{BASE_URL}/GES1")
    assert resposta.status_code == 200
    assert resposta.json()["nome"] == "Persistente"

    resposta = httpx.get(f"{BASE_URL}/")
    assert resposta.status_code == 200
    assert len(resposta.json()) == 1
