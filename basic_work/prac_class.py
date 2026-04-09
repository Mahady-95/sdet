"""🔹 2. OOP (Very Important for SDET)
Concept:
Class
Object
Encapsulation"""
class User:
    def __init__(self, username, password):
        self.username = username
        self.password = password
    def login(self):
        print(f"{self.username} logged in")

user1 = User("test_user1","1234")
user1.login()