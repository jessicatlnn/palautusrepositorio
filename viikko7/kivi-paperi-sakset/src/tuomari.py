
# Luokka pitää kirjaa ensimmäisen ja toisen pelaajan pisteistä sekä tasapelien määrästä.
class Tuomari:
    VOITTORAJA = 3
    VOITTOJOHTO = 2

    def __init__(self):
        self.ekan_pisteet = 0
        self.tokan_pisteet = 0
        self.tasapelit = 0
        self._ekan_voittojono = 0
        self._tokan_voittojono = 0

    def kirjaa_siirto(self, ekan_siirto, tokan_siirto):
        if self._tasapeli(ekan_siirto, tokan_siirto):
            self.tasapelit = self.tasapelit + 1
            self._ekan_voittojono = 0
            self._tokan_voittojono = 0
        elif self._eka_voittaa(ekan_siirto, tokan_siirto):
            self.ekan_pisteet = self.ekan_pisteet + 1
            self._ekan_voittojono = self._ekan_voittojono + 1
            self._tokan_voittojono = 0
        else:
            self.tokan_pisteet = self.tokan_pisteet + 1
            self._tokan_voittojono = self._tokan_voittojono + 1
            self._ekan_voittojono = 0

    def __str__(self):
        return f"Pelitilanne: {self.ekan_pisteet} - {self.tokan_pisteet}\nTasapelit: {self.tasapelit}"

    def voittaja(self):
        if self.ekan_pisteet >= self.VOITTORAJA and self._ekan_voittojono >= self.VOITTOJOHTO:
            return "eka"
        if self.tokan_pisteet >= self.VOITTORAJA and self._tokan_voittojono >= self.VOITTOJOHTO:
            return "toka"
        return None

    def onko_peli_paattynyt(self):
        return self.voittaja() is not None

    # sisäinen metodi, jolla tarkastetaan tuliko tasapeli
    def _tasapeli(self, eka, toka):
        if eka == toka:
            return True

        return False

    # sisäinen metodi joka tarkastaa voittaako eka pelaaja tokan
    def _eka_voittaa(self, eka, toka):
        if eka == "k" and toka == "s":
            return True
        elif eka == "s" and toka == "p":
            return True
        elif eka == "p" and toka == "k":
            return True

        return False
