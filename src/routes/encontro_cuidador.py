"""Rotas HTTP da tabela encontro_cuidador. Chamam o controller correspondente."""

from flask import Blueprint

from src.controllers import encontro_cuidador as controller


rotas_encontro_cuidador = Blueprint("encontro_cuidador", __name__)

rotas_encontro_cuidador.add_url_rule("/", view_func=controller.post_encontro_cuidador, methods=["POST"])
rotas_encontro_cuidador.add_url_rule("/", view_func=controller.get_lista, methods=["GET"])
rotas_encontro_cuidador.add_url_rule("/<int:id_item>", view_func=controller.get_encontro_cuidador, methods=["GET"])
rotas_encontro_cuidador.add_url_rule("/<int:id_item>", view_func=controller.put_encontro_cuidador, methods=["PUT"])
rotas_encontro_cuidador.add_url_rule("/<int:id_item>", view_func=controller.delete_encontro_cuidador, methods=["DELETE"])
