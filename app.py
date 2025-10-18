from flask import Flask
import os
import sys

# Ensure project root is on path for imports
ROOT = os.path.dirname(__file__)
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from routes import bp
from extensions import db


def create_app():
    app = Flask(__name__, static_folder='static', template_folder='templates')
    basedir = os.path.abspath(os.path.dirname(__file__))
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'app.db')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    db.init_app(app)
    app.register_blueprint(bp)

    # Ensure DB exists
    with app.app_context():
        db.create_all()

    return app


app = create_app()


if __name__ == '__main__':
    app.run(host='127.0.0.1', port=8000, debug=True)
