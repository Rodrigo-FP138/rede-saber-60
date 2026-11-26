"""Controller da tabela usuario_instituicao. Repassa a requisição para o serviço."""

from flask import jsonify, request

from src.services.API import usuario_instituicao as servico


def _responder(resultado):
    return jsonify(resultado), resultado["status_code"]


def post_usuario_instituicao():
    return _responder(servico.inserir_usuario_instituicao(request.get_json(silent=True), request.content_type))


def put_usuario_instituicao(id_item):
    return _responder(
        servico.atualizar_usuario_instituicao(request.get_json(silent=True), id_item, request.content_type)
    )


def delete_usuario_instituicao(id_item):
    return _responder(servico.excluir_usuario_instituicao(id_item))


def get_lista():
    return _responder(servico.listar_usuario_instituicao())


def get_usuario_instituicao(id_item):
    return _responder(servico.buscar_usuario_instituicao(id_item))
