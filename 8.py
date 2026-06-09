import os
os.system ("cls")

class Contact:
    def __init__(self, n, p):
        self.name = n
        self.phone = p

    def show(self):
        print(f"{self.name}: {self.phone}")

s1 = Contact(input("Ism >>> "), input("Telefon raqam >>> "))
s1.show()