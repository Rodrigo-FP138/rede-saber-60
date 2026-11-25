"""Sobe a API e entrega as rotas centralizadas em MainRoutes."""

from flask import Flask

from src.routes.MainRoutes import main_routes


def criar_app():
    app = Flask(__name__)
    app.url_map.strict_slashes = False
    app.register_blueprint(main_routes, url_prefix="/v1")
    return app


if __name__ == "__main__":
    criar_app().run(port=5000)
