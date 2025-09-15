from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_marshmallow import Marshmallow
from flask_jwt_extended import JWTManager
from models import db
from auth import auth_bp
from posts import posts_bp
from comments import comments_bp

def create_app():
    app = Flask(__name__)

    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///blog.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["JWT_SECRET_KEY"] = "super-secret-key"

    db.init_app(app)
    ma = Marshmallow(app)
    jwt = JWTManager(app)
    
    app.register_blueprint(auth_bp, url_prefix="/auth")
    app.register_blueprint(posts_bp, url_prefix="/posts")
    app.register_blueprint(comments_bp, url_prefix="/comments")

    with app.app_context():
        db.create_all()

    @app.route("/")
    def home():
        return {"message": "Welcome to the Blog API! Use /auth, /posts, or /comments endpoints."}

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
