class Kitob:
    def __init__(self, nomi, muallif):
        self.nomi = nomi
        self.muallif = muallif

    def __str__(self):
        return f"Kitob: {self.nomi}, Muallif: {self.muallif}"

#7
class Kutubxona:
    def __init__(self):
        self.kitoblar = []

    def kitob_qoshish(self, kitob):
        self.kitoblar.append(kitob)

    def qidirish(self, nom):
        for kitob in self.kitoblar:
            if kitob.nomi.lower() == nom.lower():
                return kitob
        return None

kitob1 = Kitob("O'tkan kunlar", "Abdulla Qodiriy")
kitob2 = Kitob("Mehrobdan chayon", "Abdulla Qodiriy")
kitob3 = Kitob("Alkimyogar", "Paulo Coelho")

kutubxona = Kutubxona()
kutubxona.kitob_qoshish(kitob1)
kutubxona.kitob_qoshish(kitob2)
kutubxona.kitob_qoshish(kitob3)

natija = kutubxona.qidirish("Alkimyogar")

if natija:
    print(natija)
else:
    print("Kitob topilmadi")