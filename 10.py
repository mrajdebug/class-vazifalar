import os
os.system ("cls")

class Weather:
    def __init__(self, t, s, n):
        self.temp = float(t)
        self.shamol = float(s)
        self.namlik = int(n)

    def describe(self):
        print(f"{self.temp}, {self.shamol}, {self.namlik}")

s1 = Weather(float(input("Temp >>> ")), float(input("Shamol >>> ")), int(input("Namlik >>> ")))
s1.describe()