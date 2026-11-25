"""Controller da tabela endereco. Repassa a requisição para o serviço."""

from flask import jsonify, request

from src.services.API import endereco as servico


def _responder(resultado):
    return jsonify(resultado), resultado["status_code"]


def post_endereco():
    return _responder(servico.inserir_endereco(request.get_json(silent=True), request.content_type))


def put_endereco(id_item):
    return _responder(
        servico.atualizar_endereco(request.get_json(silent=True), id_item, request.content_type)
    )


def delete_endereco(id_item):
    return _responder(servico.excluir_endereco(id_item))


def get_lista():
    return _responder(servico.listar_endereco())


def get_endereco(id_item):
    return _responder(servico.buscar_endereco(id_item))
