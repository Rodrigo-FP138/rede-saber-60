"""Serviço da tabela usuario. Valida a entrada e chama a DAO."""

from src.models.DAO import usuario as dao
from src.utils import mensagens
from src.utils.cpf import apenas_digitos, cpf_valido


OBRIGATORIOS = ("nome", "email", "senha", "telefone", "id_tipo_usuario", "cpf")
CAMPO_ID = "id_usuario"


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


def _conferir_cpf(dados, id_atual=None):
    cpf = apenas_digitos(dados.get("cpf"))
    if not cpf_valido(cpf):
        return mensagens.ERROR_CPF
    usuarios = dao.select_all_usuario()
    if usuarios is False:
        return mensagens.ERROR_INTERNAL_SERVER_MODEL
    for usuario in usuarios:
        if id_atual is not None and str(usuario.get(CAMPO_ID)) == str(id_atual):
            continue
        if apenas_digitos(usuario.get("cpf")) == cpf:
            return mensagens.ERROR_CPF_DUPLICADO
    dados["cpf"] = cpf
    return None


def inserir_usuario(dados, content_type):
    try:
        if not _json(content_type):
            return mensagens.ERROR_CONTENT_TYPE
        if _invalido(dados):
            return mensagens.ERROR_REQUIRED_FIELDS
        erro_cpf = _conferir_cpf(dados)
        if erro_cpf:
            return erro_cpf
        resultado = dao.insert_usuario(dados)
        if resultado:
            return {**mensagens.SUCCESS_CREATED_ITEM, "usuario": resultado}
        return mensagens.ERROR_INTERNAL_SERVER_MODEL
    except Exception as erro:
        print(erro)
        return mensagens.ERROR_INTERNAL_SERVER_SERVICES


def atualizar_usuario(dados, id_item, content_type):
    try:
        numero = _id(id_item)
        if not _json(content_type):
            return mensagens.ERROR_CONTENT_TYPE
        if numero is None or _invalido(dados):
            return mensagens.ERROR_REQUIRED_FIELDS
        erro_cpf = _conferir_cpf(dados, numero)
        if erro_cpf:
            return erro_cpf
        existente = dao.select_by_id_usuario(numero)
        if existente is False:
            return mensagens.ERROR_INTERNAL_SERVER_MODEL
        if not existente:
            return mensagens.ERROR_NOT_FOUND
        dados[CAMPO_ID] = numero
        if dao.update_usuario(dados):
            return mensagens.SUCCESS_UPDATED_ITEM
        return mensagens.ERROR_INTERNAL_SERVER_MODEL
    except Exception as erro:
        print(erro)
        return mensagens.ERROR_INTERNAL_SERVER_SERVICES


def excluir_usuario(id_item):
    try:
        numero = _id(id_item)
        if numero is None:
            return mensagens.ERROR_REQUIRED_FIELDS
        existente = dao.select_by_id_usuario(numero)
        if existente is False:
            return mensagens.ERROR_INTERNAL_SERVER_MODEL
        if not existente:
            return mensagens.ERROR_NOT_FOUND
        if dao.delete_usuario(numero):
            return mensagens.SUCCESS_DELETE_ITEM
        return mensagens.ERROR_NOT_DELETE
    except Exception as erro:
        print(erro)
        return mensagens.ERROR_INTERNAL_SERVER_SERVICES


def listar_usuario():
    try:
        resultado = dao.select_all_usuario()
        if resultado is False:
            return mensagens.ERROR_INTERNAL_SERVER_MODEL
        if resultado:
            return {**mensagens.SUCCESS_REQUEST, "usuarios": resultado}
        return mensagens.ERROR_NOT_FOUND
    except Exception as erro:
        print(erro)
        return mensagens.ERROR_INTERNAL_SERVER_SERVICES


def buscar_usuario(id_item):
    try:
        numero = _id(id_item)
        if numero is None:
            return mensagens.ERROR_REQUIRED_FIELDS
        resultado = dao.select_by_id_usuario(numero)
        if resultado is False:
            return mensagens.ERROR_INTERNAL_SERVER_MODEL
        if resultado:
            return {**mensagens.SUCCESS_REQUEST, "usuario": resultado}
        return mensagens.ERROR_NOT_FOUND
    except Exception as erro:
        print(erro)
        return mensagens.ERROR_INTERNAL_SERVER_SERVICES
