from flask import Blueprint, request, jsonify
from models import db, User
from schemas import UserSchema, UserRegisterSchema
from flask_jwt_extended import create_access_token, create_refresh_token
from marshmallow import ValidationError

auth_bp = Blueprint("auth", __name__)
user_schema = UserSchema()
user_register_schema = UserRegisterSchema()

# --- Register ---
@auth_bp.route("/register", methods=["POST"])
def register():
    json_data = request.get_json()
    if not json_data:
        return jsonify({"message": "No input data provided"}), 400
    try:
        data = user_register_schema.load(json_data)  # validate with password
    except ValidationError as err:
        return jsonify(err.messages), 422

    if User.query.filter_by(username=data["username"]).first():
        return jsonify({"message": "Username already exists"}), 400
    if User.query.filter_by(email=data["email"]).first():
        return jsonify({"message": "Email already exists"}), 400

    user = User(username=data["username"], email=data["email"])
    user.set_password(data["password"])
    db.session.add(user)
    db.session.commit()

    return user_schema.dump(user), 201  # no password in response

# --- Login ---
@auth_bp.route("/login", methods=["POST"])
def login():
    json_data = request.get_json()
    if not json_data:
        return jsonify({"message": "No input data provided"}), 400

    username = json_data.get("username")
    password = json_data.get("password")
    if not username or not password:
        return jsonify({"message": "Username and password required"}), 400

    user = User.query.filter_by(username=username).first()
    if not user or not user.check_password(password):
        return jsonify({"message": "Invalid credentials"}), 401

    # Create tokens
    access_token = create_access_token(identity=str(user.id))
    refresh_token = create_refresh_token(identity=str(user.id))

    return jsonify({
        "access_token": access_token,
        "refresh_token": refresh_token,
        "user": user_schema.dump(user)   # return safe user info
    }), 200
