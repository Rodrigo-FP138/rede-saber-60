"""Sobe a API e entrega as rotas centralizadas em MainRoutes."""

import json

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
        try:
            github_csv.publicar_se_houver()
        except Exception as erro:
            print("Não foi possível publicar os CSV no GitHub:", erro, flush=True)
            resposta = app.response_class(
                response=json.dumps(
                    {"status": 502, "status_code": 502, "message": str(erro)},
                    ensure_ascii=False,
                ),
                status=502,
                mimetype="application/json",
            )
        return resposta

    return app


if __name__ == "__main__":
    criar_app().run(port=5000)
