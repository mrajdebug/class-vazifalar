import os
os.system ("cls")

class Market:
    def __init__(self, xaridor_ismi, savat):
        self.ism = xaridor_ismi
        self.savat = savat
        
    def mahsulot_qoshish(self, nomi: str, narx: int):
        if nomi.title() in self.savat:
            print("Bu mahsulot savatda bor")
        else:
            self.savat[nomi] = narx

    def mahsulot_ayirish(self, nomi: str):
        nomi = nomi.title()


        if nomi in self.savat:
            self.savat.pop(nomi)
            print("Mahsulot savatdan o`chirildi")
        else:
            print("Bunday mahsulot topilmadi")
    def buyurtma_qilish(self):
        umumiy_narx = 0

        for nomi, narx in self.savat.items():
            umumiy_narx += narx    

        print(f"Umumiy summa: {umumiy_narx}")    


savat = {
    "Sut": 20000,
    "Non": 10000,
    "Tuxum": 40000,
    "Sariyog": 25000
}

s1 = Market("Men", savat)
s1.mahsulot_qoshish(input("Qaysi mahsulot qo`shmoqchisiz >>> "), int(input("Narxini kiriting >>> ")))
s1.mahsulot_ayirish(input("Qaysi mahsulotni ayirmoqchisiz >>> "), )
s1.buyurtma_qilish()
