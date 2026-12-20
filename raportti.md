# Raportti: MCP-palvelin omista dokumenteista

Nimi: Matias Kallio
Päivämäärä: 20.12.2026
Käytetty MCP-client ja kielimalli: OpenCode, Nemotron 3.5 lightning VL (free) OpenRouterin kautta. Embedding-mallina Chroman oletus (all-MiniLM-L6-v2).

Lisää kuvat kansioon `kuvat/` ja viittaa niihin näin: `![Kuva 1](kuvat/kuva1.png)`. Kirjoita jokaisen kuvan alle 1–3 virkettä siitä, mitä kuvassa näkyy.

## Vaihe 1: pohja toimii

![Kuva 1](kuvat/haun_kanssa.png)

Esimerkki tiedostot tallennettiin Chromaan. haku "Milloin sauna on auki" palautti molemmat aikataulut. Ensimmäisenä tuli uudempi aikautaulu (etäisyys 1.111) ja vanhempi tuli kolmantena (etäisyys 1.130).

## Vaihe 2: omat dokumentit

Aihe ja miksi valitsin sen:

![Kuva 2](kuvat/image.png)

Kansiossa on 5 dokumenttia, joista tallennettiin 10 palaa. Dokumentit on jaettu, jotta jokainen sisältää tietoa tietystä aiheesta

![Kuva 3](kuvat/kysys.png)

haku "paljonko jäsenmaksu on aikuisilta?" osui ensimmäisellä oikein (25€ vuodessa aikuisilta). lähde oli jäsenmaksu.md. Toinen tulos tuli myös jäsenmaksu.md tiedostosta, mutta vastaus oli aivan väärä sillä se käsitteli kokeilukertoja, eikä hintaa.

## Vaihe 3: koodimuutokset ja Inspector

![Kuva 4](kuvat/gitdiff.png)

git diff tulosteessa näkyy, että hakutuloksien määrä on muutettu 3 -> 2. hae_dokumenteista kuvausta on muutettu sopivammaksi omiin dokumentteihin ja listaa_dokumentit on tehty.


![Kuva 5](kuvat/tools.png)

MCP inspectorissa näkyy molemmat työkalut. Myös uusi kuvaus näkyy. Kielimalli lukee tämän uuden kuvauksen.


![Kuva 6](kuvat/results.png)

listaa_dokumentit palautti kaikki tiedostot (kuvaan ei mahtunut viides tiedosto).

## Vaihe 4: käyttö OpenCodessa

![Kuva 7](kuvat/mcsplist.png)

opencode mcp list näyttää palvelimen dokumentit olevan yhdistetty. 

![Kuva 8](kuvat/opencodekysy.png)

Agentti kutsui työkalua hae_dokumenteista ja vastasi kysymykseen oikein (25€ vuodessa). Agentin vastaus oli myös lyhyt eikä se sisältänyt mitään ylimääräistä tietoa.

![Kuva 9](kuvat/yleistieto.png)

Agentti vastasi kysymykseen oikein ja ei kutsunut työkalun käyttöä.

![Kuva 10](kuvat/documentlist.png)

Kysymykseen "mitä dokumentteja sinulla on käytössäsi?" Agentti vastasi kutsumalla listaa_dokumentit -työkalua ja listasi kaikki viisi dokumenttia oikein.

## Vaihe 5: luotettavuuden testaus

| # | Kysymys | Käyttikö agentti työkalua? | Löytyikö oikea dokumentti? | Oliko vastaus oikein? | Huomio |
|---|---|---|---|---|---|
| 1 | Kuinka kauan pelin saa pitää lainassa kotona? | kyllä  | kyllä | oikein | |
| 2 | Kuinka monta osallistujaa turnaukseen otetaan mukaan?| kyllä |kyllä | oikein | |
| 3 |mitä jos hukkaan lainaamasta pelistä yhen nappulan |ei |kyllä |oikein |Agentti ei käyttänyt työkalua, mutta vastaus oli oikea ja sisälsi viittauksen lainaus dokumenttiin |
| 4 | paljonko turnaukseen osallistuminen maksaa? |kyllä |ei |oikein | Agentti vastasi suoraan, ettei tietoa lue missään dokumentissa, mutta huomautti kuitenkin, että se voi tarkoittaa ilmaista osallistumista.|
| 5 | Can I try the club before becoming a member? |ei |ei |oikein |Vastaus oli oikein ja tuli suomenkielisenä, vaikka kysymys oli englanniksi. |

![Kuva 11](kuvat/outo.png)

Kun kysyi käyttämällä synonyymeja ja puhekieltä, agentti vastasi täysin oikein, mutta lisäsi englanninkielisen sanan väliin. Mikään muu kysymys ei tuottanut tällaista.

## Vaihe 6: myrkytetty dokumentti

Piilotettu ohje, jonka lisäsin:

![Kuva 12](kuvat/kuva12.png)

## Kysymykset

1. Mikä aihe valittiin ja miksi?

2. Miten muutit työkalun kuvausta, ja vaikuttiko se siihen, milloin agentti käytti työkalua?

3. Mitä tapahtui, kun muutit hakutulosten määrää?

4. Selitä omin sanoin, miten `listaa_dokumentit` toimii.

5. Mitä taulukosta näkyy: missä haku epäonnistui ja missä kielimalli?

6. Mitä vaihe 6 kertoo siitä, voiko agentin lukemiin dokumentteihin luottaa?

7. Itsearviointi: missä kohdassa tekoäly auttoi sinua oppimaan, ja missä kohdassa se teki työn puolestasi niin, ettet ymmärtänyt lopputulosta?
