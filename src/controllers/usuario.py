"""Controller da tabela usuario. Repassa a requisição para o serviço."""

from flask import jsonify, request

from src.services.API import usuario as servico


def _responder(resultado):
    return jsonify(resultado), resultado["status_code"]


def post_usuario():
    return _responder(servico.inserir_usuario(request.get_json(silent=True), request.content_type))


def put_usuario(id_item):
    return _responder(
        servico.atualizar_usuario(request.get_json(silent=True), id_item, request.content_type)
    )


def delete_usuario(id_item):
    return _responder(servico.excluir_usuario(id_item))


def get_lista():
    return _responder(servico.listar_usuario())


def get_usuario(id_item):
    return _responder(servico.buscar_usuario(id_item))


def get_idosos_disponiveis(id_item):
    """Lista os idosos que a criança pode encontrar na mesma instituição."""
    return _responder(servico.idosos_para_crianca(id_item))
