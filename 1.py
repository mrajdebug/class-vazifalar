import os
os.system ("cls")

class Student:
    def __init__(self, i, f, y, b):
        self.ism = i
        self.familiya = f
        self.yonalish = y
        self.bosqich = b
    def info(self):
        print(f"{self.ism} {self.familiya} {self.yonalish} {self.bosqich}")
    def check_exam(self, n):
        if n > 70:
            self.bosqich += 1
        else:
            print("Yiqldiz")

    

s1 = Student("Abdullo", "Jalilov", "IT", 1)
s1.info()
s1.check_exam(int(input("Ball >>> ")))
s1.info()
