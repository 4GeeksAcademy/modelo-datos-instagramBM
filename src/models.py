from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import String, Boolean, ForeignKey, Enum
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import List
import enum

db = SQLAlchemy()


class User(db.Model):
    __tablename__ = "user"
    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(
        String(120), unique=True, nullable=False)
    password: Mapped[str] = mapped_column(nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean(), nullable=False)
    first_name: Mapped[str] = mapped_column(nullable=True)
    last_name: Mapped[str] = mapped_column(nullable=True)
    followers: Mapped[List["Follower"]] = relationship(back_populates="author")
    comments: Mapped[List["Comment"]] = relationship(back_populates="author")
    posts: Mapped[List["Post"]] = relationship(back_populates="author")


def serialize(self):
    return {
        "id": self.id,
        "email": self.email,
        "active": self.is_active,
        "first_name": self.first_name,
        "last_name": self.last_name,
        "followers": self.followers,
        "comments": self.comments,
        "posts": self.posts,
        # do not serialize the password, its a security breach
    }


class Follower(db.Model):
    __tablename__ = "follower"
    id: Mapped[int] = mapped_column(primary_key=True)
    user_from_id: Mapped[int] = mapped_column(nullable=False)
    user_to_id: Mapped[int] = mapped_column(ForeignKey("user.id"))
    author: Mapped["User"] = relationship(back_populates="followers")


def serialize(self):
    return {
        "id": self.id,
        "user_from": self.user_from_id,
        "user_to": self.user_to_id,
        "author": self.author,
        # do not serialize the password, its a security breach
    }


class Comment(db.Model):
    __tablename__ = "comment"
    id: Mapped[int] = mapped_column(primary_key=True)
    comment_text: Mapped[str] = mapped_column(String(300), nullable=False)
    author_id: Mapped[int] = relationship(back_populates="Commentes")
    post_id: Mapped[int] = mapped_column(ForeignKey("post.id"))
    post: Mapped["Comment"] = relationship(back_populates="comment")


def serialize(self):
    return {
        "id": self.id,
        "comment_text": self.comment_text,
        "author": self.author_id,
        "post_id": self.post_id,
        "post_2": self.post,
        # do not serialize the password, its a security breach
    }


class Post(db.Model):
    __tablename__ = "post"
    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("user.id"))
    author: Mapped["User"] = relationship(back_populates="posts")
    media: Mapped["Media"] = relationship(back_populates="post")
    comment: Mapped["Comment"] = relationship(back_populates="post")


def serialize(self):
    return {
        "id": self.id,
        "user_id": self.user_id,
        "author": self.author,
        "media": self.media,
        "comment": self.comment,
    }


class MediaType(enum.Enum):
    IMAGE = "image",
    VIDEO = "video"


class Media(db.Model):
    __tablename__ = "media"

    id: Mapped[int] = mapped_column(primary_key=True)
    type: Mapped[MediaType] = mapped_column(Enum(MediaType), nullable=False)
    url: Mapped[str] = mapped_column(String(250), nullable=False)
    post_id: Mapped[int] = mapped_column(ForeignKey("post.id"))
    post: Mapped["Post"] = relationship(back_populates="media")


def serialize(self):
    return {
        "id": self.id,
        "type": self.type,
        "url": self.url,
        "post_id": self.post_id,
        "post": self.post,
    }
