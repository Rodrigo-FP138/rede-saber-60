"""Rotas HTTP da tabela cuidador_responsavel. Chamam o controller correspondente."""

from flask import Blueprint

from src.controllers import cuidador_responsavel as controller


rotas_cuidador_responsavel = Blueprint("cuidador_responsavel", __name__)

rotas_cuidador_responsavel.add_url_rule("/", view_func=controller.post_cuidador_responsavel, methods=["POST"])
rotas_cuidador_responsavel.add_url_rule("/", view_func=controller.get_lista, methods=["GET"])
rotas_cuidador_responsavel.add_url_rule("/<int:id_item>", view_func=controller.get_cuidador_responsavel, methods=["GET"])
rotas_cuidador_responsavel.add_url_rule("/<int:id_item>", view_func=controller.put_cuidador_responsavel, methods=["PUT"])
rotas_cuidador_responsavel.add_url_rule("/<int:id_item>", view_func=controller.delete_cuidador_responsavel, methods=["DELETE"])
