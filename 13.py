import os
os.system ("cls")

class Car:
    def __init__(self, n, k):
        self.number = str(n)
        self.kirish = int(k)
        self.chiqish = None

    def exit(self, e):
        self.chiqish = int(e)
    def get_park_time(self):
        return self.chiqish - self.kirish

class Parking:
    def __init__(self, p):
        self.price = int(p)
        self.cars = []
        self.income = 0

    def enter_car(self, r):
        self.cars.append(r)
        print(f"Mashina kirdi: {r.number}")

    def exit_car(self, car_number, chiqish_payt):
        for mashina in self.cars:
            if mashina.number == car_number:
                mashina.exit(chiqish_payt)

            vaqt = mashina.get_park_time
            tolov = vaqt * self.price

            self.income += tolov
            self.cars.remove(mashina)

            print(f" Mashina chiqdi: {car_number}")
            print(f" Turgan vaqt: {vaqt} soat")
            print(f" To'lov: {tolov} so'm")

    def get_income(self):
        return self.income
    

parkovka = Parking(5000)

c1 = Car("01A123AA", 10)  
c2 = Car("10B777BB", 12) 

parkovka.enter_car(c1)
parkovka.enter_car(c2)

print("-" * 30)


parkovka.exit_car("01A123AA", 13)

print("-" * 30)
print(f"Umumiy daromad: {parkovka.get_income()} so'm")
        