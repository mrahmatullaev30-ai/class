import os
os.system('cls')
#3
class Avtomobil:
    def __init__(self, model, yil, tezlik):
        self.model = model
        self.yil = yil
        self.tezlik = tezlik

    def tezlashtir(self):
        self.tezlik += 10
    def sekinlashtir(self):
        if self.tezlik > 10:
            self.tezlik -= 10
        else:
            self.tezlik = 0
    def info(self):
        print(f"Model {self.model}, Yil {self.yil}, Tezlik {self.tezlik}")

avto = Avtomobil("Cobalt", 2022)

avto.tezlashtir()
avto.tezlashtir()
avto.tezlashtir()

avto.sekinlashtir()

avto.info()