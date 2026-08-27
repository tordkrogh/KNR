# Gjennomgang av avvikene mot det gamle FAME-arket

Kilde: `python -m tests.valider_mot_fame` kjørt mot
`data/KNR_2kvartal_2026.xlsx`, som ble oppdatert fra FAME 28. mai 2026.
Sammenligningen dekker 21 382 celler.

| Ark | Like | Avvik | Kommentar |
| --- | ---: | ---: | --- |
| Hoved_VL.S (faste priser SA) | 1 377 | 673 | Revidert sesongjustering |
| Hoved_VL.U (faste priser U) | 1 005 | 1 045 | Revisjon |
| Hoved_VR.U (løpende priser) | 199 | 1 851 | Gammel årgang i FAME, se punkt 1 |
| Bruttopr_VL.S | 1 174 | 753 | Revidert sesongjustering |
| Bruttopr_VL.U | 1 762 | 165 | Revisjon |
| Bruttopro_VR.U | 1 749 | 178 | Revisjon |
| Driftsresultat | 1 800 | 32 | Bare jordbruk og skogbruk, se punkt 3 |
| Sysselsetting_SA | 1 754 | 173 | Revidert sesongjustering, avrunding |
| Sysselsetting_U | 1 904 | 23 | Revisjon |
| Utførte timeverk | 1 650 | 230 | Revidert sesongjustering |
| Bruttoinv_VL.SA | 1 337 | 548 | Revidert sesongjustering |

Med unntak av løpende priser og jordbrukets driftsresultat er avvikene
konsentrert i de siste årene. Det er som forventet: SSB reviderer
sesongjusteringen og de nyeste årene ved hver publisering, og det gamle arket
gjenspeiler 1. kvartal 2026-publiseringen.

## 1. Løpende priser var en gammel årgang

FAME-serien `VR.U` og `VL.U` i det gamle arket var ikke fra samme
publiseringsårgang. Faste priser stemte eksakt med SSB, mens løpende priser lå
7–9 prosent lavere for hele historikken.

Kontrollen er basisåret. Kjedede volumtall i faste 2023-priser er per
definisjon lik løpende priser i 2023, så den implisitte deflatoren skal være
100 det året. I det gamle arket ga tallene:

| Kvartal | Løpende | Faste | Deflator |
| --- | ---: | ---: | ---: |
| 2023K1 | 468 554 | 521 036 | 89,9 |
| 2023K2 | 494 318 | 529 507 | 93,4 |
| 2023K3 | 474 423 | 511 408 | 92,8 |
| 2023K4 | 521 721 | 549 087 | 95,0 |

(Konsum i husholdninger og ideelle organisasjoner.)

Med SSB-tallene er årsdeflatoren for 2023 lik 100 for alle poster med et nivå
over 1 mrd. kr, med et maksimalt avvik på 0,005. Det er verifisert i
`tests/sjekk_konsistens.py`.

Praktisk betydning: nivåtall i løpende priser i det gamle arket var for lave.
Arket `Prisvekst_hoved` regnet prisvekst som forholdet mellom to
firekvartalsendringer, og en jevn nivåfeil faller i stor grad ut der. Men
alt som brukte nivået i løpende priser direkte – vekter regnet på løpende
priser, forholdstall mot BNP i løpende priser – var påvirket.

## 2. Feil kode på én bruttoproduktrad

I `Bruttopr_VL.S`, `Bruttopr_VL.U` og `Bruttopro_VR.U` var rad 20 merket
«Produksjon av kjemiske råvarer», men hentet `BNPB.NR2316`, som er
«Produksjon av papir og papirvarer». Samme serie lå allerede på rad 17.

Riktig kode er `nr2319`, som er den koden `Sysselsetting_SA` brukte på samme
rad. Kodelisten i `config/knr.toml` bruker `nr2319`.

De gamle bruttoproduktarkene manglet også radene `nr2310`
(næringsmidler uten fiskeforedling) og `nr2312` (bearbeiding og konservering av
fisk), som fantes i sysselsettingsarkene. Kodelisten er nå felles for alle
næringsark, slik at radene svarer til hverandre på tvers.

## 3. Driftsresultat i jordbruk og skogbruk

Det gamle arket hentet `DRIB.PUB2X01_02.VR` for jordbruk og skogbruk, mens
alle andre næringer brukte `DRI.`-prefikset. `DRIB` er driftsresultat inkludert
blandet inntekt, som er en stor post i jordbruket fordi mye av virksomheten er
selvstendig næringsdrivende.

SSBs åpne tabell 09170 publiserer bare `DRI` (driftsresultat). Årstallet for
jordbruk og skogbruk blir dermed omtrent 2,4 ganger lavere enn i det gamle
arket. Alle de 45 andre næringene stemmer.

Om skillet er viktig for bruken, må blandet inntekt hentes fra en annen kilde
enn 09170.

## 4. Kvartalsfordelingen av driftsresultat

SSB publiserer driftsresultat bare årlig. FAME-serien `DRI.*.VR` var kvartaler,
og metoden er reprodusert: årsverdien fordeles med en konstant dagsrate gjennom
året, slik at kvartalet får `årsverdi × dager i kvartalet / dager i året`.

Kontroll for «Totalt for næringer»:

| År | Kvartalsverdier i gammelt ark | Sum | SSB årstall |
| --- | --- | ---: | ---: |
| 2016 | 199 536,4 · 199 536,4 · 201 729,1 · 201 729,1 | 802 531 | 802 531 |
| 2017 | 230 342,1 · 232 901,4 · 235 460,8 · 235 460,8 | 934 165 | 934 165 |

2016 er skuddår med 91 dager i første og andre kvartal, som er grunnen til at
de to første kvartalene er like. Metoden treffer eksakt.

Merk at fordelingen ikke er en kvartalsvis konjunkturindikator. Den fordeler
årstallet jevnt, og gir ingen informasjon om utviklingen gjennom året. Siste
tilgjengelige år er 2025, så kvartalene i 2026 er tomme – slik de også var i
det gamle arket.

## 5. Vekstbidrag

Det gamle arket hadde to definisjoner:

- `Vekstbidrag_EFNULAGER`: `Volumvekst_t × Vekt_t / 100` (vekt fra samme kvartal)
- `Vekstbidrag_SANV`: `Volumvekst_t × Vekt_{t-1} / 100` (vekt fra forrige kvartal)

Bare den andre summerer til aggregatets vekst. Begge bryter dessuten sammen for
lagerendring og statistiske avvik, der nivået krysser null og vekst i prosent
er udefinert. Det gamle arket hadde derfor egne rader «Bidrag fra lager» og
«Utenom lager» regnet på en annen måte.

Her regnes bidraget direkte fra nivåtallene:

```
bidrag_t = (x_t - x_{t-1}) / aggregat_{t-1} × 100
```

Uttrykket er identisk med `vekt_{t-1} × volumvekst_t / 100` for poster med
positive nivåer, og gjelder også for restposter. Summen av bidragene til
BNP i alt – konsum, offentlig konsum, bruttoinvestering, verdigjenstander,
lagerendring, eksport minus import – avviker maksimalt 0,014 prosentpoeng fra
BNP-veksten over hele visningsvinduet.

For importpostene er bidraget til BNP lik verdien med motsatt fortegn. Det står
i undertittelen på bidragsarkene.

## 6. Serier SSB ikke publiserer

Kodelistene inneholder tre aggregater som bare finnes for noen størrelser:

| Kode | Etikett | Finnes i |
| --- | --- | --- |
| `nr23fn` | Markedsrettet virksomhet Fastlands-Norge | Bruttoprodukt, faste priser SA |
| `nr23mark` | Markedsrettet virksomhet | Bruttoprodukt, faste priser SA |
| `nrimark` | Ikke-markedsrettet virksomhet | Bruttoprodukt, faste priser SA |

De var også tomme i det gamle arket for sysselsetting, timeverk, investering og
løpende priser. Tomme rader utelates fra presentasjonsarkene, men kodene står
i konfigurasjonen slik at de kommer med dersom SSB begynner å publisere dem.

## 7. Arket «Forløp»

Arket sammenlignet KNR-tall med en intern KVARTS-kjøring og med anslagsbaner
lagt inn for hånd. Modellkjøringen finnes ikke i SSBs åpne data, og arket er
derfor ikke med.

To ting kan gjenskapes når det er ønskelig:

- Historikken for BNP Fastlands-Norge, sesongjustert og ujustert, ligger i
  `makro_fast_sa` og `makro_fast_u` under koden `bnpb.nr23_9fn`.
- Vekstbanene var manuelle anslag. De hører i et eget ark eller en egen
  konfigurasjonsfil, ikke i datauttrekket.
