"""Controller da tabela unidade_atendimento. Repassa a requisição para o serviço."""

from flask import jsonify, request

from src.services.API import unidade_atendimento as servico


def _responder(resultado):
    return jsonify(resultado), resultado["status_code"]


def post_unidade_atendimento():
    return _responder(servico.inserir_unidade_atendimento(request.get_json(silent=True), request.content_type))


def put_unidade_atendimento(id_item):
    return _responder(
        servico.atualizar_unidade_atendimento(request.get_json(silent=True), id_item, request.content_type)
    )


def delete_unidade_atendimento(id_item):
    return _responder(servico.excluir_unidade_atendimento(id_item))


def get_lista():
    return _responder(servico.listar_unidade_atendimento())


def get_unidade_atendimento(id_item):
    return _responder(servico.buscar_unidade_atendimento(id_item))
