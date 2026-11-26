"""Controller da tabela instituicao. Repassa a requisição para o serviço."""

from flask import jsonify, request

from src.services.API import instituicao as servico


def _responder(resultado):
    return jsonify(resultado), resultado["status_code"]


def post_instituicao():
    return _responder(servico.inserir_instituicao(request.get_json(silent=True), request.content_type))


def put_instituicao(id_item):
    return _responder(
        servico.atualizar_instituicao(request.get_json(silent=True), id_item, request.content_type)
    )


def delete_instituicao(id_item):
    return _responder(servico.excluir_instituicao(id_item))


def get_lista():
    return _responder(servico.listar_instituicao())


def get_instituicao(id_item):
    return _responder(servico.buscar_instituicao(id_item))
