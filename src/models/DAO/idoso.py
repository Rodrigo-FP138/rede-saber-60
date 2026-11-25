"""DAO da tabela idoso. Lê e grava database/idoso.csv."""

from src.utils import csv_tabela


TABELA = "idoso"
CAMPO_ID = "id_idoso"
CAMPOS = ("id_idoso", "cpf", "nome", "data_nascimento", "genero", "telefone", "id_cuidador_responsavel", "id_endereco")


def insert_idoso(dados):
    try:
        return csv_tabela.inserir(TABELA, CAMPOS, CAMPO_ID, dados)
    except Exception as erro:
        print("Erro ao inserir idoso:", erro)
        return False


def update_idoso(dados):
    try:
        return csv_tabela.atualizar(TABELA, CAMPOS, CAMPO_ID, dados)
    except Exception as erro:
        print("Erro ao atualizar idoso:", erro)
        return False


def delete_idoso(id_item):
    try:
        return csv_tabela.excluir(TABELA, CAMPOS, CAMPO_ID, id_item)
    except Exception as erro:
        print("Erro ao excluir idoso:", erro)
        return False


def select_all_idoso():
    try:
        return csv_tabela.listar(TABELA, CAMPOS)
    except Exception as erro:
        print("Erro ao listar idoso:", erro)
        return False


def select_by_id_idoso(id_item):
    try:
        return csv_tabela.buscar_por_id(TABELA, CAMPOS, CAMPO_ID, id_item)
    except Exception as erro:
        print("Erro ao buscar idoso por id:", erro)
        return False
