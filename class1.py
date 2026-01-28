import os 
os.system('cls')
#1
class Mahsulot:
    def __init__(self, nom, narx, miqdor):
        self.nom = nom
        self.narx = narx
        self.miqdor = miqdor
    
    def sotib_ol(self, miqdor):
        if miqdor <= self.miqdor:
            self.miqdor -= miqdor
            print(f"{miqdor} ta mahsulot sotib olindi")
        else:
            print("Yetarli emas")

    def qolgan_miqdor(self):
        return self.miqdor

olma = Mahsulot("Olma", 5000, 10)

olma.sotib_ol(3)
olma.sotib_ol(4)

print("Qolgan mahsulot soni:", olma.qolgan_miqdor())