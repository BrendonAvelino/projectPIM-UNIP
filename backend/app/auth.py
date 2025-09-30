from pydantic import BaseModel

class UserPublic(BaseModel):
    username: str

def authenticate_user(username: str, password: str) -> UserPublic:
    if username == "admin" and password == "admin123":
        return UserPublic(username=username)
    return None

def get_current_user():
    # Retorna um usuário padrão para testes
    return UserPublic(username="admin")
