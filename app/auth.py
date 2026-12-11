class UserSession:
    def __init__(self) -> None:
        self.users = {
            "akniyaz": "pass1234",
            "admin": "admin2026"
        }
        self.current_user = None

    def register(self, username: str, password: str) -> bool:
        if not username or len(password) < 4:
            raise ValueError("Логин бос болмауы және құпиясөз кемінде 4 таңба болуы тиіс")
        if username in self.users:
            return False
        self.users[username] = password
        return True

    def login(self, username: str, password: str) -> bool:
        if self.users.get(username) == password:
            self.current_user = username
            return True
        return False