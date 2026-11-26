"""Rotas HTTP da tabela usuario_instituicao. Chamam o controller correspondente."""

from flask import Blueprint

from src.controllers import usuario_instituicao as controller


rotas_usuario_instituicao = Blueprint("usuario_instituicao", __name__)

rotas_usuario_instituicao.add_url_rule("/", view_func=controller.post_usuario_instituicao, methods=["POST"])
rotas_usuario_instituicao.add_url_rule("/", view_func=controller.get_lista, methods=["GET"])
rotas_usuario_instituicao.add_url_rule("/<int:id_item>", view_func=controller.get_usuario_instituicao, methods=["GET"])
rotas_usuario_instituicao.add_url_rule("/<int:id_item>", view_func=controller.put_usuario_instituicao, methods=["PUT"])
rotas_usuario_instituicao.add_url_rule("/<int:id_item>", view_func=controller.delete_usuario_instituicao, methods=["DELETE"])
