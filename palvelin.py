"""MCP-palvelin, joka hakee tietoa docs/-kansion dokumenteista.

MCP-client (esim. OpenCode) käynnistää tämän ohjelman itse, kun se on
määritelty tiedostossa opencode.json. Testaa palvelinta MCP Inspectorilla:

    ./run.sh inspector

Tehtävässä muokataan kohtia, jotka on merkitty MUOKKAA tai TEHTÄVÄ.
"""

from mcp.server.fastmcp import FastMCP

from yhteinen import hae_kokoelma

mcp = FastMCP("dokumentit")
col = hae_kokoelma()

# MUOKKAA: kokeile toista arvoa (esim. 1 tai 6) ja kerro raportissa, mitä muuttui.
HAKUTULOKSIA = 2


@mcp.tool()
def hae_dokumenteista(kysymys: str) -> list[dict]:
    # MUOKKAA: kirjoita alla oleva kuvaus uudelleen omalle aiheellesi.
    # Kielimalli lukee tämän kuvauksen ja päättää sen perusteella,
    # milloin työkalua kannattaa käyttää.
    """Hakee tietoa Lautapeliklubi Nopan säännöistä ja toiminnasta,
    esimerkiksi kokoontumisajoista ja kerhotilasta, jäsenyydestä ja
    jäsenmaksuista, pelien lainaamisesta kotiin sekä turnauksista ja
    erikoisilloista. Käytä tätä aina, kun käyttäjä kysyy Lautapeliklubi
    Noppaan tai sen toimintaan liittyvistä asioista, vaikka kysymyksessä ei
    mainittaisi klubin nimeä. Älä käytä tätä yleisiin lautapelikysymyksiin,
    kuten yksittäisen pelin sääntöihin, joita klubin dokumenteissa ei ole.
    Palauttaa osuvimmat tekstikohdat ja niiden lähdetiedostot."""
    r = col.query(query_texts=[kysymys], n_results=HAKUTULOKSIA)
    return [
        {"teksti": teksti, "lähde": meta["source"], "etäisyys": round(etaisyys, 3)}
        for teksti, meta, etaisyys in zip(
            r["documents"][0], r["metadatas"][0], r["distances"][0]
        )
    ]


# TEHTÄVÄ: toteuta työkalu, joka palauttaa listan dokumenttien nimistä.
#
# 1. Poista #-merkit alla olevien rivien alusta.
# 2. Korvaa rivi `return []` omalla koodillasi.
#
# Vihje: col.get(include=["metadatas"]) palauttaa sanakirjan, jonka avaimen
# "metadatas" arvo on lista. Listan jokainen alkio on sanakirja, jossa
# tiedoston nimi on avaimen "source" takana. Sama tiedosto esiintyy listassa
# monta kertaa (kerran jokaista palaa kohden), joten poista toistot.
# Palauta nimet aakkosjärjestyksessä.

@mcp.tool()
def listaa_dokumentit() -> list[str]:
    """Palauttaa listan kaikista Lautapeliklubi Nopan dokumenteista, joista
    hae_dokumenteista-työkalu hakee. Käytä, kun käyttäjä kysyy, mitä tietoa
    tai mitä dokumentteja on käytettävissä, tai haluaa tietää, mistä aiheista
    klubin tietoja löytyy."""
    tulos = col.get(include=["metadatas"])
    nimet = {m["source"] for m in tulos["metadatas"]}
    return sorted(nimet)

if __name__ == "__main__":
    mcp.run()
