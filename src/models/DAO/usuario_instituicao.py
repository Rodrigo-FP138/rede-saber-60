"""DAO da tabela usuario_instituicao. Lê e grava database/usuario_instituicao.csv."""

from src.utils import csv_tabela


TABELA = "usuario_instituicao"
CAMPO_ID = "id_usuario_instituicao"
CAMPOS = ("id_usuario_instituicao", "id_usuario", "id_instituicao")


def insert_usuario_instituicao(dados):
    try:
        return csv_tabela.inserir(TABELA, CAMPOS, CAMPO_ID, dados)
    except Exception as erro:
        print("Erro ao inserir usuario_instituicao:", erro)
        return False


def update_usuario_instituicao(dados):
    try:
        return csv_tabela.atualizar(TABELA, CAMPOS, CAMPO_ID, dados)
    except Exception as erro:
        print("Erro ao atualizar usuario_instituicao:", erro)
        return False


def delete_usuario_instituicao(id_item):
    try:
        return csv_tabela.excluir(TABELA, CAMPOS, CAMPO_ID, id_item)
    except Exception as erro:
        print("Erro ao excluir usuario_instituicao:", erro)
        return False


def select_all_usuario_instituicao():
    try:
        return csv_tabela.listar(TABELA, CAMPOS)
    except Exception as erro:
        print("Erro ao listar usuario_instituicao:", erro)
        return False


def select_by_id_usuario_instituicao(id_item):
    try:
        return csv_tabela.buscar_por_id(TABELA, CAMPOS, CAMPO_ID, id_item)
    except Exception as erro:
        print("Erro ao buscar usuario_instituicao por id:", erro)
        return False
