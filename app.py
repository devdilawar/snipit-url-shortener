import os

from flask import Flask

from config import Config
from models.url import db
from routes.url_routes import url_bp


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    app.register_blueprint(url_bp)

    with app.app_context():
        db_dir = os.path.join(os.path.dirname(__file__), 'database')
        os.makedirs(db_dir, exist_ok=True)
        db.create_all()  # Agar table exist nahi karti to bana degi

    return app


app = create_app()

if __name__ == '__main__':
    app.run(debug=True)