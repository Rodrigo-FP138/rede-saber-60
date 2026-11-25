"""Rotas HTTP da tabela idoso. Chamam o controller correspondente."""

from flask import Blueprint

from src.controllers import idoso as controller


rotas_idoso = Blueprint("idoso", __name__)

rotas_idoso.add_url_rule("/", view_func=controller.post_idoso, methods=["POST"])
rotas_idoso.add_url_rule("/", view_func=controller.get_lista, methods=["GET"])
rotas_idoso.add_url_rule("/<int:id_item>", view_func=controller.get_idoso, methods=["GET"])
rotas_idoso.add_url_rule("/<int:id_item>", view_func=controller.put_idoso, methods=["PUT"])
rotas_idoso.add_url_rule("/<int:id_item>", view_func=controller.delete_idoso, methods=["DELETE"])
