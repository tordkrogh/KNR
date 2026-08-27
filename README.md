# KNR – kvartalsvis nasjonalregnskap fra SSBs åpne data

Dette prosjektet erstatter Excel-arket som hentet kvartalsvis nasjonalregnskap
fra den interne FAME-databasen med `FAMEData()`-formler. Alle tallene finnes
åpent i SSBs statistikkbank, og hentes nå med et Python-skript. Regnearket som
faller ut inneholder bare ferdige tall – ingen eksterne oppslag og ingen kjeder
av arkformler.

## Kom i gang

```bash
pip install -r requirements.txt

python -m knr.cli build --oppfrisk     # hent ferske tall og bygg regnearket
python -m knr.cli build                # bygg på nytt fra mellomlagrede svar
python -m knr.cli csv                  # samme data som CSV (semikolon, komma)
python -m knr.cli vis bnpb.nr23_9fn    # se en serie i terminalen
```

Regnearket skrives til `output/KNR_<kvartal>kvartal_<år>.xlsx`. SSB-svarene
mellomlagres i `cache/`, slik at gjentatte kjøringer er raske og virker uten
nett. `--oppfrisk` hopper over mellomlageret.

## Hva ligger hvor

| Fil | Innhold |
| --- | --- |
| `config/knr.toml` | Hele oppsettet: hvilke serier som hentes, hva som beregnes, hvilke ark som skrives |
| `knr/ssb.py` | Klient mot SSBs PxWebApi, med mellomlagring og gjenforsøk |
| `knr/perioder.py` | Kvartals- og årsregning, inkludert dagsvekting av årstall |
| `knr/bygg.py` | Henting og alle beregninger (vekst, deflator, vekter, vekstbidrag) |
| `knr/regneark.py` | Skriver Excel-filen |
| `knr/cli.py` | Kommandolinje |
| `tests/sjekk_konsistens.py` | Interne konsistenssjekker på tallene |
| `tests/valider_mot_fame.py` | Sammenligner mot tallene i det gamle FAME-arket |
| `data/` | Det gamle arket, som referanse |
| `docs/kildekart.md` | Hvilken SSB-tabell og kode hver gamle FAME-serie svarer til |

## Å endre innhold

`config/knr.toml` er ment å redigeres, og dekker de vanlige endringene uten at
man trenger å røre koden:

- **Legge til eller fjerne serier**: rediger listene under `[koder]`.
  Rekkefølgen der er radrekkefølgen i regnearket. Etikettene hentes automatisk
  fra SSBs metadata, inkludert `¬`-markeringen som viser hierarkinivå.
- **Hente en ny størrelse**: legg til en `[[datasett]]`-blokk med tabellnummer,
  klassifikasjonsvariabel, kodeliste og `ContentsCode`.
- **Beregne noe nytt**: legg til en `[[avledet]]`-blokk. Tilgjengelige
  operasjoner er `qoq`, `yoy`, `roll4`, `diff`, `deflator`, `deflator_yoy`,
  `andel`, `vekstbidrag` og `ratio`.
- **Endre arkene**: `[[ark]]`-blokkene styrer fanerekkefølge, fanenavn, valgfri
  merknad i undertittelen og om arket skal ha et linjediagram.
- **Endre visningsvinduet**: `vindu_kvartaler` under `[kjoring]`. Det gamle
  arket viste 41 kvartaler (`LASTVALUE()-40`), som er standard her også.

## Arkene i regnearket

| Ark | Innhold |
| --- | --- |
| Les meg | Kilder, siste kvartal, hvordan filen bygges, avvik fra det gamle arket |
| Nøkkeltall | Siste kvartal for hovedstørrelsene: nivå, volumvekst siste fire kvartaler, rullerende årsvekst, prisvekst og vekstbidrag |
| Makro … (8 ark) | Hovedstørrelser i faste og løpende priser, volumvekst, prisvekst, vekter og vekstbidrag |
| Bruttoprodukt … (5 ark) | Bruttoprodukt etter næring i faste og løpende priser, volumvekst, prisvekst og vekstbidrag |
| Sysselsetting, Timeverk, Produktivitet | Sysselsatte personer og utførte timeverk etter næring, og bruttoprodukt per timeverk |
| Bruttoinvestering (3 ark) | Investering etter næring og etter kapitalart |
| Driftsresultat | Årlige tall fordelt på kvartaler |
| Data (lang) | Alle tall i langt format som Excel-tabell – kilde for pivottabeller |
| Oppslag | Velg datasett og kode, få serien ut. Formlene slår opp i «Data (lang)» med `SUMIFS` |
| Serieoversikt | Katalog over datasettene med kilde, enhet og dekning |

Presentasjonsarkene har kvartaler bortover og størrelser nedover, med frosne
ruter, filter på etikett og kode, og siste kvartal markert. Vekst- og
bidragsark har fargeskala.

## Kilder

Alt kommer fra SSBs statistikkbank, kvartalsvis nasjonalregnskap:

| Tabell | Innhold | Brukes til |
| --- | --- | --- |
| [09190](https://www.ssb.no/statbank/table/09190) | Makroøkonomiske hovedstørrelser, kvartal | Makro-arkene |
| [09171](https://www.ssb.no/statbank/table/09171) | Produksjon og inntekt etter næring, kvartal | Bruttoprodukt |
| [09175](https://www.ssb.no/statbank/table/09175) | Lønn og sysselsetting etter næring, kvartal | Sysselsetting, timeverk |
| [09183](https://www.ssb.no/statbank/table/09183) | Bruttoinvestering etter næring, kvartal | Investering |
| [09177](https://www.ssb.no/statbank/table/09177) | Eksport etter produkt, kvartal | Fastlandseksport |
| [09178](https://www.ssb.no/statbank/table/09178) | Import etter produkt, kvartal | Fastlandseksport |
| [09170](https://www.ssb.no/statbank/table/09170) | Produksjon og inntekt etter næring, år | Driftsresultat |

FAME-navnene oversettes slik:

| FAME-endelse | SSB-variabel | Betydning |
| --- | --- | --- |
| `.VL.S` | `FastePriserSesJust` / `BNPB2ses` / `FastePriserSes` | Faste 2023-priser, sesongjustert |
| `.VL.U` | `Faste` / `BNPB2` | Faste 2023-priser, ujustert |
| `.VR.U` | `Priser` / `BNPB` | Løpende priser, ujustert |
| `.VR.S` | `SysselsSesJust` / `TimeverkSesJust` | Nivå, sesongjustert (personer, timeverk) |
| `.VR` | `DRI` (årlig) | Driftsresultat, løpende priser |

Selve seriekodene er de samme i FAME og i SSB: FAME-navnet
`KOH.NRPRIV.VL.S` er SSB-koden `koh.nrpriv` med `FastePriserSesJust`.

## Slik er tallene beregnet

| Størrelse | Uttrykk |
| --- | --- |
| Volumvekst | `(x_t / x_{t-1} - 1) × 100` på faste priser, sesongjustert |
| Firekvartalsvekst | `(x_t / x_{t-4} - 1) × 100` |
| Rullerende årsvekst | `(snitt(t-3..t) / snitt(t-7..t-4) - 1) × 100` |
| Prisdeflator | `løpende / faste × 100` |
| Prisvekst | `((løpende_t/løpende_{t-4}) / (faste_t/faste_{t-4}) - 1) × 100` |
| Vekter | `x_t / aggregat_t × 100` |
| Vekstbidrag | `(x_t - x_{t-1}) / aggregat_{t-1} × 100` |
| Produktivitet | bruttoprodukt / utførte timeverk, begge sesongjustert |

Vekstbidraget regnes direkte fra nivåtallene. Det er det samme som
`vekt_{t-1} × volumvekst_t / 100` for poster med positive nivåer, men uttrykket
gjelder også for lagerendring og andre poster som kan være negative eller
krysse null. Der er vekst i prosent udefinert, og det gamle arket måtte derfor
ha en egen «Bidrag fra lager»-rad.

## Kontroller

```bash
python -m tests.sjekk_konsistens     # interne kontroller på tallene
python -m tests.valider_mot_fame     # sammenligning mot det gamle arket
```

`sjekk_konsistens` kontrollerer blant annet at deflatoren er 100 i basisåret,
at vekstbidragene summerer til BNP-veksten, at driftsresultatets kvartaler
summerer til årstallet, at næringene summerer til totalen, og at aggregatene i
tabell 09183 og 09190 er identiske.

`valider_mot_fame` sammenligner celle for celle mot tallene i
`data/KNR_2kvartal_2026.xlsx`. Faste priser og næringstall er i hovedsak
identiske. Se `docs/avvik.md` for gjennomgangen av avvikene.

## Kjente avvik fra det gamle arket

1. **Løpende priser var en gammel årgang.** FAME-serien `VR.U` gir en implisitt
   deflator på 90–95 i basisåret 2023, der den skal være 100. Tallene her er
   konsistente med faste priser: deflatoren er 100 i 2023 med et avvik på under
   0,01.
2. **Feil kode på én bruttoproduktrad.** Raden «Produksjon av kjemiske råvarer»
   hentet `BNPB.NR2316`, som er papir og papirvarer. Riktig kode er `nr2319`.
3. **Driftsresultat i jordbruk og skogbruk.** Det gamle arket brukte
   `DRIB`-serien, driftsresultat inkludert blandet inntekt. SSBs åpne tabell
   09170 publiserer bare driftsresultat, som er lavere. Alle andre næringer er
   identiske.
4. **Vekstbidrag.** Det gamle arket brukte vekt fra samme kvartal i
   EFNULAGER-arket og forrige kvartal i SANV-arket. Her brukes samme definisjon
   overalt, og bidragene summerer til aggregatets vekst.
5. **Reviderte historiske tall.** SSB reviderer historikken ved hver
   publisering. Nivåtall bakover i tid vil derfor avvike fra et ark som ble
   oppdatert ved en tidligere publisering.
6. **Arket «Forløp» er ikke med.** Det bygget på en intern KVARTS-kjøring
   (`nb26b19`) som ikke finnes i SSBs åpne data. Se `docs/avvik.md`.
