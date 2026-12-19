from tuomari import Tuomari


class KPS:
    def __init__(self):
        self._tuomari = Tuomari()

    @property
    def tuomari(self):
        return self._tuomari

    def pelaa(self):
        while not self._tuomari.onko_peli_paattynyt():
            ekan_siirto = input("Ensimmäisen pelaajan siirto: ")
            tokan_siirto = self._anna_tokan_siirto()

            if not self.pelaa_kierros(ekan_siirto, tokan_siirto):
                break

            print(self._tuomari)

        print("Kiitos!")
        print(self._tuomari)

    def pelaa_kierros(self, ekan_siirto, tokan_siirto=None):
        if self._tuomari.onko_peli_paattynyt():
            return None

        if tokan_siirto is None:
            tokan_siirto = self._anna_tokan_siirto()

        if not self._onko_ok_siirto(ekan_siirto) or not self._onko_ok_siirto(tokan_siirto):
            return None

        self._tuomari.kirjaa_siirto(ekan_siirto, tokan_siirto)
        self._pelaajan_jalkeen(ekan_siirto)
        return tokan_siirto

    def _anna_tokan_siirto(self):
        raise NotImplementedError

    def _pelaajan_jalkeen(self, ekan_siirto):
        pass

    def _onko_ok_siirto(self, siirto):
        return siirto in ("k", "p", "s")
