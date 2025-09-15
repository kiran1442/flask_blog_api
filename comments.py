from flask import Blueprint, request, jsonify
from models import db, Comment, Post
from schemas import CommentSchema
from flask_jwt_extended import jwt_required, get_jwt_identity
from marshmallow import ValidationError

comments_bp = Blueprint("comments", __name__)
comment_schema = CommentSchema()
comments_schema = CommentSchema(many=True)


# -------------------------
# Create a comment
# -------------------------
@comments_bp.route("/", methods=["POST"])
@jwt_required()
def create_comment():
    json_data = request.get_json()
    if not json_data:
        return jsonify({"message": "No input data provided"}), 400

    try:
        data = comment_schema.load(json_data)
    except ValidationError as err:
        return jsonify(err.messages), 422

    current_user_id = get_jwt_identity()
    post = Post.query.get(data["post_id"])
    if not post:
        return jsonify({"message": "Post not found"}), 404

    comment = Comment(
        content=data["content"],
        post_id=data["post_id"],
        author_id=int(current_user_id)
    )

    db.session.add(comment)
    db.session.commit()

    return comment_schema.dump(comment), 201


# -------------------------
# Get all comments for a post
# -------------------------
@comments_bp.route("/", methods=["GET"])
def get_comments():
    post_id = request.args.get("post_id")
    if not post_id:
        return jsonify({"message": "post_id query parameter required"}), 400

    comments = Comment.query.filter_by(post_id=post_id).all()
    return comments_schema.dump(comments), 200


# -------------------------
# Get a single comment
# -------------------------
@comments_bp.route("/<int:id>", methods=["GET"])
def get_comment(id):
    comment = Comment.query.get_or_404(id)
    return comment_schema.dump(comment), 200


# -------------------------
# Update a comment
# -------------------------
@comments_bp.route("/<int:id>", methods=["PUT"])
@jwt_required()
def update_comment(id):
    comment = Comment.query.get_or_404(id)
    current_user_id = get_jwt_identity()

    if comment.author_id != int(current_user_id):
        return jsonify({"message": "Not authorized to edit this comment"}), 403

    json_data = request.get_json()
    if not json_data:
        return jsonify({"message": "No input data provided"}), 400

    try:
        data = comment_schema.load(json_data, partial=True)
    except ValidationError as err:
        return jsonify(err.messages), 422

    if "content" in data:
        comment.content = data["content"]

    db.session.commit()
    return comment_schema.dump(comment), 200


# -------------------------
# Delete a comment
# -------------------------
@comments_bp.route("/<int:id>", methods=["DELETE"])
@jwt_required()
def delete_comment(id):
    comment = Comment.query.get_or_404(id)
    current_user_id = get_jwt_identity()

    if comment.author_id != int(current_user_id):
        return jsonify({"message": "Not authorized to delete this comment"}), 403

    db.session.delete(comment)
    db.session.commit()
    return jsonify({"message": "Comment deleted"}), 200
