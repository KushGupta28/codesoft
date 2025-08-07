import random

class Password:
    def __init__(self):
        self.password_list = ["A","B","C","D","E","F","G","H","I","J","K","L","M","N","O","P","Q","R","S","T","U","V","W","X","Y","Z","a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z","0","1","2","3","4","5","6","7","8","9","@","!","#","%","^","&","*","-","+","`"]

    def generate_password(self):
        length = int(input("Enter the password length: "))
        password = ""
        for i in range(length):
            new_chat = random.choice(self.password_list)
            password += new_chat
        print(f"Password : {password}")

password = Password()

while True:
    password.generate_password()