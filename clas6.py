import os
os.system('cls')
#6
class Python:
    def __init__(self, nomi, davomiylik):
        self.nomi = nomi
        self.davomiylik = davomiylik
        self.talabalar = []
    def talaba_qoshish(self, ism):
        self.talabalar.append(ism)
        print(f"Ism {ism} Kursga qoshildi")
    def talabalar_soni(self):
        return len(self.talabalar)
Python_Kurs = Python("Python Dasturlash", "3 oy")

Python_Kurs.talaba_qoshish("Ali")
Python_Kurs.talaba_qoshish("Vali")
Python_Kurs.talaba_qoshish("Bilol")

print("Talabalar soni", Python_Kurs.talabalar_soni())