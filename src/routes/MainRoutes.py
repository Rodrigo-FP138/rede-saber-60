"""Centraliza as rotas de cada tabela e as entrega para a aplicação."""

from flask import Blueprint

from src.routes.tipo_usuario import rotas_tipo_usuario
from src.routes.endereco import rotas_endereco
from src.routes.usuario import rotas_usuario
from src.routes.instituicao import rotas_instituicao
from src.routes.usuario_instituicao import rotas_usuario_instituicao
from src.routes.encontro import rotas_encontro
from src.routes.encontro_cuidador import rotas_encontro_cuidador


main_routes = Blueprint("main", __name__)

main_routes.register_blueprint(rotas_tipo_usuario, url_prefix="/tipos-usuario")
main_routes.register_blueprint(rotas_endereco, url_prefix="/enderecos")
main_routes.register_blueprint(rotas_usuario, url_prefix="/usuarios")
main_routes.register_blueprint(rotas_instituicao, url_prefix="/instituicoes")
main_routes.register_blueprint(rotas_usuario_instituicao, url_prefix="/usuarios-instituicoes")
main_routes.register_blueprint(rotas_encontro, url_prefix="/encontros")
main_routes.register_blueprint(rotas_encontro_cuidador, url_prefix="/encontros-cuidadores")
