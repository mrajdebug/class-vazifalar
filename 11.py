import os
os.system ("cls")

class Order:
    def __init__(self, t, s, n):
        self.taom = str(t)
        self.soni = int(s)
        self.narx = int(n)

    def summa(self):
        suma = self.soni * self.narx
        return suma

s1 = Order(input("Taom >>> "), int(input("Taom soni >>> ")), int(input("Taom narxi >>> ")))
print("Umumiy summa:", s1.summa())
