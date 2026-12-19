from tuomari import Tuomari


class KPS:
    def __init__(self):
        self._tuomari = Tuomari()

    def pelaa(self):
        while True:
            ekan_siirto = input("Ensimmäisen pelaajan siirto: ")
            tokan_siirto = self._anna_tokan_siirto()

            if not self._onko_ok_siirto(ekan_siirto) or not self._onko_ok_siirto(tokan_siirto):
                break

            self._tuomari.kirjaa_siirto(ekan_siirto, tokan_siirto)
            print(self._tuomari)
            self._pelaajan_jalkeen(ekan_siirto)

        print("Kiitos!")
        print(self._tuomari)

    def _anna_tokan_siirto(self):
        raise NotImplementedError

    def _pelaajan_jalkeen(self, ekan_siirto):
        pass

    def _onko_ok_siirto(self, siirto):
        return siirto in ("k", "p", "s")
