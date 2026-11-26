"""Rotas HTTP da tabela instituicao. Chamam o controller correspondente."""

from flask import Blueprint

from src.controllers import instituicao as controller


rotas_instituicao = Blueprint("instituicao", __name__)

rotas_instituicao.add_url_rule("/", view_func=controller.post_instituicao, methods=["POST"])
rotas_instituicao.add_url_rule("/", view_func=controller.get_lista, methods=["GET"])
rotas_instituicao.add_url_rule("/<int:id_item>", view_func=controller.get_instituicao, methods=["GET"])
rotas_instituicao.add_url_rule("/<int:id_item>", view_func=controller.put_instituicao, methods=["PUT"])
rotas_instituicao.add_url_rule("/<int:id_item>", view_func=controller.delete_instituicao, methods=["DELETE"])
