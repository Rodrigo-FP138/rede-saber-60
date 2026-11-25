"""Centraliza as rotas de cada tabela e as entrega para a aplicação."""

from flask import Blueprint

from src.routes.cuidador_responsavel import rotas_cuidador_responsavel
from src.routes.idoso import rotas_idoso
from src.routes.crianca import rotas_crianca
from src.routes.endereco import rotas_endereco
from src.routes.unidade_atendimento import rotas_unidade_atendimento


main_routes = Blueprint("main", __name__)

main_routes.register_blueprint(rotas_cuidador_responsavel, url_prefix="/cuidadores")
main_routes.register_blueprint(rotas_idoso, url_prefix="/idosos")
main_routes.register_blueprint(rotas_crianca, url_prefix="/criancas")
main_routes.register_blueprint(rotas_endereco, url_prefix="/enderecos")
main_routes.register_blueprint(rotas_unidade_atendimento, url_prefix="/unidades")
