"""DAO da tabela tipo_usuario. Lê e grava database/tipo_usuario.csv."""

from src.utils import csv_tabela


TABELA = "tipo_usuario"
CAMPO_ID = "id_tipo_usuario"
CAMPOS = ("id_tipo_usuario", "nome")


def insert_tipo_usuario(dados):
    try:
        return csv_tabela.inserir(TABELA, CAMPOS, CAMPO_ID, dados)
    except Exception as erro:
        print("Erro ao inserir tipo_usuario:", erro)
        return False


def update_tipo_usuario(dados):
    try:
        return csv_tabela.atualizar(TABELA, CAMPOS, CAMPO_ID, dados)
    except Exception as erro:
        print("Erro ao atualizar tipo_usuario:", erro)
        return False


def delete_tipo_usuario(id_item):
    try:
        return csv_tabela.excluir(TABELA, CAMPOS, CAMPO_ID, id_item)
    except Exception as erro:
        print("Erro ao excluir tipo_usuario:", erro)
        return False


def select_all_tipo_usuario():
    try:
        return csv_tabela.listar(TABELA, CAMPOS)
    except Exception as erro:
        print("Erro ao listar tipo_usuario:", erro)
        return False


def select_by_id_tipo_usuario(id_item):
    try:
        return csv_tabela.buscar_por_id(TABELA, CAMPOS, CAMPO_ID, id_item)
    except Exception as erro:
        print("Erro ao buscar tipo_usuario por id:", erro)
        return False
