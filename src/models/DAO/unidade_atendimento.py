"""DAO da tabela unidade_atendimento. Lê e grava database/unidade_atendimento.csv."""

from src.utils import csv_tabela


TABELA = "unidade_atendimento"
CAMPO_ID = "id_unidade"
CAMPOS = ("id_unidade", "nome_unidade", "cidade", "id_endereco")


def insert_unidade_atendimento(dados):
    try:
        return csv_tabela.inserir(TABELA, CAMPOS, CAMPO_ID, dados)
    except Exception as erro:
        print("Erro ao inserir unidade_atendimento:", erro)
        return False


def update_unidade_atendimento(dados):
    try:
        return csv_tabela.atualizar(TABELA, CAMPOS, CAMPO_ID, dados)
    except Exception as erro:
        print("Erro ao atualizar unidade_atendimento:", erro)
        return False


def delete_unidade_atendimento(id_item):
    try:
        return csv_tabela.excluir(TABELA, CAMPOS, CAMPO_ID, id_item)
    except Exception as erro:
        print("Erro ao excluir unidade_atendimento:", erro)
        return False


def select_all_unidade_atendimento():
    try:
        return csv_tabela.listar(TABELA, CAMPOS)
    except Exception as erro:
        print("Erro ao listar unidade_atendimento:", erro)
        return False


def select_by_id_unidade_atendimento(id_item):
    try:
        return csv_tabela.buscar_por_id(TABELA, CAMPOS, CAMPO_ID, id_item)
    except Exception as erro:
        print("Erro ao buscar unidade_atendimento por id:", erro)
        return False
