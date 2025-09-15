# Flask Blog API

A RESTful Blog Application API built with Flask, SQLAlchemy, Marshmallow, and JWT Authentication.
This API allows users to register, login, create blog posts, comment on posts, and perform full CRUD operations securely.

---

## Features

- User registration & login with JWT authentication

- CRUD operations for blog posts

- CRUD operations for comments

- SQLite database (easily swappable to PostgreSQL/MySQL)

- Input validation with Marshmallow

- Error handling with clear messages

---

## Authentication

This project uses JWT (JSON Web Token) for authentication.

---

## API Endpoints

🔹 Auth

- POST /auth/register → Register a new user

- POST /auth/login → Login and get JWT token

🔹 Posts

- POST /posts → Create a post (auth required)

- GET /posts → Get all posts

- GET /posts/<id> → Get a single post

- PUT /posts/<id> → Update a post (auth required, only author)

- DELETE /posts/<id> → Delete a post (auth required, only author)

🔹 Comments

- POST /comments → Create a comment (auth required)

- GET /comments?post_id=<id> → Get all comments for a post

- GET /comments/<id> → Get a single comment

- PUT /comments/<id> → Update a comment (auth required, only author)

- DELETE /comments/<id> → Delete a comment (auth required, only author)

---
