"""Leitura e gravação das tabelas em CSV, dentro de database/."""

import csv
from pathlib import Path

from src.utils import github_csv


PASTA = Path(__file__).resolve().parents[2] / "database"


def _arquivo(tabela):
    return PASTA / f"{tabela}.csv"


def listar(tabela, campos):
    arquivo = _arquivo(tabela)
    if not arquivo.exists():
        return []
    with arquivo.open(encoding="utf-8-sig", newline="") as origem:
        return list(csv.DictReader(origem))


def salvar(tabela, campos, linhas):
    PASTA.mkdir(parents=True, exist_ok=True)
    with _arquivo(tabela).open("w", encoding="utf-8-sig", newline="") as destino:
        escritor = csv.DictWriter(destino, fieldnames=campos, lineterminator="\r\n", extrasaction="ignore")
        escritor.writeheader()
        escritor.writerows(linhas)
    github_csv.agendar(_arquivo(tabela))


def proximo_id(linhas, campo_id):
    numeros = []
    for linha in linhas:
        try:
            numeros.append(int(linha.get(campo_id) or 0))
        except (TypeError, ValueError):
            continue
    return max(numeros, default=0) + 1


def inserir(tabela, campos, campo_id, dados):
    linhas = listar(tabela, campos)
    registro = {campo: "" if dados.get(campo) is None else str(dados.get(campo)) for campo in campos}
    registro[campo_id] = str(proximo_id(linhas, campo_id))
    linhas.append(registro)
    salvar(tabela, campos, linhas)
    return registro


def atualizar(tabela, campos, campo_id, dados):
    linhas = listar(tabela, campos)
    alvo = str(dados.get(campo_id))
    for indice, linha in enumerate(linhas):
        if str(linha.get(campo_id)) != alvo:
            continue
        novo = {campo: "" if dados.get(campo) is None else str(dados.get(campo)) for campo in campos}
        novo[campo_id] = alvo
        linhas[indice] = novo
        salvar(tabela, campos, linhas)
        return novo
    return None


def excluir(tabela, campos, campo_id, id_item):
    linhas = listar(tabela, campos)
    alvo = str(id_item)
    restantes = [linha for linha in linhas if str(linha.get(campo_id)) != alvo]
    if len(restantes) == len(linhas):
        return False
    salvar(tabela, campos, restantes)
    return True


def buscar_por_id(tabela, campos, campo_id, id_item):
    alvo = str(id_item)
    for linha in listar(tabela, campos):
        if str(linha.get(campo_id)) == alvo:
            return linha
    return None
