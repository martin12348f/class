class car:

    def __init__(self, znacka, rok, model, barva, typ_prevodovky, cena: float):
        self.znacka = znacka
        self.rok = rok
        self.model = model
        self.barva = barva
        self.typ_prevodvky = typ_prevodovky
        self.cena = cena

    audi = car("Audi")
    skoda = car("Skoda")

    print(audi.znacka)
    print(skoda.zacka)