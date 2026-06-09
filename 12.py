import os
os.system ("cls")

class Taxi:
    def __init__(self, m, n):
        self.masofa = float(m)
        self.narx = int(n)

    def hisobla(self):
        javob = self.masofa * self.narx

        return javob
    
s1 = Taxi(float(input('Masofa >>> ')), int(input("Narx >>>> ")))
print("Javob", s1.hisobla())