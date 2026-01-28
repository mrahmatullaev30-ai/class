import os
os.system('cls')
#4
class Bank_Hisob:
    def __init__(self, ism, balans):
        self.ism = ism
        self.balans = balans
    def deposit(self, summa):
        self.balans += summa
        print(f"Balans {summa}")
    def yechib_ol(self, summa):
        if summa < self.balans:
            self.balans -= summa
            print(f"{summa} som yechildi")
    def hisob(self):
        return self.balans

hisob = Bank_Hisob("Ali")

hisob.deposit(1000)

hisob.yechib_ol(400)

print("Hozirgi balans", hisob.hisob())