class car:
    def __init__(self, znacka: str, rok: int, model: str, barva: str, typ_prevodovky: str, cena: float):
        self.znacka = znacka
        self.rok = rok
        self.model = model
        self.barva = barva
        self.typ_prevodvky = typ_prevodovky
        self.cena = cena
    def Vypis(self):
        return f"Název auta : {self.znacka}, Rok výroby: {self.rok}"

audi = car("Audi", 1999, "A4", "stříbrná", "manuál", 45000)
skoda = car("Skoda", 2014, "Superb", "bílá", "manuál", 310000)

print(audi.cena)
print(skoda.model)
print(audi.Vypis())
