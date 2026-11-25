"""Rotas HTTP da tabela endereco. Chamam o controller correspondente."""

from flask import Blueprint

from src.controllers import endereco as controller


rotas_endereco = Blueprint("endereco", __name__)

rotas_endereco.add_url_rule("/", view_func=controller.post_endereco, methods=["POST"])
rotas_endereco.add_url_rule("/", view_func=controller.get_lista, methods=["GET"])
rotas_endereco.add_url_rule("/<int:id_item>", view_func=controller.get_endereco, methods=["GET"])
rotas_endereco.add_url_rule("/<int:id_item>", view_func=controller.put_endereco, methods=["PUT"])
rotas_endereco.add_url_rule("/<int:id_item>", view_func=controller.delete_endereco, methods=["DELETE"])
