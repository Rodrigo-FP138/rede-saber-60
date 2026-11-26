"""Controller da tabela encontro. Repassa a requisição para o serviço."""

from flask import jsonify, request

from src.services.API import encontro as servico


def _responder(resultado):
    return jsonify(resultado), resultado["status_code"]


def post_encontro():
    return _responder(servico.inserir_encontro(request.get_json(silent=True), request.content_type))


def put_encontro(id_item):
    return _responder(
        servico.atualizar_encontro(request.get_json(silent=True), id_item, request.content_type)
    )


def delete_encontro(id_item):
    return _responder(servico.excluir_encontro(id_item))


def get_lista():
    return _responder(servico.listar_encontro())


def get_encontro(id_item):
    return _responder(servico.buscar_encontro(id_item))
