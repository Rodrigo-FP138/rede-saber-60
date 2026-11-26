"""Rotas HTTP da tabela tipo_usuario. Chamam o controller correspondente."""

from flask import Blueprint

from src.controllers import tipo_usuario as controller


rotas_tipo_usuario = Blueprint("tipo_usuario", __name__)

rotas_tipo_usuario.add_url_rule("/", view_func=controller.post_tipo_usuario, methods=["POST"])
rotas_tipo_usuario.add_url_rule("/", view_func=controller.get_lista, methods=["GET"])
rotas_tipo_usuario.add_url_rule("/<int:id_item>", view_func=controller.get_tipo_usuario, methods=["GET"])
rotas_tipo_usuario.add_url_rule("/<int:id_item>", view_func=controller.put_tipo_usuario, methods=["PUT"])
rotas_tipo_usuario.add_url_rule("/<int:id_item>", view_func=controller.delete_tipo_usuario, methods=["DELETE"])
