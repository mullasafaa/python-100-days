class User:
    def __init__(self, name, email, role):
        self.name = name
        self.email = email
        self.role = role

    def display_user(self):
        print(f"Name: {self.name}")
        print(f"Email: {self.email}")
        print(f"Role: {self.role}")


user1 = User("Sara", "sara@gmail.com", "Admin")
user2 = User("John", "john@example.com", "Viewer")

user1.display_user()
user2.display_user()