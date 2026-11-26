"""Controller da tabela tipo_usuario. Repassa a requisição para o serviço."""

from flask import jsonify, request

from src.services.API import tipo_usuario as servico


def _responder(resultado):
    return jsonify(resultado), resultado["status_code"]


def post_tipo_usuario():
    return _responder(servico.inserir_tipo_usuario(request.get_json(silent=True), request.content_type))


def put_tipo_usuario(id_item):
    return _responder(
        servico.atualizar_tipo_usuario(request.get_json(silent=True), id_item, request.content_type)
    )


def delete_tipo_usuario(id_item):
    return _responder(servico.excluir_tipo_usuario(id_item))


def get_lista():
    return _responder(servico.listar_tipo_usuario())


def get_tipo_usuario(id_item):
    return _responder(servico.buscar_tipo_usuario(id_item))
