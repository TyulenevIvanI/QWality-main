from werkzeug.security import generate_password_hash

from app.extensions import db
from app.models import User


class UserRepository:
    @staticmethod
    def get_by_id(user_id: int) -> User | None:
        return User.query.get(user_id)

    @staticmethod
    def get_by_login(login: str) -> User | None:
        return User.query.filter_by(login=login).first()

    @staticmethod
    def get_all_by_client(client_id: int) -> list[User]:
        return User.query.filter_by(client_id=client_id).all()

    @staticmethod
    def create(login: str, hashed_password: str, role: str, client_id: int) -> User:
        user = User(
            login=login,
            hashed_password=hashed_password,
            role=role,
            client_id=client_id
        )
        db.session.add(user)
        db.session.commit()
        return user

    @staticmethod
    def update_login(user_id: int, login: str) -> User:
        user = UserRepository.get_by_id(user_id)
        if not user:
            raise ValueError("User not found")

        user.login = login
        db.session.commit()
        return user

    @staticmethod
    def update(user_id: int, **kwargs) -> User:
        user = UserRepository.get_by_id(user_id)
        if not user:
            raise ValueError("User not found")

        allowed_fields = {"login", "hashed_password", "role", "client_id", "color_theme", "font_size"}
        for key, value in kwargs.items():
            if key in allowed_fields:
                setattr(user, key, value)
            if key == "password":
                # Да, костыль... Но я так чувствую. Кто вот это увидит и что мне сделает?
                user.hashed_password = generate_password_hash(value)

        db.session.commit()
        return user

    @staticmethod
    def delete(user_id: int):
        user = UserRepository.get_by_id(user_id)
        if user:
            db.session.delete(user)
            db.session.commit()
