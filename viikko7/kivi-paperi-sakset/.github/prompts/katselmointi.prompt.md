---
description: "Katselmoi koko projektin koodi, testit ja tietoturva"
agent: "agent"
---

# Projektin katselmointi

Tee kattava katselmointi koko projektista. Katselmoinnin kohde ei saa rajoittua git diffiin, viimeisimpiin muutoksiin tai vain muutoksiin yhdestä tiedostosta.

## Työskentelytapa

1. Muodosta tiedostolista kokonaan projektin tiedostorakenteen perusteella, ei `git diff`in, viimeisimpien muutosten tai muistikuvan perusteella.
2. Luettele luettelossa kaikki analysoitavat lähdekoodi-, testi-, template-, frontend-, dokumentaatio- ja konfiguraatiotiedostot. Jätä pois vain generaatti-, riippuvuus-, välimuisti-, raportti- ja `.git`-kansioiden sisältö, ellei tiedosto itse ole katselmoinnin kannalta relevantti.
3. Käy jokainen luettelossa oleva tiedosto läpi kokonaan. Pitkät tiedostot luetaan useissa osissa. Älä oleta lukeneesi tiedosto kokonaan pelkän otsikon, tiedostonimen tai aiemman raportin perusteella.
4. Tee katselmointi itse. Älä käytä aliagenttia, subagenttia tai muita agentteja osakatselmointiin.
5. Älä tee tiedostomuutoksia, kommitteja, asetusten muutoksia tai korjauksia katselmoinnin aikana. Raportoi havainnot ja korjausehdotukset, älä toteuta niitä.
6. Älä tee oletuksia puuttuvista tiedoista. Perustele havainnot suoraan tiedostojen sisällöstä, rivinumeroista ja ajettavissa olevista komentoista.
7. Käy läpi kaikki relevantit näkökulmat ja merkitse jokaiselle näkökulmalle, löysitkö huomautettavaa vai ei.
8. Lopuksi tee kattavuustarkistus: vertaa läpikäytyjä tiedostoja tiedostolistaan ja nimeä mahdollinen analysoimatta jäänyt tiedosto tai selkeä rajoite.

## Katselmoitavat näkökulmat

### 1. Suunnitteluperiaatteet

Käy läpi [OHTU:n osan 4 suunnitteluperiaatteet](https://studies.cs.helsinki.fi/ohtu/osa4/), erityisesti:

- toisteisuus ja kopioitu pelilogiikka
- tarpeettomat riippuvuudet ja vahva kytkentä
- vastaavuudet, rajapinnat ja luokkien vastuut
- olemassa olevan koodin uudelleenkäyttö
- kohtuullinen ja johdonmukainen projektirakenne

### 2. Testit

Arvioi testien kattavuutta ja laatua:

- keskeiset polut, reunaehdot ja virhetilanteet
- pelin lopetuslogiikka, pistelasku ja tasapelit
- validin ja virheellisen käyttäjän syötteen erot
- ovatko testit luotettavia, luettavia ja toistettavia
- testien riippuvuus palvelimen käynnissäolosta tai ulkoisista tiloista
- puuttuuko testejä tai ovatko testit liian kapeita

### 3. Tietoturva

Tarkista erityisesti:

- onko Flask-sovellus käynnistetty `debug=True`-asetuksella
- onko koodissa kovakoodattuja salaisuuksia, avaimia, tokenia tai salasanoja
- validoidaanko käyttäjän syöte palvelinpuolella
- käsitelläänkö JSON- ja lomaketiedot turvallisesti
- onko istuntotiedolle tai keskusmuistille vaarallisia asetuksia
- onko epäluotettavaa syötettä lähetetty suoraan HTML:ään tai muihin tulosteisiin
- onko porttivalinnassa tai verkkoasetuksissa tunnettuja riskejä

### 4. Muut merkittävät löydökset

Tarkista lisäksi jokin muu merkittävä ongelma, esimerkiksi ajettavuus, konfiguraatio, virheenkäsittely, dokumentaatio tai ylläpidettävyyden puutteet.

## Raportin muoto

Kirjoita raportti suomeksi seuraavassa muodossa:

### Katselmoinnin kattavuus

Luettele ensin kaikki tarkastuksen kohteena olleet tiedostot ja erota mahdollinen rajoite. Todista kattavuus raportoimalla tiivis luettelo tästä katselmoinnin ajosta eikä vain viittaus aiempaan raporttiin.


### Suunnitteluperiaatteet

- Jos löytyi huomautettavaa, raportoi jokainen löytö omana listaelementtinään.
- Jos ei löytynyt huomautettavaa, kerro se perusteluineen.
- Jokainen löytö sisältää tiedoston ja rivit sekä konkreettisen korjausehdotuksen.

### Testit

- Käytä samaa havaintojen tai perusteltujen ei-havaintojen muotoa kuin yllä.
- Mainitse erityisesti testien kattavuus ja laatu.

### Tietoturva

- Käytä samaa havaintojen tai perusteltujen ei-havaintojen muotoa kuin yllä.
- Korosta debug-tilaa, salaisuuksia ja käyttäjän syötteen validointia.

### Muut merkittävät löydökset

- Käytä samaa havaintojen tai perusteltujen ei-havaintojen muotoa kuin yllä.

Jokaisessa löydöksessä käytä yksiselitteistä muotoa:

`Tiedosto: <polku>:<rivinumero(t)> — Vakavuus: <korkea/keskitaso/pieni> — <lyhyt havainto>. Korjausehdotus: <konkreettinen toimenpide>.`

Anna eri löydöksille oma listaelementti. Älä käytä yleisiä väitteitä kuten “tietoturva on hyvä” ilman tiedosto- tai testiperustetta.

Raportin lopussa luettele kaikki läpikäydyt tiedostot. Erottele lähdekoodi-, testi-, template-/frontend- ja konfiguraatiotiedostot. Ilmoita jokaisen tiedoston kohdalla selvästi `käyty läpi`.

Jos et löytänyt huomautettavaa näkökulman osalta, kirjoita aiheesta osio, tiedostot tai testit, joihin perustelu nojautuu, ja miksi tarkastelun perusteella ei ole löydettävää riskiä.
