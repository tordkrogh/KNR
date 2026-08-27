# BNP Fastlands-Norge fra produksjonssiden

Hvordan næringenes bruttoprodukt summerer seg til BNP Fastlands-Norge, hva SSB
dokumenterer, hva som er etterprøvd i KNR-tallene, og hva man må passe på når
man bygger vekstmål som korrigerer for volatile næringer.

## Sammenhengen

SSB definerer BNP i markedsverdi som

> «Summen av bruttoproduktet over alle næringer målt i basisverdi, tillagt
> summen av alle produktskatter og fratrukket summen av alle produktsubsidier.»

og BNP Fastlands-Norge som

> «bruttoproduktet for all innenlandsk produksjonsaktivitet utenom næringene
> utvinning av råolje og naturgass, rørtransport og utenriks sjøfart.»

Begge sitater fra [Begreper i nasjonalregnskapet](https://www.ssb.no/nasjonalregnskap-og-konjunkturer/begreper-i-nasjonalregnskapet).
Definisjonen av Fastlands-Norge ble endret ved 2014-revisjonen.

I kodene i statistikkbanken blir dette:

```
nr23_6fn  =  nr23_6  -  pub2X06  -  pub2X49B  -  pub2X50A
             alle       utvinning  rør-        utenriks
             næringer   olje/gass  transport   sjøfart

bnpb.nr23_9fn  =  nr23_6fn  +  bnpb.nr29korr
BNP FN            bruttoprodukt  produktavgifter
markedsverdi      FN basisverdi  og -subsidier
```

`nr23_6` og `nr23_6fn` ligger i tabell 09171 (`NACE`), `bnpb.nr23_9fn` og
`bnpb.nr29korr` i tabell 09190 (`Makrost`). `nr23_6fn` finnes i begge og er
identisk.

### Fellen: tjenester tilknyttet utvinning er innenfor Fastlands-Norge

Det er nærliggende å trekke fra `nr2X06_09`, «Utvinning av råolje og naturgass,
inkl. tjenester». Det er feil. Fastlands-Norge holder bare utvinningen selv
(`pub2X06`) utenfor, mens tjenester tilknyttet utvinning (`pub2X09`) regnes med.
Bruker man `nr2X06_09` blir Fastlands-Norge for lavt – 19 mrd. kr i 2. kvartal
2026, altså om lag 2 prosent.

Konsekvensen er at Fastlands-Norge inneholder en næring på nær 2 prosent som
følger petroleumssyklusen, og som svinger med et standardavvik på 5,5 prosent
per kvartal. Det er den enkeltnæringen som best begrunner en korrigert
vekstberegning.

## Etterprøvingen mot KNR-tallene

Alle tall under er fra `tests/sjekk_konsistens.py`, som kjøres ved hver
oppdatering.

| Identitet | Maksimalt avvik |
| --- | --- |
| `nr23_6 - pub2X06 - pub2X49B - pub2X50A = nr23_6fn` | 2 mill. kr |
| `nr23_6fn + bnpb.nr29korr = bnpb.nr23_9fn` | 1 mill. kr |
| `nr23_6 + bnpb.nr29korr = bnpb.nr23_9` | 1 mill. kr |
| `bnpb.nr23oljsj = pub2X06 + pub2X49B + pub2X50A` | 2 mill. kr |
| Sum av de 24 hovednæringene `= nr23_6` | 0,0005 % |

Alt i løpende priser, ujustert. Avvikene er avrunding til hele mill. kr.

Merk at hele produktavgiftsposten legges til Fastlands-Norge. Det er ikke bare
en tilnærming: identiteten `nr23_6fn + nr29korr = bnpb.nr23_9fn` holder til
1 mill. kr gjennom hele historikken.

## Kjedede volumtall er ikke additive

Dette er det som gjør oppgaven vanskelig, og det er verdt å ha tallene for det.

I faste priser er hvert aggregat kjedet for seg. Nivåene er additive i
referanseåret, og drifter fra hverandre bort fra det. Avviket mellom
`nr23_6 - pub2X06 - pub2X49B - pub2X50A` og SSBs egen `nr23_6fn`, i prosent av
nivået:

| År | Avvik | År | Avvik |
| --- | ---: | --- | ---: |
| 2008 | −3,6 % | 2019 | +0,4 % |
| 2010 | −2,3 % | 2020 | −1,3 % |
| 2013 | −0,8 % | 2022 | +0,1 % |
| 2016 | −1,1 % | 2023 | 0,000 % |
| 2018 | −0,4 % | 2024–2026 | 0,000 % |

Fra referanseåret 2023 og framover er subtraksjonen eksakt. Bakover vokser
avviket. Nivåtall for et egendefinert delaggregat langt tilbake i tid er derfor
ikke til å stole på.

**For vekstrater er utslaget mye mindre**, fordi driften er en glatt
nivåforskyvning. Men den er ikke glatt over årsskiftene, der kjedingen brytes,
og der kommer avvikene. Trekker man fra olje og utenriks sjøfart – store poster
med helt annen prisutvikling – blir kvartalsveksten feil med opptil 1,7
prosentpoeng, med de største utslagene i 1. kvartal.

For de delaggregatene det er aktuelt å lage – å holde innenlandske næringer
utenfor Fastlands-Norge – er utslaget lite. SSB publiserer selv Fastlands-Norge
utenom offentlig forvaltning (`bnpb.nr23_6fnxof`), som gir en fasit:

| Metode | Maks avvik mot SSB | Median |
| --- | ---: | ---: |
| Trekk fra i faste priser, regn vekst | 0,104 pp | 0,006 pp |
| Fjern bidraget, skaler med gjenstående vekt | 0,104 pp | 0,006 pp |
| Samme, men vekt fra løpende priser | 0,144 pp | 0,014 pp |

De to første er algebraisk samme uttrykk. Gjennomsnittlig avvik per år er
0,0001 pp fra 2023 og 0,02–0,14 pp bakover. Det holder godt for formålet.

## De to vekstmålene

Koden gir to måter å korrigere veksten, og de svarer på ulike spørsmål.

**`aggregat` – veksten i restaggregatet.** Nivået i Fastlands-Norge minus de
valgte næringene, og deretter kvartalsvekst. Dette er veksten i den delen av
økonomien man har igjen. Veksten reskaleres implisitt opp, siden nevneren er
det mindre aggregatet.

**`vekst_uten_bidrag` – veksten som om næringene var uendret.** Publisert
FN-vekst minus de valgte næringenes vekstbidrag, uten reskalering. Svarer på
«hva hadde veksten vært uten utslaget fra disse næringene», og er direkte
sammenlignbar med den publiserte veksten.

Forskjellen er reskaleringsfaktoren `1/(1 - vekt)`. Holder man de fire volatile
næringene utenfor, er vekten om lag 8 prosent, altså en faktor på 1,09.

## Hvor mye betyr korreksjonen

De fire små, volatile næringene er jordbruk og skogbruk, fiske og akvakultur,
kraftforsyning og tjenester tilknyttet utvinning. Vekt og volatilitet i
volumveksten, over visningsvinduet:

Vekten er andelen av Fastlands-Norge i faste priser, sesongjustert, siste
kvartal – samme grunnlag som vekstbidragene, slik at radene henger sammen.

| Næring | Kode | Vekt av FN | Std. i kvartalsvekst | Min | Maks |
| --- | --- | ---: | ---: | ---: | ---: |
| Jordbruk og skogbruk | `pub2X01_02` | 0,6 % | 12,2 | −33,1 | +52,4 |
| Fiske, fangst og akvakultur | `pub2X03` | 1,9 % | 8,6 | −14,6 | +20,7 |
| Kraftforsyning | `pub2X35` | 3,4 % | 4,6 | −9,0 | +8,3 |
| Tjenester tilknyttet utvinning | `pub2X09` | 2,0 % | 5,5 | −15,7 | +16,7 |
| *Fastlands-Norge i alt* | `nr23_6fn` | 100 % | 1,3 | | |
| Boligtjenester, egen bolig | `pub2X68B` | 9,4 % | 1,3 | −2,7 | +4,2 |
| Offentlig forvaltning | `nr24_5` | 23,6 % | 1,4 | −5,8 | +5,1 |

De fire utgjør til sammen om lag 8 prosent av Fastlands-Norge, men bidrar med
**0,2 prosentpoeng eller mer til kvartalsveksten i halvparten av kvartalene**,
og med over 0,1 prosentpoeng i tre av fire. Største utslag i vinduet er
0,65 prosentpoeng (4. kvartal 2018). Målt mot en typisk FN-vekst på 0,1–0,9
prosent per kvartal er det mye.

### Standardavviket er ikke det rette målet

Å holde de fire utenfor endrer standardavviket i kvartalsveksten lite, og for
det ene målet øker det. Utenom 2020:

| Serie | Std. i kvartalsvekst |
| --- | ---: |
| Fastlands-Norge i alt | 0,605 |
| Som om de fire var uendret (`vekst_uten_bidrag`) | 0,568 |
| Veksten i restaggregatet (`aggregat` + `qoq`) | 0,621 |

To grunner. Reskaleringen i restaggregatet blåser opp variansen med
8–9 prosent, som mer enn oppveier støyen man fjerner. Og bidragene fra de fire
er positivt korrelert med FN-veksten (0,35), så de er ikke ren støy – noe av
utslaget er felles konjunktur.

Poenget med korreksjonen er derfor ikke å få en glattere serie. Det er å kunne
si hva et *enkelt kvartal* egentlig viste. Da er `vekst_uten_bidrag` det målet
som lettest kan settes ved siden av den publiserte veksten.

Å holde offentlig forvaltning og boligtjenester utenfor er noe annet: de er
store og stabile, ikke volatile. Det målet – som lå på rad 89 i det gamle
arket, «Ekskl. offentlig, boligtjenester, kraft og fisk» – er et mål på
markedsrettet fastlandsøkonomi, ikke en støykorreksjon. Det ligger i
`fn_markedsrettet`.

## Slik er det satt opp

Fire varianter i `config/knr.toml`, gruppe `produksjon`:

| Datasett | Hva det er |
| --- | --- |
| `fn_ekskl_offentlig` | FN utenom offentlig forvaltning. Kontrollmål mot SSBs `bnpb.nr23_6fnxof` |
| `fn_ekskl_volatile` | FN utenom jordbruk, fiske, kraft og utvinningstjenester |
| `fn_volatile_uendret` | FN-vekst som om de fire var uendret |
| `fn_markedsrettet` | FN utenom offentlig, boligtjenester, kraft og fiske |

Arket **«Fastlands-BNP produksjon»** viser alle variantene mot den publiserte
FN-veksten, med de utvalgte næringenes vekstbidrag og vekter under, slik at man
ser hva som driver forskjellen.

Egne varianter legges til med en `[[avledet]]`-blokk:

```toml
[[avledet]]
id = "fn_egen_variant"
gruppe = "produksjon"
navn = "Bruttoprodukt Fastlands-Norge utenom ..."
op = "aggregat"            # eller "vekst_uten_bidrag"
kilde = "bnpb_fast_sa"
basis = "nr23_6fn"
naeringer = ["pub2X03", "pub2X35"]
enhet = "mill. kr"         # "prosent" for vekst_uten_bidrag
```

Bruk bare næringer som ikke overlapper hverandre i hierarkiet. `nr23ind` og
`pub2X24` sammen ville trukket fra metallproduksjonen to ganger.

## Kilder

- [Begreper i nasjonalregnskapet](https://www.ssb.no/nasjonalregnskap-og-konjunkturer/begreper-i-nasjonalregnskapet) – definisjonene av BNP, BNP Fastlands-Norge, bruttoprodukt, basisverdi og markedsverdi
- [Nasjonalregnskap, statistikkside](https://www.ssb.no/nasjonalregnskap-og-konjunkturer/nasjonalregnskap/statistikk/nasjonalregnskap) – publiseringer og om statistikken
- [Tabell 09171](https://www.ssb.no/statbank/table/09171) – produksjon og inntekt etter næring, kvartal
- [Tabell 09190](https://www.ssb.no/statbank/table/09190) – makroøkonomiske hovedstørrelser, kvartal
