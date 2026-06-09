import os
os.system ("cls")

class Card:
    def __init__(self, e, b):
        self.egasi = str(e)
        self.balans = int(b)

    def pul_yuklash(self, n):
        self.balans += n
        print("Qo`shildi!")
        print(f"Yangi balans: {self.balans}")

    def pul_yechish(self, n):
        if n <= self.balans:
            self.balans -= n
            print("Yechildi!")
            print(f"Yangi balans: {self.balans}")
        else:
            print("Balansda pul yetarli emas")


s1 = Card(input("Nomingizni kiriting >>> "), int(input("Balans >>> ")))


print("\n1 - pul yuklash")
print("\n2 - pul yechish")
tanlov = int(input("Qaysi tanlovni amalga oshirmoqchisiz? "))
if tanlov == 1:
    savol1 = int(input("Qancha pul kiritmoqchisiz >>> "))
    s1.pul_yuklash(savol1)
if tanlov == 2:
    savol2 = int(input("Qancha pul yechmoqchisiz >>> "))
    s1.pul_yechish(savol2)
else:
    print("Noto'g'ri buyruq kiritildi!")


