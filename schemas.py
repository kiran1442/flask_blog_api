from marshmallow_sqlalchemy import SQLAlchemyAutoSchema
from models import User, Post, Comment
from marshmallow import Schema, fields, validate

# Output schema (used when dumping user data)
class UserSchema(Schema):
    id = fields.Int(dump_only=True)
    username = fields.Str(required=True, validate=validate.Length(min=3, max=80))
    email = fields.Email(required=True)

# Input schema for registration (includes password)
class UserRegisterSchema(UserSchema):
    password = fields.Str(
        required=True, load_only=True, validate=validate.Length(min=6)
    )


class PostSchema(SQLAlchemyAutoSchema):
    class Meta:
        model = Post
        include_fk = True
        load_instance = False


class CommentSchema(SQLAlchemyAutoSchema):
    class Meta:
        model = Comment
        include_fk = True
        load_instance = False
