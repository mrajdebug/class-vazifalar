import os
os.system ("cls")

class Product:
    def __init__(self, n, c, m):
        self.nom = str(n)
        self.narx = float(c)
        self.miqdor = int(m)

    def chegirma(self, foiz):
        self.narx = self.narx * (1 - foiz / 100)
        print(f"{self.nom} uchun {foiz}% chegirma qilindi!")
        print(f"Yangi narx: {self.narx} so'm")

s1 = Product(input("Ism >>> "), int(input("Narx >>> ")), int(input("Miqdor >>> ")))
s1.chegirma(int(input("Foiz >>> ")))