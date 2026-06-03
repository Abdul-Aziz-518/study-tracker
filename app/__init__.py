import os
from pathlib import Path
from flask import Flask
from flask_sqlalchemy import SQLAlchemy

base_dir = Path(__file__).resolve().parent.parent

db = SQLAlchemy()

def creating_app(test_config=None):
    app = Flask(__name__, instance_relative_config=False)
    db_path = base_dir / 'study_tracker.db'
    app.config.from_mapping(
        SECRET_KEY='dev',
        SQLALCHEMY_DATABASE_URI=f"sqlite:///{db_path.as_posix()}",
        SQLALCHEMY_TRACK_MODIFICATIONS=False,
    )

    if test_config is not None:
        app.config.update(test_config)

    db.init_app(app)

    from app import routes
    app.register_blueprint(routes.bp)

    with app.app_context():
        db.create_all()

    return app