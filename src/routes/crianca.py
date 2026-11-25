"""Rotas HTTP da tabela crianca. Chamam o controller correspondente."""

from flask import Blueprint

from src.controllers import crianca as controller


rotas_crianca = Blueprint("crianca", __name__)

rotas_crianca.add_url_rule("/", view_func=controller.post_crianca, methods=["POST"])
rotas_crianca.add_url_rule("/", view_func=controller.get_lista, methods=["GET"])
rotas_crianca.add_url_rule("/<int:id_item>", view_func=controller.get_crianca, methods=["GET"])
rotas_crianca.add_url_rule("/<int:id_item>", view_func=controller.put_crianca, methods=["PUT"])
rotas_crianca.add_url_rule("/<int:id_item>", view_func=controller.delete_crianca, methods=["DELETE"])
