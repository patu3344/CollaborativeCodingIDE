class AuthService:
    def __init__(self):
        print("Authentication Service Started")

    def login(self, username, password):
        if username == "admin" and password == "1234":
            return True
        return False

    def register(self, username, password):
        print(f"User '{username}' registered successfully.")