"""Serviço da tabela tipo_usuario. Valida a entrada e chama a DAO."""

from src.models.DAO import tipo_usuario as dao
from src.utils import mensagens


OBRIGATORIOS = ("nome",)
CAMPO_ID = "id_tipo_usuario"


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


def inserir_tipo_usuario(dados, content_type):
    """Valida o JSON e insere um tipo de usuário."""
    try:
        if not _json(content_type):
            return mensagens.ERROR_CONTENT_TYPE
        if _invalido(dados):
            return mensagens.ERROR_REQUIRED_FIELDS
        resultado = dao.insert_tipo_usuario(dados)
        if resultado:
            return {**mensagens.SUCCESS_CREATED_ITEM, "tipo_usuario": resultado}
        return mensagens.ERROR_INTERNAL_SERVER_MODEL
    except Exception as erro:
        print(erro)
        return mensagens.ERROR_INTERNAL_SERVER_SERVICES


def atualizar_tipo_usuario(dados, id_item, content_type):
    try:
        numero = _id(id_item)
        if not _json(content_type):
            return mensagens.ERROR_CONTENT_TYPE
        if numero is None or _invalido(dados):
            return mensagens.ERROR_REQUIRED_FIELDS
        existente = dao.select_by_id_tipo_usuario(numero)
        if existente is False:
            return mensagens.ERROR_INTERNAL_SERVER_MODEL
        if not existente:
            return mensagens.ERROR_NOT_FOUND
        dados[CAMPO_ID] = numero
        if dao.update_tipo_usuario(dados):
            return mensagens.SUCCESS_UPDATED_ITEM
        return mensagens.ERROR_INTERNAL_SERVER_MODEL
    except Exception as erro:
        print(erro)
        return mensagens.ERROR_INTERNAL_SERVER_SERVICES


def excluir_tipo_usuario(id_item):
    try:
        numero = _id(id_item)
        if numero is None:
            return mensagens.ERROR_REQUIRED_FIELDS
        existente = dao.select_by_id_tipo_usuario(numero)
        if existente is False:
            return mensagens.ERROR_INTERNAL_SERVER_MODEL
        if not existente:
            return mensagens.ERROR_NOT_FOUND
        if dao.delete_tipo_usuario(numero):
            return mensagens.SUCCESS_DELETE_ITEM
        return mensagens.ERROR_NOT_DELETE
    except Exception as erro:
        print(erro)
        return mensagens.ERROR_INTERNAL_SERVER_SERVICES


def listar_tipo_usuario():
    try:
        resultado = dao.select_all_tipo_usuario()
        if resultado is False:
            return mensagens.ERROR_INTERNAL_SERVER_MODEL
        if resultado:
            return {**mensagens.SUCCESS_REQUEST, "tipos_usuario": resultado}
        return mensagens.ERROR_NOT_FOUND
    except Exception as erro:
        print(erro)
        return mensagens.ERROR_INTERNAL_SERVER_SERVICES


def buscar_tipo_usuario(id_item):
    try:
        numero = _id(id_item)
        if numero is None:
            return mensagens.ERROR_REQUIRED_FIELDS
        resultado = dao.select_by_id_tipo_usuario(numero)
        if resultado is False:
            return mensagens.ERROR_INTERNAL_SERVER_MODEL
        if resultado:
            return {**mensagens.SUCCESS_REQUEST, "tipo_usuario": resultado}
        return mensagens.ERROR_NOT_FOUND
    except Exception as erro:
        print(erro)
        return mensagens.ERROR_INTERNAL_SERVER_SERVICES
