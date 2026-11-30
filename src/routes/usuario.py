"""Rotas HTTP da tabela usuario. Chamam o controller correspondente."""

from flask import Blueprint

from src.controllers import usuario as controller


rotas_usuario = Blueprint("usuario", __name__)

rotas_usuario.add_url_rule("/", view_func=controller.post_usuario, methods=["POST"])
rotas_usuario.add_url_rule("/", view_func=controller.get_lista, methods=["GET"])
rotas_usuario.add_url_rule("/<int:id_item>", view_func=controller.get_usuario, methods=["GET"])
rotas_usuario.add_url_rule(
    "/<int:id_item>/idosos",
    view_func=controller.get_idosos_disponiveis,
    methods=["GET"],
)
rotas_usuario.add_url_rule("/<int:id_item>", view_func=controller.put_usuario, methods=["PUT"])
rotas_usuario.add_url_rule("/<int:id_item>", view_func=controller.delete_usuario, methods=["DELETE"])
