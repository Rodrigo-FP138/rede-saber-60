"""Controller da tabela idoso. Repassa a requisição para o serviço."""

from flask import jsonify, request

from src.services.API import idoso as servico


def _responder(resultado):
    return jsonify(resultado), resultado["status_code"]


def post_idoso():
    return _responder(servico.inserir_idoso(request.get_json(silent=True), request.content_type))


def put_idoso(id_item):
    return _responder(
        servico.atualizar_idoso(request.get_json(silent=True), id_item, request.content_type)
    )


def delete_idoso(id_item):
    return _responder(servico.excluir_idoso(id_item))


def get_lista():
    return _responder(servico.listar_idoso())


def get_idoso(id_item):
    return _responder(servico.buscar_idoso(id_item))
