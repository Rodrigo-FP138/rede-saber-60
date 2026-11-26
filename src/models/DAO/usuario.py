"""DAO da tabela usuario. Lê e grava database/usuario.csv."""

from src.utils import csv_tabela


TABELA = "usuario"
CAMPO_ID = "id_usuario"
CAMPOS = ("id_usuario", "nome", "cpf", "data_nascimento", "genero", "email", "senha", "telefone", "id_tipo_usuario", "id_cuidador", "id_endereco")


def insert_usuario(dados):
    try:
        return csv_tabela.inserir(TABELA, CAMPOS, CAMPO_ID, dados)
    except Exception as erro:
        print("Erro ao inserir usuario:", erro)
        return False


def update_usuario(dados):
    try:
        return csv_tabela.atualizar(TABELA, CAMPOS, CAMPO_ID, dados)
    except Exception as erro:
        print("Erro ao atualizar usuario:", erro)
        return False


def delete_usuario(id_item):
    try:
        return csv_tabela.excluir(TABELA, CAMPOS, CAMPO_ID, id_item)
    except Exception as erro:
        print("Erro ao excluir usuario:", erro)
        return False


def select_all_usuario():
    try:
        return csv_tabela.listar(TABELA, CAMPOS)
    except Exception as erro:
        print("Erro ao listar usuario:", erro)
        return False


def select_by_id_usuario(id_item):
    try:
        return csv_tabela.buscar_por_id(TABELA, CAMPOS, CAMPO_ID, id_item)
    except Exception as erro:
        print("Erro ao buscar usuario por id:", erro)
        return False
