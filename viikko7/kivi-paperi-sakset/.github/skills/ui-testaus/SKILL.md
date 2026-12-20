---
name: ui-testaus
description: 'Testaa web-käyttöliittymä selaimella Playwrightilla. Käytä kun käyttöliittymää on muutettu, käytettävyyttä tarkistetaan tai käyttäjä pyytää selaintestausta.'
argument-hint: 'Testattava web-sovellus'
user-invocable: true
disable-model-invocation: false
---

# UI-testauksen työskentelytapa

## Valmistelu

1. Käynnistä web-sovellus projektin juuresta komennolla `uv run python src/app.py`.
2. Varmista, että sovellus vastaa osoitteessa `http://127.0.0.1:8000`.

## Testaus

1. Avaa sovellus Playwright-selaimen avulla.
2. Testaa latautuminen, pääsivu, pelitilan vaihto ja nollaus.
3. Testaa pelin päättyminen kahden peräkkäisen voiton johdolla.
4. Testaa virheelliset siirtosyötteet.
5. Tarkista, että pisteet, historiarivi ja tilan lukitukset päivittyvät.

## Raportointi

Raportoi testit listana siten, että jokaisesta tilanteesta näkyy tulos:

- Testattava tilanne
- Odotettu tulos
- Todettu tulos
- Onnistui/epäonnistui
