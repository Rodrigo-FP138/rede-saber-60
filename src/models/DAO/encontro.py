"""DAO da tabela encontro. Lê e grava database/encontro.csv."""

from src.utils import csv_tabela


TABELA = "encontro"
CAMPO_ID = "id_encontro"
CAMPOS = ("id_encontro", "id_crianca", "id_idoso", "id_instituicao", "data_encontro", "status")


def insert_encontro(dados):
    try:
        return csv_tabela.inserir(TABELA, CAMPOS, CAMPO_ID, dados)
    except Exception as erro:
        print("Erro ao inserir encontro:", erro)
        return False


def update_encontro(dados):
    try:
        return csv_tabela.atualizar(TABELA, CAMPOS, CAMPO_ID, dados)
    except Exception as erro:
        print("Erro ao atualizar encontro:", erro)
        return False


def delete_encontro(id_item):
    try:
        return csv_tabela.excluir(TABELA, CAMPOS, CAMPO_ID, id_item)
    except Exception as erro:
        print("Erro ao excluir encontro:", erro)
        return False


def select_all_encontro():
    try:
        return csv_tabela.listar(TABELA, CAMPOS)
    except Exception as erro:
        print("Erro ao listar encontro:", erro)
        return False


def select_by_id_encontro(id_item):
    try:
        return csv_tabela.buscar_por_id(TABELA, CAMPOS, CAMPO_ID, id_item)
    except Exception as erro:
        print("Erro ao buscar encontro por id:", erro)
        return False
