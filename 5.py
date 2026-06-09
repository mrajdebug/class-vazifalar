import os
os.system ("cls")

class Book:
    def __init__(self, n, m, s):
        self.nom = str(n)
        self.muallif = str(m)
        self.sahifa = int(s)

    def info(self):
        print(f"{self.nom}, {self.muallif}, {self.sahifa}")

s1 = Book(input("Kitobning nomi >>> "), input("Kitobning mualiffi >>> "), int(input("Nechta betligi >>> ")))
s1.info()