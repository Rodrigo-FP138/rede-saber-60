"""Publica os CSV alterados num commit do GitHub.

Serve à demonstração no Render, onde o disco é apagado a cada restart.
Só age quando GITHUB_TOKEN está definido. O repositório e a branch podem
ser trocados por GITHUB_REPOSITORIO e GITHUB_BRANCH.
"""

import base64
import os
import threading
from pathlib import Path

import requests


REPOSITORIO_PADRAO = "Rodrigo-FP138/rede-saber-60"
BRANCH_PADRAO = "main"
ESPERA_SEGUNDOS = 8
API = "https://api.github.com"

_trava = threading.Lock()
_pendentes = set()
_timer = None


def agendar(arquivo):
    """Marca um CSV e espera um pouco para juntar as gravações do mesmo cadastro."""
    if not _token():
        return
    global _timer
    with _trava:
        _pendentes.add(Path(arquivo))
        if _timer is not None:
            _timer.cancel()
        _timer = threading.Timer(ESPERA_SEGUNDOS, publicar)
        _timer.daemon = True
        _timer.start()


def publicar():
    """Cria um único commit com os CSV pendentes."""
    with _trava:
        arquivos = list(_pendentes)
        _pendentes.clear()
    if not arquivos:
        return
    try:
        _enviar(arquivos)
    except Exception as erro:
        print("Não foi possível publicar os CSV no GitHub:", erro)
        with _trava:
            _pendentes.update(arquivos)


def _token():
    return os.environ.get("GITHUB_TOKEN", "").strip()


def _enviar(arquivos):
    token = _token()
    repositorio = os.environ.get("GITHUB_REPOSITORIO", REPOSITORIO_PADRAO).strip() or REPOSITORIO_PADRAO
    branch = os.environ.get("GITHUB_BRANCH", BRANCH_PADRAO).strip() or BRANCH_PADRAO
    if not token:
        return

    cabecalhos = {
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "rede-saber-60",
    }

    referencia = _pedir("GET", f"/repos/{repositorio}/git/ref/heads/{branch}", cabecalhos)
    commit_atual = referencia["object"]["sha"]
    commit = _pedir("GET", f"/repos/{repositorio}/git/commits/{commit_atual}", cabecalhos)
    arvore_base = commit["tree"]["sha"]

    arvore = []
    for arquivo in arquivos:
        conteudo = Path(arquivo).read_bytes()
        blob = _pedir(
            "POST",
            f"/repos/{repositorio}/git/blobs",
            cabecalhos,
            {"content": base64.b64encode(conteudo).decode("ascii"), "encoding": "base64"},
        )
        arvore.append(
            {
                "path": _caminho(arquivo),
                "mode": "100644",
                "type": "blob",
                "sha": blob["sha"],
            }
        )

    nova_arvore = _pedir(
        "POST",
        f"/repos/{repositorio}/git/trees",
        cabecalhos,
        {"base_tree": arvore_base, "tree": arvore},
    )
    novo_commit = _pedir(
        "POST",
        f"/repos/{repositorio}/git/commits",
        cabecalhos,
        {
            "message": "Atualiza os CSV da demonstração.",
            "tree": nova_arvore["sha"],
            "parents": [commit_atual],
        },
    )
    _pedir(
        "PATCH",
        f"/repos/{repositorio}/git/refs/heads/{branch}",
        cabecalhos,
        {"sha": novo_commit["sha"]},
    )


def _caminho(arquivo):
    arquivo = Path(arquivo).resolve()
    return arquivo.relative_to(arquivo.parents[1]).as_posix()


def _pedir(metodo, caminho, cabecalhos, corpo=None):
    resposta = requests.request(metodo, f"{API}{caminho}", headers=cabecalhos, json=corpo, timeout=20)
    if resposta.status_code == 401:
        raise RuntimeError("O GITHUB_TOKEN foi recusado.")
    if resposta.status_code == 403:
        raise RuntimeError("O token não tem permissão para gravar no repositório.")
    if resposta.status_code == 404:
        raise RuntimeError("Repositório ou branch não encontrado.")
    if not resposta.ok:
        raise RuntimeError(f"GitHub respondeu {resposta.status_code}.")
    return resposta.json()
