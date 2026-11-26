"""DAO da tabela encontro_cuidador. Lê e grava database/encontro_cuidador.csv."""

from src.utils import csv_tabela


TABELA = "encontro_cuidador"
CAMPO_ID = "id_encontro_cuidador"
CAMPOS = ("id_encontro_cuidador", "id_encontro", "id_usuario")


def insert_encontro_cuidador(dados):
    try:
        return csv_tabela.inserir(TABELA, CAMPOS, CAMPO_ID, dados)
    except Exception as erro:
        print("Erro ao inserir encontro_cuidador:", erro)
        return False


def update_encontro_cuidador(dados):
    try:
        return csv_tabela.atualizar(TABELA, CAMPOS, CAMPO_ID, dados)
    except Exception as erro:
        print("Erro ao atualizar encontro_cuidador:", erro)
        return False


def delete_encontro_cuidador(id_item):
    try:
        return csv_tabela.excluir(TABELA, CAMPOS, CAMPO_ID, id_item)
    except Exception as erro:
        print("Erro ao excluir encontro_cuidador:", erro)
        return False


def select_all_encontro_cuidador():
    try:
        return csv_tabela.listar(TABELA, CAMPOS)
    except Exception as erro:
        print("Erro ao listar encontro_cuidador:", erro)
        return False


def select_by_id_encontro_cuidador(id_item):
    try:
        return csv_tabela.buscar_por_id(TABELA, CAMPOS, CAMPO_ID, id_item)
    except Exception as erro:
        print("Erro ao buscar encontro_cuidador por id:", erro)
        return False
