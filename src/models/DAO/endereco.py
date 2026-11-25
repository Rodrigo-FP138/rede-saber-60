"""DAO da tabela endereco. Lê e grava database/endereco.csv."""

from src.utils import csv_tabela


TABELA = "endereco"
CAMPO_ID = "id_endereco"
CAMPOS = ("id_endereco", "cep", "cidade", "bairro", "rua")


def insert_endereco(dados):
    try:
        return csv_tabela.inserir(TABELA, CAMPOS, CAMPO_ID, dados)
    except Exception as erro:
        print("Erro ao inserir endereco:", erro)
        return False


def update_endereco(dados):
    try:
        return csv_tabela.atualizar(TABELA, CAMPOS, CAMPO_ID, dados)
    except Exception as erro:
        print("Erro ao atualizar endereco:", erro)
        return False


def delete_endereco(id_item):
    try:
        return csv_tabela.excluir(TABELA, CAMPOS, CAMPO_ID, id_item)
    except Exception as erro:
        print("Erro ao excluir endereco:", erro)
        return False


def select_all_endereco():
    try:
        return csv_tabela.listar(TABELA, CAMPOS)
    except Exception as erro:
        print("Erro ao listar endereco:", erro)
        return False


def select_by_id_endereco(id_item):
    try:
        return csv_tabela.buscar_por_id(TABELA, CAMPOS, CAMPO_ID, id_item)
    except Exception as erro:
        print("Erro ao buscar endereco por id:", erro)
        return False
