import bcrypt
from database import Database

class AuthService:
    def __init__(self):
        self.db = Database()

    def register(self, username, password):
        password_hash = bcrypt.hashpw(
            password.encode(),
            bcrypt.gensalt()
        )
        self.db.add_user(username, password_hash)

    def login(self, username, password):
        user = self.db.get_user(username)
        if user is None:
            return None

        stored_hash = user[2]
        if bcrypt.checkpw(password.encode(), stored_hash):
            return user  # نرجّعو user كامل
        return None
    