import os
os.system('cls')
#2
class Kitob:
    def __init__(self, nomi, muallif, sahifa_soni):
        self.nomi = nomi
        self.muallif = muallif
        self.sahifa_soni = sahifa_soni

    def qisqacha(self):
        return f"Kitob nomi {self.nomi}, Muallif {self.muallif}, Sahifa_soni {self.sahifa_soni}"
    def katta_kitob(self):
        return self.sahifa_soni > 300
    
kitob1 = Kitob("Alkimyogar", "Paulo Coelho", 208)

print(kitob1.qisqacha())
print(kitob1.katta_kitob())