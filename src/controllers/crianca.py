"""Controller da tabela crianca. Repassa a requisição para o serviço."""

from flask import jsonify, request

from src.services.API import crianca as servico


def _responder(resultado):
    return jsonify(resultado), resultado["status_code"]


def post_crianca():
    return _responder(servico.inserir_crianca(request.get_json(silent=True), request.content_type))


def put_crianca(id_item):
    return _responder(
        servico.atualizar_crianca(request.get_json(silent=True), id_item, request.content_type)
    )


def delete_crianca(id_item):
    return _responder(servico.excluir_crianca(id_item))


def get_lista():
    return _responder(servico.listar_crianca())


def get_crianca(id_item):
    return _responder(servico.buscar_crianca(id_item))
