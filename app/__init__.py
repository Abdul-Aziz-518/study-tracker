from flask import Flask 
def creating_app():
    app=Flask(__name__)

    from app import routes
    app.register_blueprint(routes.bp)

    return app