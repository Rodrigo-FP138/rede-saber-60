"""Serviço da tabela cuidador_responsavel. Valida a entrada e chama a DAO."""

from src.models.DAO import cuidador_responsavel as dao
from src.utils import mensagens


OBRIGATORIOS = ("nome", "cpf")
CAMPO_ID = "id_cuidador_responsavel"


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


def inserir_cuidador_responsavel(dados, content_type):
    try:
        if not _json(content_type):
            return mensagens.ERROR_CONTENT_TYPE
        if _invalido(dados):
            return mensagens.ERROR_REQUIRED_FIELDS
        resultado = dao.insert_cuidador_responsavel(dados)
        if resultado:
            return {**mensagens.SUCCESS_CREATED_ITEM, "cuidador_responsavel": resultado}
        return mensagens.ERROR_INTERNAL_SERVER_MODEL
    except Exception as erro:
        print(erro)
        return mensagens.ERROR_INTERNAL_SERVER_SERVICES


def atualizar_cuidador_responsavel(dados, id_item, content_type):
    try:
        numero = _id(id_item)
        if not _json(content_type):
            return mensagens.ERROR_CONTENT_TYPE
        if numero is None or _invalido(dados):
            return mensagens.ERROR_REQUIRED_FIELDS
        existente = dao.select_by_id_cuidador_responsavel(numero)
        if existente is False:
            return mensagens.ERROR_INTERNAL_SERVER_MODEL
        if not existente:
            return mensagens.ERROR_NOT_FOUND
        dados[CAMPO_ID] = numero
        if dao.update_cuidador_responsavel(dados):
            return mensagens.SUCCESS_UPDATED_ITEM
        return mensagens.ERROR_INTERNAL_SERVER_MODEL
    except Exception as erro:
        print(erro)
        return mensagens.ERROR_INTERNAL_SERVER_SERVICES


def excluir_cuidador_responsavel(id_item):
    try:
        numero = _id(id_item)
        if numero is None:
            return mensagens.ERROR_REQUIRED_FIELDS
        existente = dao.select_by_id_cuidador_responsavel(numero)
        if existente is False:
            return mensagens.ERROR_INTERNAL_SERVER_MODEL
        if not existente:
            return mensagens.ERROR_NOT_FOUND
        if dao.delete_cuidador_responsavel(numero):
            return mensagens.SUCCESS_DELETE_ITEM
        return mensagens.ERROR_NOT_DELETE
    except Exception as erro:
        print(erro)
        return mensagens.ERROR_INTERNAL_SERVER_SERVICES


def listar_cuidador_responsavel():
    try:
        resultado = dao.select_all_cuidador_responsavel()
        if resultado is False:
            return mensagens.ERROR_INTERNAL_SERVER_MODEL
        if resultado:
            return {**mensagens.SUCCESS_REQUEST, "cuidadores": resultado}
        return mensagens.ERROR_NOT_FOUND
    except Exception as erro:
        print(erro)
        return mensagens.ERROR_INTERNAL_SERVER_SERVICES


def buscar_cuidador_responsavel(id_item):
    try:
        numero = _id(id_item)
        if numero is None:
            return mensagens.ERROR_REQUIRED_FIELDS
        resultado = dao.select_by_id_cuidador_responsavel(numero)
        if resultado is False:
            return mensagens.ERROR_INTERNAL_SERVER_MODEL
        if resultado:
            return {**mensagens.SUCCESS_REQUEST, "cuidador_responsavel": resultado}
        return mensagens.ERROR_NOT_FOUND
    except Exception as erro:
        print(erro)
        return mensagens.ERROR_INTERNAL_SERVER_SERVICES
