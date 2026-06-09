import os
os.system ("cls")

class Car:
    def __init__(self, m, y, s):
        self.model = str(m)
        self.yil = int(y)
        self.yolovchilar_soni = int(s)
    def yolovchi_qoshish(self, n):        
        self.yolovchilar_soni += n
        print("Qo`shildi")
        print(self.yolovchilar_soni)
    def yolovchi_tushirish(self, n):
        if n <= self.yolovchilar_soni:
            self.yolovchilar_soni -= n
            print("Tushurildi")
            print(self.yolovchilar_soni)
        else:
            print("Hatolik yuz berdi")


s1 = Car(input("Model >>> "), input("Yil >>> "), input("Yo`lovchilar soni >>> "))
savol1 = input("Yo`lovchi qo`shamizmi? (ha/yo'q)? >>> ").lower()
if savol1 == "ha":
    qoshish_odam = int(input("Necha kishi qo'shmoqchisiz? >>> "))
    s1.yolovchi_qoshish(qoshish_odam)

savol2 = input("\nYo`lovchini tushuramizmi? (ha/yo'q) >>> ").lower()
if savol2 == "ha":
    kam_odam = int(input("Necha kishi tushmoqchi? >>> "))
    s1.yolovchi_tushirish(kam_odam)