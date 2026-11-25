"""DAO da tabela cuidador_responsavel. Lê e grava database/cuidador_responsavel.csv."""

from src.utils import csv_tabela


TABELA = "cuidador_responsavel"
CAMPO_ID = "id_cuidador_responsavel"
CAMPOS = ("id_cuidador_responsavel", "nome", "cpf", "telefone")


def insert_cuidador_responsavel(dados):
    try:
        return csv_tabela.inserir(TABELA, CAMPOS, CAMPO_ID, dados)
    except Exception as erro:
        print("Erro ao inserir cuidador_responsavel:", erro)
        return False


def update_cuidador_responsavel(dados):
    try:
        return csv_tabela.atualizar(TABELA, CAMPOS, CAMPO_ID, dados)
    except Exception as erro:
        print("Erro ao atualizar cuidador_responsavel:", erro)
        return False


def delete_cuidador_responsavel(id_item):
    try:
        return csv_tabela.excluir(TABELA, CAMPOS, CAMPO_ID, id_item)
    except Exception as erro:
        print("Erro ao excluir cuidador_responsavel:", erro)
        return False


def select_all_cuidador_responsavel():
    try:
        return csv_tabela.listar(TABELA, CAMPOS)
    except Exception as erro:
        print("Erro ao listar cuidador_responsavel:", erro)
        return False


def select_by_id_cuidador_responsavel(id_item):
    try:
        return csv_tabela.buscar_por_id(TABELA, CAMPOS, CAMPO_ID, id_item)
    except Exception as erro:
        print("Erro ao buscar cuidador_responsavel por id:", erro)
        return False
