"""Rotas HTTP da tabela unidade_atendimento. Chamam o controller correspondente."""

from flask import Blueprint

from src.controllers import unidade_atendimento as controller


rotas_unidade_atendimento = Blueprint("unidade_atendimento", __name__)

rotas_unidade_atendimento.add_url_rule("/", view_func=controller.post_unidade_atendimento, methods=["POST"])
rotas_unidade_atendimento.add_url_rule("/", view_func=controller.get_lista, methods=["GET"])
rotas_unidade_atendimento.add_url_rule("/<int:id_item>", view_func=controller.get_unidade_atendimento, methods=["GET"])
rotas_unidade_atendimento.add_url_rule("/<int:id_item>", view_func=controller.put_unidade_atendimento, methods=["PUT"])
rotas_unidade_atendimento.add_url_rule("/<int:id_item>", view_func=controller.delete_unidade_atendimento, methods=["DELETE"])
