class User:
    def __init__(self,username):
        self.username=username
    def login(self):
        print(f"{self.username} logged in")
class Admin(User):
    def delete_user(self,user):
        print(f"Admin {self.username} deleted the {user}")
admin=Admin("Karnataka_Admin")
admin.login()
admin.delete_user("user_02")