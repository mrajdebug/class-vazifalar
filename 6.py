import os
os.system ("cls")

class Student:
    def __init__(self, i, k, b):
        self.ism = str(i)
        self.kurs = int(k)
        self.ball = int(b)

    def ball_qoshish(self, n):
        
        self.ball += n
        print("Ball qo`shildi!!!")
        print(self.ball)
        

s1 = Student(input("Ism >>> "), int(input("Kurs >>> ")), int(input("Ball >>> ")))
savol1 = input("Ball qo`shamizmi? (ha/yo`q)")
if savol1 == "ha":
    qoshish_ball = int(input("Nechi ball qo'shmoqchisiz? >>> "))
    s1.ball_qoshish(qoshish_ball)
else:
    print("Foydalanganingiz uchun rahmet")
