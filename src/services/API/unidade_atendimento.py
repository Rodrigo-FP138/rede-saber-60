"""Serviço da tabela unidade_atendimento. Valida a entrada e chama a DAO."""

from src.models.DAO import unidade_atendimento as dao
from src.utils import mensagens


OBRIGATORIOS = ("nome_unidade", "cidade")
CAMPO_ID = "id_unidade"


def _json(content_type):
    return bool(content_type) and "application/json" in content_type


def _invalido(dados):
    if not isinstance(dados, dict):
        return True
    for campo in OBRIGATORIOS:
        valor = dados.get(campo)
        if valor is None or (isinstance(valor, str) and not valor.strip()):
            return True
    return False


def _id(valor):
    try:
        numero = int(valor)
    except (TypeError, ValueError):
        return None
    return numero if numero > 0 else None


def inserir_unidade_atendimento(dados, content_type):
    try:
        if not _json(content_type):
            return mensagens.ERROR_CONTENT_TYPE
        if _invalido(dados):
            return mensagens.ERROR_REQUIRED_FIELDS
        resultado = dao.insert_unidade_atendimento(dados)
        if resultado:
            return {**mensagens.SUCCESS_CREATED_ITEM, "unidade_atendimento": resultado}
        return mensagens.ERROR_INTERNAL_SERVER_MODEL
    except Exception as erro:
        print(erro)
        return mensagens.ERROR_INTERNAL_SERVER_SERVICES


def atualizar_unidade_atendimento(dados, id_item, content_type):
    try:
        numero = _id(id_item)
        if not _json(content_type):
            return mensagens.ERROR_CONTENT_TYPE
        if numero is None or _invalido(dados):
            return mensagens.ERROR_REQUIRED_FIELDS
        existente = dao.select_by_id_unidade_atendimento(numero)
        if existente is False:
            return mensagens.ERROR_INTERNAL_SERVER_MODEL
        if not existente:
            return mensagens.ERROR_NOT_FOUND
        dados[CAMPO_ID] = numero
        if dao.update_unidade_atendimento(dados):
            return mensagens.SUCCESS_UPDATED_ITEM
        return mensagens.ERROR_INTERNAL_SERVER_MODEL
    except Exception as erro:
        print(erro)
        return mensagens.ERROR_INTERNAL_SERVER_SERVICES


def excluir_unidade_atendimento(id_item):
    try:
        numero = _id(id_item)
        if numero is None:
            return mensagens.ERROR_REQUIRED_FIELDS
        existente = dao.select_by_id_unidade_atendimento(numero)
        if existente is False:
            return mensagens.ERROR_INTERNAL_SERVER_MODEL
        if not existente:
            return mensagens.ERROR_NOT_FOUND
        if dao.delete_unidade_atendimento(numero):
            return mensagens.SUCCESS_DELETE_ITEM
        return mensagens.ERROR_NOT_DELETE
    except Exception as erro:
        print(erro)
        return mensagens.ERROR_INTERNAL_SERVER_SERVICES


def listar_unidade_atendimento():
    try:
        resultado = dao.select_all_unidade_atendimento()
        if resultado is False:
            return mensagens.ERROR_INTERNAL_SERVER_MODEL
        if resultado:
            return {**mensagens.SUCCESS_REQUEST, "unidades": resultado}
        return mensagens.ERROR_NOT_FOUND
    except Exception as erro:
        print(erro)
        return mensagens.ERROR_INTERNAL_SERVER_SERVICES


def buscar_unidade_atendimento(id_item):
    try:
        numero = _id(id_item)
        if numero is None:
            return mensagens.ERROR_REQUIRED_FIELDS
        resultado = dao.select_by_id_unidade_atendimento(numero)
        if resultado is False:
            return mensagens.ERROR_INTERNAL_SERVER_MODEL
        if resultado:
            return {**mensagens.SUCCESS_REQUEST, "unidade_atendimento": resultado}
        return mensagens.ERROR_NOT_FOUND
    except Exception as erro:
        print(erro)
        return mensagens.ERROR_INTERNAL_SERVER_SERVICES
