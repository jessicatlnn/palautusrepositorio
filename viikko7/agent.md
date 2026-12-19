Suurimmaksi osaksi agentti päätyi toimivaan ratkaisuun, jonka varmistin ajamalla syntaksitarkistuksen, 5 Robot-testistä läpi, sekä selaimen toiminta testit.
 Matkan varrella agentti tarvitsi melko paljon ohjausta ympäristöongelmissa, JSON-käsittelyssä ja lopetuslogiikan korjauksissa. Esimerkiksi aiemmin syntaksivirheinen
 tuomari.py vaati suoran korjauksen.

Toteutetut testit kattavat perustason toiminnan, mutta tasapelit, vastustajan voitto, virheelliset siirrot ja suljetun pelin toistokäyttö puuttuvat. 
Koodi oli pääosin ymmärrettävää ja KPS-kantaluokan käyttö vähensi toistuvuutta. Agentti paransi kovakoodatun Flask-secret-keyn ympäristömuuttujaan perustuvaan ratkaisuun.

Prompt-tiedostoa piti muuttaa, koska alkuperäinen versio ei riittävän tarkasti varmistanut koko projektin läpikäyntiä. 
Parannetulla promptilla katselmoinnin tuloksia oli helpompi validoida tiedostorakenteen, raportin ja ajettujen testien avulla. Katselmointi 
löysi todellisia puutteita, kuten vanhan konsoliviestin, debug-tilan, kovakoodatun avaimen ja puutteellisen testikattavuuden.

Uuden opiksi opin, että agentilta ei riitä pelkkä suorituskykyvetoisuus. Suunnitelma, rajatut muutokset, ajettavat todisteet ja tarkka raporttirakenne ovat välttämättömiä. 
Hyvä prompt rajaa myös tehtävän ulottuvuuden ja estää nopeasti ohittamasta testausta tai tiedostojen läpikäyntiä.

