# Videre arbeid

Oppfølgingspunkter for å forbedre og forenkle KNR-oppsettet. Listen er levende:
nye punkter legges til etter hvert, og løste punkter flyttes ned til «Gjort».

---

## 1. Lagre årganger, slik at revisjoner kan regnes ut

**Status:** ikke startet. Vurdert som gjennomførbart og billig.

SSB reviderer historikken ved hver publisering. I dag mister vi forrige årgang
når vi bygger på nytt, og kan derfor ikke svare på «hvor mye ble 1. kvartal
revidert opp da 2. kvartal kom?» – som er et av spørsmålene vi oftest får.

### Det viktigste funnet: råmaterialet finnes allerede

`cache/` inneholder de rå SSB-svarene, og spørrenøkkelen inkluderer listen over
kvartaler. Når et nytt kvartal kommer, endrer nøkkelen seg, og den nye
publiseringen havner i en *ny* fil ved siden av den gamle. Forrige årgang
overlever altså allerede – ved et uhell, ikke ved design.

Fire ting mangler før det er brukbart:

| Problem | Hva som må gjøres |
| --- | --- |
| Filnavnet er en hash. Ingen kan se hvilken årgang en fil hører til | Legg årgangen i stien: `cache/2026K2/09190_<hash>.json`, eller skriv et manifest |
| Metadatafilene bruker nøkkelen `meta:no` uansett årgang, og overskrives | Ta årgangen med i metadatanøkkelen |
| `cache/` er utenfor Git. Årgangene er ikke varige og deles ikke | Flytt årgangsarkivet til en egen, versjonert mappe |
| Ingenting leser mer enn gjeldende årgang | Ny `revisjon`-kommando |

### Hva som bør lagres

Tre alternativer, målt på faktiske tall (142 226 rader, full historikk):

| Format | Per årgang | Kan gjenskape nye beregninger? |
| --- | ---: | --- |
| Rå SSB-svar (JSON) | **520 KiB** | Ja |
| Smal lang tabell, gzip | 916 KiB | Nei |
| Full lang tabell, gzip | 1 698 KiB | Nei |

**Anbefaling: lagre de rå SSB-svarene.** De er minst, de skrives allerede, og de
er det eneste alternativet som gjør at en beregning vi legger til *senere* også
kan regnes bakover for gamle årganger. Et ferdigberegnet øyeblikksbilde fryser
beregningssettet slik det var den dagen.

Kostnaden er om lag 520 KiB × 4 publiseringer = **2 MiB i året**. Det er
uproblematisk å versjonere i Git.

### Skisse til gjennomføring

1. `knr/ssb.py`: la `SSBKlient` ta et `aargang`-argument og skrive til
   `aarganger/<aargang>/`. Årgangen bestemmes av siste publiserte kvartal, som
   `_finn_siste_kvartal()` alt finner. Metadatanøkkelen må inkludere årgangen.
2. `knr/bygg.py`: `bygg()` får et valgfritt `aargang`-argument. Med en eldre
   årgang leses bare fra arkivet, uten nettverk – da er *hele* beregningskjeden
   gjenskapt slik den ville sett ut den gangen, med dagens kode.
3. Ny kommando `python -m knr.cli revisjon --fra 2026K1 --til 2026K2`, som
   bygger begge årganger og differerer dem:
   - revisjon i nivå, i mill. kr og i prosent
   - revisjon i kvartalsvekst, i prosentpoeng – det er den som betyr noe
   - hvilke kvartaler som ble berørt, og hvor langt bakover
4. Nytt ark **«Revisjoner»**: for hver hovedstørrelse, revisjonen i
   kvartalsveksten for de siste åtte kvartalene, forrige årgang mot denne.
5. Kontroll i `sjekk_konsistens`: årgangsarkivet skal inneholde den årgangen
   filen er bygget på.

### Spørsmål som må avklares først

- **Hva er en årgang?** Nøkkelen bør være SSBs publisering, altså siste
  kvartal. Men SSB retter også tall *innenfor* en publiseringsrunde. Skal vi
  beholde både første og siste uttrekk per publisering, eller bare siste?
- **Hvor langt tilbake?** Vi har bare 2. kvartal 2026 nå. Arkivet begynner der,
  og blir først nyttig fra neste publisering. Verdt å merke seg at det ikke er
  mulig å hente gamle årganger fra SSBs API i ettertid.
- **Hovedrevisjoner.** Ved basisårsskifte endres nivåene i hele historikken, og
  en revisjonstabell blir vanskelig å lese. Slike årganger bør merkes særskilt.

---

## 2. Anslagsbaner og forløp

**Status:** ikke startet.

Arket `Forløp` i det gamle regnearket er ikke gjenskapt. Det sammenlignet
KNR-tall med en intern KVARTS-kjøring og med anslagsbaner lagt inn for hånd.
Historikken finnes i `makro_fast_sa` under `bnpb.nr23_9fn`; det som mangler er
et sted å legge anslagene. De bør ligge i en egen konfigurasjonsfil, ikke i
datauttrekket, slik at de versjoneres for seg og ikke blandes med SSB-tall.

## 3. Driftsresultat med blandet inntekt

**Status:** blokkert på kildevalg.

Det gamle arket brukte `DRIB` for jordbruk og skogbruk – driftsresultat
inkludert blandet inntekt. SSBs åpne tabell 09170 publiserer bare `DRI`. Om
skillet betyr noe for bruken, må blandet inntekt hentes fra en annen kilde. Se
`docs/avvik.md` punkt 3.

## 4. Repoet er offentlig, og default branch er arbeidsbranchen

**Status:** venter på avgjørelse.

Repoet er offentlig. `docs/kildekart.md` viser FIN-ets FAME-navn og
arkstrukturen. Originalarket er holdt utenfor Git fordi `Forløp` inneholder
interne anslag, men synligheten bør avgjøres bevisst.

Default branch peker fortsatt på arbeidsbranchen, siden repoet var tomt da
`main` ble opprettet. Settes under Settings → Branches etter at PR-en er merget.

## 5. Mindre punkter

- **Diagrammer.** Bare arket «Makro faste priser SA» har linjediagram. Flere
  ark kunne hatt det, eventuelt med FIN-designprofilen.
- **Ark som ikke er gjenskapt.** `Vekter_SANV` og `Volumvekst_brutto_S` var
  mellomregninger i det gamle arket. Dataene ligger inne, men de har ikke egne
  faner. Legges til med en `[[ark]]`-blokk om de trengs.
- **Størrelsen på «Data (lang)».** Arket har om lag 78 000 rader i
  visningsvinduet. Det virker greit i Excel, men om filen blir tung, kan arket
  begrenses til de datasettene som faktisk pivoteres.

---

## Gjort

- Henting flyttet fra FAME til SSBs åpne API, med alle beregninger i Python
- Løpende priser rettet: FAME-serien var en eldre årgang med feil deflator
- Feil kode rettet på bruttoproduktraden «Produksjon av kjemiske råvarer»
- Vekstbidrag gitt én definisjon som også håndterer lagerendring
- Produksjonssiden dokumentert og etterprøvd, med korrigerte vekstmål
  (`docs/produksjonssiden.md`)
