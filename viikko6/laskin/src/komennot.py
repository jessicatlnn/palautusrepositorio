class Komento:
    def __init__(self, sovelluslogiikka):
        self._sovelluslogiikka = sovelluslogiikka
        self._edellinen_arvo = None

    def kumoa(self):
        if self._edellinen_arvo is not None:
            self._sovelluslogiikka.kumoa(self._edellinen_arvo)


class Summa(Komento):
    def __init__(self, sovelluslogiikka, lue_syote):
        super().__init__(sovelluslogiikka)
        self._lue_syote = lue_syote

    def suorita(self):
        self._edellinen_arvo = self._sovelluslogiikka.arvo()
        try:
            operandi = int(self._lue_syote())
        except ValueError:
            operandi = 0
        self._sovelluslogiikka.plus(operandi)


class Erotus(Komento):
    def __init__(self, sovelluslogiikka, lue_syote):
        super().__init__(sovelluslogiikka)
        self._lue_syote = lue_syote

    def suorita(self):
        self._edellinen_arvo = self._sovelluslogiikka.arvo()
        try:
            operandi = int(self._lue_syote())
        except ValueError:
            operandi = 0
        self._sovelluslogiikka.miinus(operandi)


class Nollaus(Komento):
    def suorita(self):
        self._edellinen_arvo = self._sovelluslogiikka.arvo()
        self._sovelluslogiikka.nollaa()


class Kumoa:
    def __init__(self, hae_viimeisin_komento):
        self._hae_viimeisin_komento = hae_viimeisin_komento

    def suorita(self):
        komento = self._hae_viimeisin_komento()
        if komento is not None:
            komento.kumoa()