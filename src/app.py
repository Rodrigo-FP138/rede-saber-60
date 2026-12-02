"""Sobe a API e entrega as rotas centralizadas em MainRoutes."""

from flask import Flask, request

from src.routes.MainRoutes import main_routes
from src.utils import github_csv


def criar_app():
    """Cria a aplicação e libera chamadas do front local."""
    app = Flask(__name__)
    app.url_map.strict_slashes = False
    app.register_blueprint(main_routes, url_prefix="/v1")
    github_csv.anunciar()

    @app.before_request
    def responder_preflight():
        if request.method == "OPTIONS":
            return "", 204

    @app.after_request
    def liberar_origem(resposta):
        resposta.headers["Access-Control-Allow-Origin"] = "*"
        resposta.headers["Access-Control-Allow-Headers"] = "Content-Type, Accept"
        resposta.headers["Access-Control-Allow-Methods"] = "GET, POST, PUT, DELETE, OPTIONS"
        return resposta

    @app.after_request
    def publicar_csv(resposta):
        github_csv.publicar_se_houver()
        return resposta

    return app


if __name__ == "__main__":
    criar_app().run(port=5000)
