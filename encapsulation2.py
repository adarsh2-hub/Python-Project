class User:
    def __init__(self,username,password):
        self.username=username
        self.__password=password
    def get_username(self):
        return self.username
    def check_password(self,password):
        return password==self.__password
user=User("Kannadiga","@gouda")
print(user.get_username())
print(user.check_password("wrong_pass"))
print(user.check_password("@gouda"))