"""Controller da tabela cuidador_responsavel. Repassa a requisição para o serviço."""

from flask import jsonify, request

from src.services.API import cuidador_responsavel as servico


def _responder(resultado):
    return jsonify(resultado), resultado["status_code"]


def post_cuidador_responsavel():
    return _responder(servico.inserir_cuidador_responsavel(request.get_json(silent=True), request.content_type))


def put_cuidador_responsavel(id_item):
    return _responder(
        servico.atualizar_cuidador_responsavel(request.get_json(silent=True), id_item, request.content_type)
    )


def delete_cuidador_responsavel(id_item):
    return _responder(servico.excluir_cuidador_responsavel(id_item))


def get_lista():
    return _responder(servico.listar_cuidador_responsavel())


def get_cuidador_responsavel(id_item):
    return _responder(servico.buscar_cuidador_responsavel(id_item))
