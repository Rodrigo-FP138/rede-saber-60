"""Publica os CSV alterados num commit do GitHub.

Serve à demonstração no Render, onde o disco é apagado a cada restart.
O commit acontece antes da resposta HTTP, porque uma tarefa em segundo
plano é interrompida quando o serviço devolve a resposta.

Variáveis lidas no serviço da API:
- GITHUB_TOKEN (também aceita GH_TOKEN)
- GITHUB_REPOSITORIO (também aceita GITHUB_REPO e GITHUB_REPOSITORY)
- GITHUB_BRANCH
"""

import base64
import os
import threading
from pathlib import Path

import requests


REPOSITORIO_PADRAO = "Rodrigo-FP138/rede-saber-60"
BRANCH_PADRAO = "main"
API = "https://api.github.com"

_trava = threading.Lock()
_pendentes = set()
_erro_configuracao = None
_aviso_local = False


def agendar(arquivo):
    """Guarda o CSV para o commit feito ao final deste pedido."""
    global _erro_configuracao
    if not _token():
        if os.environ.get("RENDER"):
            _erro_configuracao = (
                "A API no Render não está vendo o GITHUB_TOKEN. "
                "No serviço da API, a variável precisa ter exatamente esse nome, "
                "sem aspas, e o serviço precisa ser implantado de novo depois de salvá-la."
            )
        else:
            _avisar_local()
        return
    with _trava:
        _pendentes.add(Path(arquivo))


def publicar_se_houver():
    """Envia os CSV deste pedido. Não faz nada quando não houve gravação."""
    global _erro_configuracao
    if _erro_configuracao:
        mensagem = _erro_configuracao
        _erro_configuracao = None
        raise RuntimeError(mensagem)

    with _trava:
        arquivos = list(_pendentes)
        _pendentes.clear()
    if not arquivos:
        return

    _enviar(arquivos)
    nomes = ", ".join(_caminho(arquivo) for arquivo in arquivos)
    print(f"CSV publicado no GitHub: {nomes}", flush=True)


def anunciar():
    """Registra, sem mostrar o token, se a publicação está configurada."""
    if not _token():
        print("Publicação de CSV desligada: GITHUB_TOKEN ausente.", flush=True)
        return
    print(
        f"Publicação de CSV ligada para {_repositorio()} na branch {_branch()}.",
        flush=True,
    )


def _avisar_local():
    global _aviso_local
    if _aviso_local:
        return
    _aviso_local = True
    print("GITHUB_TOKEN ausente. O CSV fica só no disco deste processo.", flush=True)


def _limpar(valor):
    texto = str(valor or "").strip().strip('"').strip("'").strip()
    for prefixo in ("Bearer ", "bearer ", "token ", "Token "):
        if texto.startswith(prefixo):
            texto = texto[len(prefixo) :].strip()
    return texto


def _token():
    return _limpar(os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN"))


def _repositorio():
    bruto = _limpar(
        os.environ.get("GITHUB_REPOSITORIO")
        or os.environ.get("GITHUB_REPOSITORY")
        or os.environ.get("GITHUB_REPO")
        or REPOSITORIO_PADRAO
    )
    bruto = bruto.removesuffix(".git")
    if "github.com/" in bruto:
        bruto = bruto.split("github.com/", 1)[1]
    bruto = bruto.strip("/")
    return bruto or REPOSITORIO_PADRAO


def _branch():
    bruto = _limpar(os.environ.get("GITHUB_BRANCH") or BRANCH_PADRAO)
    for prefixo in ("refs/heads/", "heads/"):
        if bruto.startswith(prefixo):
            bruto = bruto[len(prefixo) :]
    return bruto or BRANCH_PADRAO


def _enviar(arquivos):
    token = _token()
    repositorio = _repositorio()
    branch = _branch()
    cabecalhos = {
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "rede-saber-60",
    }

    referencia = _pedir("GET", f"/repos/{repositorio}/git/ref/heads/{branch}", cabecalhos, repositorio, branch)
    commit_atual = referencia["object"]["sha"]
    commit = _pedir("GET", f"/repos/{repositorio}/git/commits/{commit_atual}", cabecalhos, repositorio, branch)
    arvore_base = commit["tree"]["sha"]

    arvore = []
    for arquivo in arquivos:
        conteudo = Path(arquivo).read_bytes()
        blob = _pedir(
            "POST",
            f"/repos/{repositorio}/git/blobs",
            cabecalhos,
            repositorio,
            branch,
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
        repositorio,
        branch,
        {"base_tree": arvore_base, "tree": arvore},
    )
    novo_commit = _pedir(
        "POST",
        f"/repos/{repositorio}/git/commits",
        cabecalhos,
        repositorio,
        branch,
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
        repositorio,
        branch,
        {"sha": novo_commit["sha"]},
    )


def _caminho(arquivo):
    arquivo = Path(arquivo).resolve()
    return arquivo.relative_to(arquivo.parent.parent).as_posix()


def _pedir(metodo, caminho, cabecalhos, repositorio, branch, corpo=None):
    resposta = requests.request(metodo, f"{API}{caminho}", headers=cabecalhos, json=corpo, timeout=30)
    if resposta.ok:
        if not resposta.content:
            return {}
        return resposta.json()

    detalhe = _detalhe(resposta)
    if resposta.status_code == 401:
        motivo = "O GITHUB_TOKEN foi recusado."
    elif resposta.status_code == 403:
        motivo = "O token não tem permissão para gravar neste repositório."
    elif resposta.status_code == 404:
        motivo = (
            "Repositório ou branch não encontrado. "
            "GITHUB_REPOSITORIO deve ser dono/nome e o token precisa ter acesso de escrita a esse repositório."
        )
    else:
        motivo = f"GitHub respondeu {resposta.status_code}."
    texto = f"{motivo} Destino: {repositorio}, branch {branch}."
    if detalhe:
        texto = f"{texto} {detalhe}"
    raise RuntimeError(texto)


def _detalhe(resposta):
    try:
        corpo = resposta.json()
    except ValueError:
        return resposta.text[:300].strip()
    if not isinstance(corpo, dict):
        return ""
    partes = [str(corpo.get("message") or "").strip()]
    for item in corpo.get("errors") or []:
        if isinstance(item, dict):
            partes.append(str(item.get("message") or item.get("code") or "").strip())
        else:
            partes.append(str(item).strip())
    return " ".join(parte for parte in partes if parte)[:500]
