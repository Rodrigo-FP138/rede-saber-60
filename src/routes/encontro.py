"""Rotas HTTP da tabela encontro. Chamam o controller correspondente."""

from flask import Blueprint

from src.controllers import encontro as controller


rotas_encontro = Blueprint("encontro", __name__)

rotas_encontro.add_url_rule("/", view_func=controller.post_encontro, methods=["POST"])
rotas_encontro.add_url_rule("/", view_func=controller.get_lista, methods=["GET"])
rotas_encontro.add_url_rule("/<int:id_item>", view_func=controller.get_encontro, methods=["GET"])
rotas_encontro.add_url_rule("/<int:id_item>", view_func=controller.put_encontro, methods=["PUT"])
rotas_encontro.add_url_rule("/<int:id_item>", view_func=controller.delete_encontro, methods=["DELETE"])
