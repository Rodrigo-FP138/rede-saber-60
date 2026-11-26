"""DAO da tabela instituicao. Lê e grava database/instituicao.csv."""

from src.utils import csv_tabela


TABELA = "instituicao"
CAMPO_ID = "id_instituicao"
CAMPOS = ("id_instituicao", "nome", "email", "senha", "telefone", "id_endereco")


def insert_instituicao(dados):
    try:
        return csv_tabela.inserir(TABELA, CAMPOS, CAMPO_ID, dados)
    except Exception as erro:
        print("Erro ao inserir instituicao:", erro)
        return False


def update_instituicao(dados):
    try:
        return csv_tabela.atualizar(TABELA, CAMPOS, CAMPO_ID, dados)
    except Exception as erro:
        print("Erro ao atualizar instituicao:", erro)
        return False


def delete_instituicao(id_item):
    try:
        return csv_tabela.excluir(TABELA, CAMPOS, CAMPO_ID, id_item)
    except Exception as erro:
        print("Erro ao excluir instituicao:", erro)
        return False


def select_all_instituicao():
    try:
        return csv_tabela.listar(TABELA, CAMPOS)
    except Exception as erro:
        print("Erro ao listar instituicao:", erro)
        return False


def select_by_id_instituicao(id_item):
    try:
        return csv_tabela.buscar_por_id(TABELA, CAMPOS, CAMPO_ID, id_item)
    except Exception as erro:
        print("Erro ao buscar instituicao por id:", erro)
        return False
