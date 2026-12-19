from kps import KPS
from tekoaly_parannettu import TekoalyParannettu


class KPSParempiTekoaly(KPS):
    def __init__(self):
        super().__init__()
        self._tekoaly = TekoalyParannettu(10)

    def _anna_tokan_siirto(self):
        siirto = self._tekoaly.anna_siirto()
        print(f"Tietokone valitsi: {siirto}")
        return siirto

    def _pelaajan_jalkeen(self, ekan_siirto):
        self._tekoaly.aseta_siirto(ekan_siirto)
