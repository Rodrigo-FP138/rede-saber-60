"""Controller da tabela encontro_cuidador. Repassa a requisição para o serviço."""

from flask import jsonify, request

from src.services.API import encontro_cuidador as servico


def _responder(resultado):
    return jsonify(resultado), resultado["status_code"]


def post_encontro_cuidador():
    return _responder(servico.inserir_encontro_cuidador(request.get_json(silent=True), request.content_type))


def put_encontro_cuidador(id_item):
    return _responder(
        servico.atualizar_encontro_cuidador(request.get_json(silent=True), id_item, request.content_type)
    )


def delete_encontro_cuidador(id_item):
    return _responder(servico.excluir_encontro_cuidador(id_item))


def get_lista():
    return _responder(servico.listar_encontro_cuidador())


def get_encontro_cuidador(id_item):
    return _responder(servico.buscar_encontro_cuidador(id_item))
