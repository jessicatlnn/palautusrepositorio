from kps import KPS


class KPSPelaajaVsPelaaja(KPS):
    def _anna_tokan_siirto(self):
        return input("Toisen pelaajan siirto: ")
