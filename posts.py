from flask import Blueprint, request, jsonify
from models import db, Post, User
from schemas import PostSchema
from flask_jwt_extended import jwt_required, get_jwt_identity
from marshmallow import ValidationError

posts_bp = Blueprint("posts", __name__)
post_schema = PostSchema()
posts_schema = PostSchema(many=True)


# -------------------------
# Create a new post
# -------------------------
@posts_bp.route("/", methods=["POST"])
@jwt_required()
def create_post():
    json_data = request.get_json()
    if not json_data:
        return jsonify({"message": "No input data provided"}), 400

    try:
        data = post_schema.load(json_data)
    except ValidationError as err:
        return jsonify(err.messages), 422

    current_user_id = get_jwt_identity()

    post = Post(
        title=data["title"],
        content=data["content"],
        author_id=int(current_user_id)
    )

    db.session.add(post)
    db.session.commit()

    return post_schema.dump(post), 201


# -------------------------
# Get all posts
# -------------------------
@posts_bp.route("/", methods=["GET"])
def get_posts():
    posts = Post.query.all()
    return posts_schema.dump(posts), 200


# -------------------------
# Get a single post
# -------------------------
@posts_bp.route("/<int:id>", methods=["GET"])
def get_post(id):
    post = Post.query.get_or_404(id)
    return post_schema.dump(post), 200


# -------------------------
# Update a post
# -------------------------
@posts_bp.route("/<int:id>", methods=["PUT"])
@jwt_required()
def update_post(id):
    post = Post.query.get_or_404(id)
    current_user_id = get_jwt_identity()

    if post.author_id != int(current_user_id):
        return jsonify({"message": "Not authorized to edit this post"}), 403

    json_data = request.get_json()
    if not json_data:
        return jsonify({"message": "No input data provided"}), 400

    try:
        data = post_schema.load(json_data, partial=True)
    except ValidationError as err:
        return jsonify(err.messages), 422

    if "title" in data:
        post.title = data["title"]
    if "content" in data:
        post.content = data["content"]

    db.session.commit()
    return post_schema.dump(post), 200


# -------------------------
# Delete a post
# -------------------------
@posts_bp.route("/<int:id>", methods=["DELETE"])
@jwt_required()
def delete_post(id):
    post = Post.query.get_or_404(id)
    current_user_id = get_jwt_identity()

    if post.author_id != int(current_user_id):
        return jsonify({"message": "Not authorized to delete this post"}), 403

    db.session.delete(post)
    db.session.commit()
    return jsonify({"message": "Post deleted"}), 200
