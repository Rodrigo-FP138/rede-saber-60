"""DAO da tabela crianca. Lê e grava database/crianca.csv."""

from src.utils import csv_tabela


TABELA = "crianca"
CAMPO_ID = "id_crianca"
CAMPOS = ("id_crianca", "nome", "data_nascimento", "genero", "id_cuidador_responsavel")


def insert_crianca(dados):
    try:
        return csv_tabela.inserir(TABELA, CAMPOS, CAMPO_ID, dados)
    except Exception as erro:
        print("Erro ao inserir crianca:", erro)
        return False


def update_crianca(dados):
    try:
        return csv_tabela.atualizar(TABELA, CAMPOS, CAMPO_ID, dados)
    except Exception as erro:
        print("Erro ao atualizar crianca:", erro)
        return False


def delete_crianca(id_item):
    try:
        return csv_tabela.excluir(TABELA, CAMPOS, CAMPO_ID, id_item)
    except Exception as erro:
        print("Erro ao excluir crianca:", erro)
        return False


def select_all_crianca():
    try:
        return csv_tabela.listar(TABELA, CAMPOS)
    except Exception as erro:
        print("Erro ao listar crianca:", erro)
        return False


def select_by_id_crianca(id_item):
    try:
        return csv_tabela.buscar_por_id(TABELA, CAMPOS, CAMPO_ID, id_item)
    except Exception as erro:
        print("Erro ao buscar crianca por id:", erro)
        return False
