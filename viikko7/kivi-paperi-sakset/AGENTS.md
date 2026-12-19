# Kivi-paperi-sakset

## Projektin rakenne

- Tämä on pieni Python-peliohjelma. Lähtökohta on `src/index.py`.
- Lähdekooditiedostot ovat `src/`-hakemistossa.
- Koodissa käytetään paikallisia moduuli-importteja, esimerkiksi `from kps import KPS`.
- `src/kps.py` sisältää yhteisen pelisilmukan ja tuomarin käyttämisen.
- Kaksinpelin ja tekoälypelien luokat perivät `KPS`-luokan ja toteuttavat siirron tuottavan `_anna_tokan_siirto`-metodin.
- Muistavaa tekoälyä päivitetään `_pelaajan_jalkeen`-metodissa.

## Komennot

Kyseessä on uv-projekti. Aja konsoliversio projektin juuresta:

```sh
uv run python src/index.py
```

Aja web-käyttöliittymä projektin juuresta:

```sh
uv run python src/app.py
```

Web-sovellus käyttää kehityspalvelinta osoitteessa `http://127.0.0.1:8000`. Älä vaihda sitä Macissa porttiin 5000. Aseta tuotantoavaimet kuten `FLASK_SECRET_KEY` ympäristömuuttujana, älä kovakoodaa niitä.

Tarkista Python-tiedostojen syntaksi:

```sh
uv run python -m compileall -q src
```

Aja Robot Framework -HTTP-testit web-palvelimen ollessa käynnissä portissa 8000:

```sh
uv run robot --outputdir results tests
```

Testitiedostot ovat `tests/`-hakemistossa. Ne käyttävät Flask-reittejä `GET /`, `POST /mode`, `POST /play` ja `POST /reset`; muutokset eivät vaadi selainkirjastoa tai Node.js:ää.

Projektin `.python-version` on 3.14.

## Muokkausohjeet

- Hyödynnä olemassa olevia luokkia ja metodeja mahdollisimman paljon.
- Älä toteuta pelilogiikkaa uudelleen; säilytä yhteinen silmukka `KPS`-luokassa ja pisteiden laskenta `Tuomari`-luokassa.
- Säilytä pelin siirrot `k`, `p` ja `s`.
- Älä kopioi pelisilmukan rakennetta eri peliluokkiin.
- Pidä muutokset pieninä ja sijoita siirtostrategiat olemassa oleviin tekoälyluokkiin.
- Käytä uv:tä riippuvuuksien ja ajonhallinnan yhteydessä; älä lisää ylimääräistä ympäristöhallintaa.
- Jos lisätään verkkopalvelin tai muu sovellus, joka kuuntelee porttia, älä käytä Macissa porttia 5000. Valitse erillinen vapaa portti ja tee se konfiguroitavaksi.
- Käytä tiedostoissa olemassa olevaa yksinkertaista Python-tyyliä; älä lisää projektin tähän rakenteeseen kuulumattomia riippuvuuksia.
