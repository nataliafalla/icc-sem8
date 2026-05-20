from flask import Flask
from config import Config

def create_app():
    app = Flask(__name__, template_folder='tienda/templates')
    app.config.from_object(Config)

    from tienda.controllers.producto_controller import producto_bp
    app.register_blueprint(producto_bp, url_prefix='/productos')

    @app.route("/")
    def inicio():
        return "<h1>Tienda en capas</h1><a href='/productos/'>Ver productos</a>"

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)
