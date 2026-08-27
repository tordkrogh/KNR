# Kildekart: FAME-serier mot SSBs statistikkbank

Generert av `python -m tools.lag_kildekart` fra `data/KNR_2kvartal_2026.xlsx` og `config/knr.toml`.

Seriekodene er de samme i FAME og hos SSB. Det som skiller er endelsen, som velger `ContentsCode` i SSB-tabellen.

## Datauttrekk

### Hoved_VL.S → makro_fast_sa

SSB tabell **09190**, variabel `Makrost`, statistikkvariabel `FastePriserSesJust` (mill. kr).

| Rad | Etikett i gammelt ark | FAME-serie | SSB-kode |
| ---: | --- | --- | --- |
| 6 | Konsum i husholdninger og ideelle organisasjoner | `KOH.NRPRIV.VL.S` | `koh.nrpriv` |
| 7 | &nbsp;&nbsp;&nbsp;&nbsp;Konsum i husholdninger | `KOH.NR61_.VL.S` | `koh.nr61_` |
| 8 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Varekonsum | `KOH.NR61VARE.VL.S` | `koh.nr61vare` |
| 9 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Tjenestekonsum | `KOH.NR61TJEN.VL.S` | `koh.nr61tjen` |
| 10 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Husholdningenes kjøp i utlandet | `KOH.NR61L8.VL.S` | `koh.nr61l8` |
| 11 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Utlendingers kjøp i Norge | `KOH.NR61L9.VL.S` | `koh.nr61l9` |
| 12 | &nbsp;&nbsp;&nbsp;&nbsp;Konsum i ideelle organisasjoner | `KOI.NR66_.VL.S` | `koi.nr66_` |
| 13 | Konsum i offentlig forvaltning | `KOO.NROFF.VL.S` | `koo.nroff` |
| 14 | &nbsp;&nbsp;&nbsp;&nbsp;Konsum i statsforvaltningen | `KOO.NR64_.VL.S` | `koo.nr64_` |
| 15 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Konsum i statsforvaltningen, sivilt | `KOO.NR64SIVIL.VL.S` | `koo.nr64sivil` |
| 16 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Konsum i statsforvaltningen, forsvar | `KOO.NR6401.VL.S` | `koo.nr6401` |
| 17 | &nbsp;&nbsp;&nbsp;&nbsp;Konsum i kommuneforvaltningen | `KOO.NR65_.VL.S` | `koo.nr65_` |
| 18 | Bruttoinvestering i fast realkapital | `BIF.NR83_6.VL.S` | `bif.nr83_6` |
| 19 | &nbsp;&nbsp;&nbsp;&nbsp;Utvinning og rørtransport (bruttoinvestering) | `BIF.NR83OLJROER.VL.S` | `bif.nr83oljroer` |
| 20 | &nbsp;&nbsp;&nbsp;&nbsp;Utenriks sjøfart (bruttoinvestering) | `BIF.PUB8X50A.VL.S` | `bif.pub8x50a` |
| 21 | &nbsp;&nbsp;&nbsp;&nbsp;Fastlands-Norge (bruttoinvestering) | `BIF.NR83_6FN.VL.S` | `bif.nr83_6fn` |
| 22 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Fastlands-Norge utenom offentlig forvaltning (bruttoinvestering) | `BIF.NR83_6FNXOF.VL.S` | `bif.nr83_6fnxof` |
| 23 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Næringer (bruttoinvestering) | `BIF.NR83NAER.VL.S` | `bif.nr83naer` |
| 24 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Tjenester tilknyttet utvinning (bruttoinvestering) | `BIF.NR8307.VL.S` | `bif.nr8307` |
| 25 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Andre tjenester (bruttoinvestering) | `BIF.NR83REST.VL.S` | `bif.nr83rest` |
| 26 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Industri og bergverk (bruttoinvestering) | `BIF.NR83INDBERG.VL.S` | `bif.nr83indberg` |
| 27 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Annen vareproduksjon (bruttoinvestering) | `BIF.NR83VARE.VL.S` | `bif.nr83vare` |
| 28 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Boliger (husholdninger) (bruttoinvestering) | `BIF.NR8368.VL.S` | `bif.nr8368` |
| 29 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Offentlig forvaltning (bruttoinvestering) | `BIF.NR84_5.VL.S` | `bif.nr84_5` |
| 30 | Lagerendring og statistiske avvik | `BIL.NR8LU_.VL.S` | `bil.nr8lu_` |
| 31 | Bruttoinvestering i alt | `BIF.NR8_.VL.S` | `bif.nr8_` |
| 32 | Innenlandsk sluttanvendelse | `MAKROK.NRIANV.VL.S` | `makrok.nrianv` |
| 33 | Etterspørsel fra Fastlands-Norge (ekskl. lagerendring) | `MAKROK.NREFN.VL.S` | `makrok.nrefn` |
| 34 | Etterspørsel fra offentlig forvaltning | `MAKROK.NREOFF.VL.S` | `makrok.nreoff` |
| 35 | Eksport i alt | `EKS.NRTOT.VL.S` | `eks.nrtot` |
| 36 | &nbsp;&nbsp;&nbsp;&nbsp;Tradisjonelle varer (eksport) | `EKS.NRTRADVARE.VL.S` | `eks.nrtradvare` |
| 37 | &nbsp;&nbsp;&nbsp;&nbsp;Råolje og naturgass (eksport) | `EKS.PUBOLJEGS.VL.S` | `eks.puboljegs` |
| 38 | &nbsp;&nbsp;&nbsp;&nbsp;Skip, plattformer og fly (eksport) | `EKS.NRSKIPLFLY.VL.S` | `eks.nrskiplfly` |
| 39 | &nbsp;&nbsp;&nbsp;&nbsp;Tjenester (eksport) | `EKS.NRTJEN.VL.S` | `eks.nrtjen` |
| 40 | Samlet sluttanvendelse | `MAKROK.NRSANV.VL.S` | `makrok.nrsanv` |
| 41 | Import i alt | `IMP.NRTOT.VL.S` | `imp.nrtot` |
| 42 | &nbsp;&nbsp;&nbsp;&nbsp;Tradisjonelle varer (import) | `IMP.NRTRADVARE.VL.S` | `imp.nrtradvare` |
| 43 | &nbsp;&nbsp;&nbsp;&nbsp;Råolje og naturgass (import) | `IMP.PUBOLJEGS.VL.S` | `imp.puboljegs` |
| 44 | &nbsp;&nbsp;&nbsp;&nbsp;Skip, plattformer og fly (import) | `IMP.NRSKIPLFLY.VL.S` | `imp.nrskiplfly` |
| 45 | &nbsp;&nbsp;&nbsp;&nbsp;Tjenester (import) | `IMP.NRTJEN.VL.S` | `imp.nrtjen` |
| 46 | Bruttonasjonalprodukt, markedsverdi | `BNPB.NR23_9.VL.S` | `bnpb.nr23_9` |
| 47 | Bruttonasjonalprodukt Fastlands-Norge, markedsverdi (fra Q1 1990) | `BNPB.NR23_9FN.VL.S` | `bnpb.nr23_9fn` |
| 48 | Oljevirksomhet og utenriks sjøfart | `BNPB.NR23OLJSJ.VL.S` | `bnpb.nr23oljsj` |
| 49 | Bruttoprodukt Fastlands-Norge, basisverdi | `BNPB.NR23_6FN.VL.S` | `bnpb.nr23_6fn` |
| 50 | &nbsp;&nbsp;&nbsp;&nbsp;Fastlands-Norge utenom offentlig forvaltning (bruttoprodukt) | `BNPB.NR23_6FNXOF.VL.S` | `bnpb.nr23_6fnxof` |
| 51 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Industri og bergverk (bruttoprodukt) | `BNPB.NR23INDBERG.VL.S` | `bnpb.nr23indberg` |
| 52 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Annen vareproduksjon (bruttoprodukt) | `BNPB.NR23VARE.VL.S` | `bnpb.nr23vare` |
| 53 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Tjenester inkl. boligtjenester (bruttoprodukt) | `BNPB.NR23PTJFN.VL.S` | `bnpb.nr23ptjfn` |
| 54 | &nbsp;&nbsp;&nbsp;&nbsp;Offentlig forvaltning (bruttoprodukt) | `BNPB.NR24_5.VL.S` | `bnpb.nr24_5` |
| 55 | Produktavgifter og -subsidier | `BNPB.NR29KORR.VL.S` | `bnpb.nr29korr` |
| 71 | Utenriks sjøfart, eksport | `EKS.pub501.VL.S` | `eks.pub501` |
| 72 | Rørtransport, eksport | `EKS.pub495.VL.S` | `eks.pub495` |
| 74 | Utenriks sjøfart, eksport | `IMP.pub501.VL.S` | `imp.pub501` |
| 75 | Rørtransport, eksport | `IMP.pub495.VL.S` | `imp.pub495` |
| 83 | Utførte timeverk, FAstlandsNorge | `TVU.nr23_6fn.VR.S` | `tvu.nr23_6fn` |
| 84 | Ujustert | `TVU.nr23_6fn.VR.U` | `tvu.nr23_6fn` |
| 86 | BNP fastland basisverdi | `BNPB.NR23_6FN.VL.S` | `bnpb.nr23_6fn` |
| 87 | ujustert | `BNPB.NR23_6FN.VL.U` | `bnpb.nr23_6fn` |
| 107 | EKS.NRTRADVARE.VL.U | `EKS.NRTRADVARE.VL.U` | `eks.nrtradvare` |
| 108 | EKS.NRTJEN.VL.U | `EKS.NRTJEN.VL.U` | `eks.nrtjen` |
| 109 | EKS.PUB501.VL.U | `EKS.PUB501.VL.U` | `eks.pub501` |
| 110 | EKS.PUB495.VL.U | `EKS.PUB495.VL.U` | `eks.pub495` |

### Hoved_VL.U → makro_fast_u

SSB tabell **09190**, variabel `Makrost`, statistikkvariabel `Faste` (mill. kr).

| Rad | Etikett i gammelt ark | FAME-serie | SSB-kode |
| ---: | --- | --- | --- |
| 7 | Konsum i husholdninger og ideelle organisasjoner | `KOH.NRPRIV.VL.U` | `koh.nrpriv` |
| 8 | &nbsp;&nbsp;&nbsp;&nbsp;Konsum i husholdninger | `KOH.NR61_.VL.U` | `koh.nr61_` |
| 9 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Varekonsum | `KOH.NR61VARE.VL.U` | `koh.nr61vare` |
| 10 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Tjenestekonsum | `KOH.NR61TJEN.VL.U` | `koh.nr61tjen` |
| 11 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Husholdningenes kjøp i utlandet | `KOH.NR61L8.VL.U` | `koh.nr61l8` |
| 12 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Utlendingers kjøp i Norge | `KOH.NR61L9.VL.U` | `koh.nr61l9` |
| 13 | &nbsp;&nbsp;&nbsp;&nbsp;Konsum i ideelle organisasjoner | `KOI.NR66_.VL.U` | `koi.nr66_` |
| 14 | Konsum i offentlig forvaltning | `KOO.NROFF.VL.U` | `koo.nroff` |
| 15 | &nbsp;&nbsp;&nbsp;&nbsp;Konsum i statsforvaltningen | `KOO.NR64_.VL.U` | `koo.nr64_` |
| 16 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Konsum i statsforvaltningen, sivilt | `KOO.NR64SIVIL.VL.U` | `koo.nr64sivil` |
| 17 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Konsum i statsforvaltningen, forsvar | `KOO.NR6401.VL.U` | `koo.nr6401` |
| 18 | &nbsp;&nbsp;&nbsp;&nbsp;Konsum i kommuneforvaltningen | `KOO.NR65_.VL.U` | `koo.nr65_` |
| 19 | Bruttoinvestering i fast realkapital | `BIF.NR83_6.VL.U` | `bif.nr83_6` |
| 20 | &nbsp;&nbsp;&nbsp;&nbsp;Utvinning og rørtransport (bruttoinvestering) | `BIF.NR83OLJROER.VL.U` | `bif.nr83oljroer` |
| 21 | &nbsp;&nbsp;&nbsp;&nbsp;Utenriks sjøfart (bruttoinvestering) | `BIF.PUB8X50A.VL.U` | `bif.pub8x50a` |
| 22 | &nbsp;&nbsp;&nbsp;&nbsp;Fastlands-Norge (bruttoinvestering) | `BIF.NR83_6FN.VL.U` | `bif.nr83_6fn` |
| 23 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Fastlands-Norge utenom offentlig forvaltning (bruttoinvestering) | `BIF.NR83_6FNXOF.VL.U` | `bif.nr83_6fnxof` |
| 24 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Næringer (bruttoinvestering) | `BIF.NR83NAER.VL.U` | `bif.nr83naer` |
| 25 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Tjenester tilknyttet utvinning (bruttoinvestering) | `BIF.NR8307.VL.U` | `bif.nr8307` |
| 26 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Andre tjenester (bruttoinvestering) | `BIF.NR83REST.VL.U` | `bif.nr83rest` |
| 27 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Industri og bergverk (bruttoinvestering) | `BIF.NR83INDBERG.VL.U` | `bif.nr83indberg` |
| 28 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Annen vareproduksjon (bruttoinvestering) | `BIF.NR83VARE.VL.U` | `bif.nr83vare` |
| 29 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Boliger (husholdninger) (bruttoinvestering) | `BIF.NR8368.VL.U` | `bif.nr8368` |
| 30 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Offentlig forvaltning (bruttoinvestering) | `BIF.NR84_5.VL.U` | `bif.nr84_5` |
| 31 | Lagerendring og statistiske avvik | `BIL.NR8LU_.VL.U` | `bil.nr8lu_` |
| 32 | Bruttoinvestering i alt | `BIF.NR8_.VL.U` | `bif.nr8_` |
| 33 | Innenlandsk sluttanvendelse | `MAKROK.NRIANV.VL.U` | `makrok.nrianv` |
| 34 | Etterspørsel fra Fastlands-Norge (ekskl. lagerendring) | `MAKROK.NREFN.VL.U` | `makrok.nrefn` |
| 35 | Etterspørsel fra offentlig forvaltning | `MAKROK.NREOFF.VL.U` | `makrok.nreoff` |
| 36 | Eksport i alt | `EKS.NRTOT.VL.U` | `eks.nrtot` |
| 37 | &nbsp;&nbsp;&nbsp;&nbsp;Tradisjonelle varer (eksport) | `EKS.NRTRADVARE.VL.U` | `eks.nrtradvare` |
| 38 | &nbsp;&nbsp;&nbsp;&nbsp;Råolje og naturgass (eksport) | `EKS.PUBOLJEGS.VL.U` | `eks.puboljegs` |
| 39 | &nbsp;&nbsp;&nbsp;&nbsp;Skip, plattformer og fly (eksport) | `EKS.NRSKIPLFLY.VL.U` | `eks.nrskiplfly` |
| 40 | &nbsp;&nbsp;&nbsp;&nbsp;Tjenester (eksport) | `EKS.NRTJEN.VL.U` | `eks.nrtjen` |
| 41 | Samlet sluttanvendelse | `MAKROK.NRSANV.VL.U` | `makrok.nrsanv` |
| 42 | Import i alt | `IMP.NRTOT.VL.U` | `imp.nrtot` |
| 43 | &nbsp;&nbsp;&nbsp;&nbsp;Tradisjonelle varer (import) | `IMP.NRTRADVARE.VL.U` | `imp.nrtradvare` |
| 44 | &nbsp;&nbsp;&nbsp;&nbsp;Råolje og naturgass (import) | `IMP.PUBOLJEGS.VL.U` | `imp.puboljegs` |
| 45 | &nbsp;&nbsp;&nbsp;&nbsp;Skip, plattformer og fly (import) | `IMP.NRSKIPLFLY.VL.U` | `imp.nrskiplfly` |
| 46 | &nbsp;&nbsp;&nbsp;&nbsp;Tjenester (import) | `IMP.NRTJEN.VL.U` | `imp.nrtjen` |
| 47 | Bruttonasjonalprodukt, markedsverdi | `BNPB.NR23_9.VL.U` | `bnpb.nr23_9` |
| 48 | Bruttonasjonalprodukt Fastlands-Norge, markedsverdi (fra Q1 1990) | `BNPB.NR23_9FN.VL.U` | `bnpb.nr23_9fn` |
| 49 | Oljevirksomhet og utenriks sjøfart | `BNPB.NR23OLJSJ.VL.U` | `bnpb.nr23oljsj` |
| 50 | Bruttoprodukt Fastlands-Norge, basisverdi | `BNPB.NR23_6FN.VL.U` | `bnpb.nr23_6fn` |
| 51 | &nbsp;&nbsp;&nbsp;&nbsp;Fastlands-Norge utenom offentlig forvaltning (bruttoprodukt) | `BNPB.NR23_6FNXOF.VL.U` | `bnpb.nr23_6fnxof` |
| 52 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Industri og bergverk (bruttoprodukt) | `BNPB.NR23INDBERG.VL.U` | `bnpb.nr23indberg` |
| 53 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Annen vareproduksjon (bruttoprodukt) | `BNPB.NR23VARE.VL.U` | `bnpb.nr23vare` |
| 54 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Tjenester inkl. boligtjenester (bruttoprodukt) | `BNPB.NR23PTJFN.VL.U` | `bnpb.nr23ptjfn` |
| 55 | &nbsp;&nbsp;&nbsp;&nbsp;Offentlig forvaltning (bruttoprodukt) | `BNPB.NR24_5.VL.U` | `bnpb.nr24_5` |
| 56 | Produktavgifter og -subsidier | `BNPB.NR29KORR.VL.U` | `bnpb.nr29korr` |

### Hoved_VR.U → makro_lopende_u

SSB tabell **09190**, variabel `Makrost`, statistikkvariabel `Priser` (mill. kr).

| Rad | Etikett i gammelt ark | FAME-serie | SSB-kode |
| ---: | --- | --- | --- |
| 7 | Konsum i husholdninger og ideelle organisasjoner | `KOH.NRPRIV.VR.U` | `koh.nrpriv` |
| 8 | &nbsp;&nbsp;&nbsp;&nbsp;Konsum i husholdninger | `KOH.NR61_.VR.U` | `koh.nr61_` |
| 9 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Varekonsum | `KOH.NR61VARE.VR.U` | `koh.nr61vare` |
| 10 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Tjenestekonsum | `KOH.NR61TJEN.VR.U` | `koh.nr61tjen` |
| 11 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Husholdningenes kjøp i utlandet | `KOH.NR61L8.VR.U` | `koh.nr61l8` |
| 12 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Utlendingers kjøp i Norge | `KOH.NR61L9.VR.U` | `koh.nr61l9` |
| 13 | &nbsp;&nbsp;&nbsp;&nbsp;Konsum i ideelle organisasjoner | `KOI.NR66_.VR.U` | `koi.nr66_` |
| 14 | Konsum i offentlig forvaltning | `KOO.NROFF.VR.U` | `koo.nroff` |
| 15 | &nbsp;&nbsp;&nbsp;&nbsp;Konsum i statsforvaltningen | `KOO.NR64_.VR.U` | `koo.nr64_` |
| 16 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Konsum i statsforvaltningen, sivilt | `KOO.NR64SIVIL.VR.U` | `koo.nr64sivil` |
| 17 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Konsum i statsforvaltningen, forsvar | `KOO.NR6401.VR.U` | `koo.nr6401` |
| 18 | &nbsp;&nbsp;&nbsp;&nbsp;Konsum i kommuneforvaltningen | `KOO.NR65_.VR.U` | `koo.nr65_` |
| 19 | Bruttoinvestering i fast realkapital | `BIF.NR83_6.VR.U` | `bif.nr83_6` |
| 20 | &nbsp;&nbsp;&nbsp;&nbsp;Utvinning og rørtransport (bruttoinvestering) | `BIF.NR83OLJROER.VR.U` | `bif.nr83oljroer` |
| 21 | &nbsp;&nbsp;&nbsp;&nbsp;Utenriks sjøfart (bruttoinvestering) | `BIF.PUB8X50A.VR.U` | `bif.pub8x50a` |
| 22 | &nbsp;&nbsp;&nbsp;&nbsp;Fastlands-Norge (bruttoinvestering) | `BIF.NR83_6FN.VR.U` | `bif.nr83_6fn` |
| 23 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Fastlands-Norge utenom offentlig forvaltning (bruttoinvestering) | `BIF.NR83_6FNXOF.VR.U` | `bif.nr83_6fnxof` |
| 24 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Næringer (bruttoinvestering) | `BIF.NR83NAER.VR.U` | `bif.nr83naer` |
| 25 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Tjenester tilknyttet utvinning (bruttoinvestering) | `BIF.NR8307.VR.U` | `bif.nr8307` |
| 26 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Andre tjenester (bruttoinvestering) | `BIF.NR83REST.VR.U` | `bif.nr83rest` |
| 27 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Industri og bergverk (bruttoinvestering) | `BIF.NR83INDBERG.VR.U` | `bif.nr83indberg` |
| 28 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Annen vareproduksjon (bruttoinvestering) | `BIF.NR83VARE.VR.U` | `bif.nr83vare` |
| 29 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Boliger (husholdninger) (bruttoinvestering) | `BIF.NR8368.VR.U` | `bif.nr8368` |
| 30 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Offentlig forvaltning (bruttoinvestering) | `BIF.NR84_5.VR.U` | `bif.nr84_5` |
| 31 | Lagerendring og statistiske avvik | `BIL.NR8LU_.VR.U` | `bil.nr8lu_` |
| 32 | Bruttoinvestering i alt | `BIF.NR8_.VR.U` | `bif.nr8_` |
| 33 | Innenlandsk sluttanvendelse | `MAKROK.NRIANV.VR.U` | `makrok.nrianv` |
| 34 | Etterspørsel fra Fastlands-Norge (ekskl. lagerendring) | `MAKROK.NREFN.VR.U` | `makrok.nrefn` |
| 35 | Etterspørsel fra offentlig forvaltning | `MAKROK.NREOFF.VR.U` | `makrok.nreoff` |
| 36 | Eksport i alt | `EKS.NRTOT.VR.U` | `eks.nrtot` |
| 37 | &nbsp;&nbsp;&nbsp;&nbsp;Tradisjonelle varer (eksport) | `EKS.NRTRADVARE.VR.U` | `eks.nrtradvare` |
| 38 | &nbsp;&nbsp;&nbsp;&nbsp;Råolje og naturgass (eksport) | `EKS.PUBOLJEGS.VR.U` | `eks.puboljegs` |
| 39 | &nbsp;&nbsp;&nbsp;&nbsp;Skip, plattformer og fly (eksport) | `EKS.NRSKIPLFLY.VR.U` | `eks.nrskiplfly` |
| 40 | &nbsp;&nbsp;&nbsp;&nbsp;Tjenester (eksport) | `EKS.NRTJEN.VR.U` | `eks.nrtjen` |
| 41 | Samlet sluttanvendelse | `MAKROK.NRSANV.VR.U` | `makrok.nrsanv` |
| 42 | Import i alt | `IMP.NRTOT.VR.U` | `imp.nrtot` |
| 43 | &nbsp;&nbsp;&nbsp;&nbsp;Tradisjonelle varer (import) | `IMP.NRTRADVARE.VR.U` | `imp.nrtradvare` |
| 44 | &nbsp;&nbsp;&nbsp;&nbsp;Råolje og naturgass (import) | `IMP.PUBOLJEGS.VR.U` | `imp.puboljegs` |
| 45 | &nbsp;&nbsp;&nbsp;&nbsp;Skip, plattformer og fly (import) | `IMP.NRSKIPLFLY.VR.U` | `imp.nrskiplfly` |
| 46 | &nbsp;&nbsp;&nbsp;&nbsp;Tjenester (import) | `IMP.NRTJEN.VR.U` | `imp.nrtjen` |
| 47 | Bruttonasjonalprodukt, markedsverdi | `BNPB.NR23_9.VR.U` | `bnpb.nr23_9` |
| 48 | Bruttonasjonalprodukt Fastlands-Norge, markedsverdi (fra Q1 1990) | `BNPB.NR23_9FN.VR.U` | `bnpb.nr23_9fn` |
| 49 | Oljevirksomhet og utenriks sjøfart | `BNPB.NR23OLJSJ.VR.U` | `bnpb.nr23oljsj` |
| 50 | Bruttoprodukt Fastlands-Norge, basisverdi | `BNPB.NR23_6FN.VR.U` | `bnpb.nr23_6fn` |
| 51 | &nbsp;&nbsp;&nbsp;&nbsp;Fastlands-Norge utenom offentlig forvaltning (bruttoprodukt) | `BNPB.NR23_6FNXOF.VR.U` | `bnpb.nr23_6fnxof` |
| 52 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Industri og bergverk (bruttoprodukt) | `BNPB.NR23INDBERG.VR.U` | `bnpb.nr23indberg` |
| 53 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Annen vareproduksjon (bruttoprodukt) | `BNPB.NR23VARE.VR.U` | `bnpb.nr23vare` |
| 54 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Tjenester inkl. boligtjenester (bruttoprodukt) | `BNPB.NR23PTJFN.VR.U` | `bnpb.nr23ptjfn` |
| 55 | &nbsp;&nbsp;&nbsp;&nbsp;Offentlig forvaltning (bruttoprodukt) | `BNPB.NR24_5.VR.U` | `bnpb.nr24_5` |
| 56 | Produktavgifter og -subsidier | `BNPB.NR29KORR.VR.U` | `bnpb.nr29korr` |

### Bruttopr_VL.S → bnpb_fast_sa

SSB tabell **09171**, variabel `NACE`, statistikkvariabel `BNPB2ses` (mill. kr).

| Rad | Etikett i gammelt ark | FAME-serie | SSB-kode |
| ---: | --- | --- | --- |
| 6 | Totalt for næringer | `BNPB.NR23_6.VL.S` | `nr23_6` |
| 7 | Jordbruk og skogbruk | `BNPB.PUB2X01_02.VL.S` | `pub2x01_02` |
| 8 | Fiske, fangst og akvakultur | `BNPB.PUB2X03.VL.S` | `pub2x03` |
| 9 | Bergverksdrift | `BNPB.PUB2X05.VL.S` | `pub2x05` |
| 10 | Utvinnning av råolje og naturgass, inkl. tjenester | `BNPB.NR2X06_09.VL.S` | `nr2x06_09` |
| 11 | &nbsp;&nbsp;&nbsp;&nbsp;Utvinning av råolje og naturgass | `BNPB.PUB2X06.VL.S` | `pub2x06` |
| 12 | &nbsp;&nbsp;&nbsp;&nbsp;Tjenester tilknyttet utvinning av råolje og naturgass | `BNPB.PUB2X09.VL.S` | `pub2x09` |
| 13 | Industri | `BNPB.NR23IND.VL.S` | `nr23ind` |
| 14 | &nbsp;&nbsp;&nbsp;&nbsp;Nærings-, drikkevare- og tobakksindustri | `BNPB.PUB2X10_12.VL.S` | `pub2x10_12` |
| 15 | &nbsp;&nbsp;&nbsp;&nbsp;Tekstil-, beklednings- og lærvareindustri | `BNPB.PUB2X13_15.VL.S` | `pub2x13_15` |
| 16 | &nbsp;&nbsp;&nbsp;&nbsp;Trelast- og trevareindustri, unntatt møbler | `BNPB.nr2315.VL.S` | `nr2315` |
| 17 | &nbsp;&nbsp;&nbsp;&nbsp;Produksjon av papir og papirvarer | `BNPB.nr2316.VL.S` | `nr2316` |
| 18 | &nbsp;&nbsp;&nbsp;&nbsp;Trykking og reproduksjon av innspilte opptak | `BNPB.PUB2X18.VL.S` | `pub2x18` |
| 19 | &nbsp;&nbsp;&nbsp;&nbsp;Oljeraffinering, kjemisk og farmasøytisk industri | `BNPB.PUB2X19_21.VL.S` | `pub2x19_21` |
| 20 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Produksjon av kjemiske råvarer | `BNPB.NR2316.VL.S` | `nr2316` |
| 21 | &nbsp;&nbsp;&nbsp;&nbsp;Gummivare- og plastindustri, mineralproduktindustri | `BNPB.PUB2X22_23.VL.S` | `pub2x22_23` |
| 22 | &nbsp;&nbsp;&nbsp;&nbsp;Produksjon av metaller | `BNPB.PUB2X24.VL.S` | `pub2x24` |
| 23 | &nbsp;&nbsp;&nbsp;&nbsp;Produksjon av metallvarer, elektrisk utstyr og maskiner | `BNPB.PUB2X25_28.VL.S` | `pub2x25_28` |
| 24 | &nbsp;&nbsp;&nbsp;&nbsp;Verftsindustri og transportmiddelindustri | `BNPB.PUB2X29_30.VL.S` | `pub2x29_30` |
| 25 | &nbsp;&nbsp;&nbsp;&nbsp;Produksjon av møbler og annen industriproduksjon | `BNPB.PUB2X31_32.VL.S` | `pub2x31_32` |
| 26 | &nbsp;&nbsp;&nbsp;&nbsp;Reparasjon og installasjon av maskiner og utstyr | `BNPB.PUB2X33.VL.S` | `pub2x33` |
| 27 | Elektrisitets-, gass- og varmtvannsforsyning | `BNPB.PUB2X35.VL.S` | `pub2x35` |
| 28 | Vannforsyning, avløp og renovasjon | `BNPB.PUB2X36_39.VL.S` | `pub2x36_39` |
| 29 | Bygge- og anleggsvirksomhet | `BNPB.PUB2X41_43.VL.S` | `pub2x41_43` |
| 30 | Varehandel og reparasjon av motorvogner | `BNPB.PUB2X45_47.VL.S` | `pub2x45_47` |
| 31 | Rørtransport | `BNPB.PUB2X49B.VL.S` | `pub2x49b` |
| 32 | Utenriks sjøfart | `BNPB.PUB2X50A.VL.S` | `pub2x50a` |
| 33 | Transport utenom utenriks sjøfart | `BNPB.PUB2X49A_52.VL.S` | `pub2x49a_52` |
| 34 | Post og distribusjonsvirksomhet | `BNPB.PUB2X53.VL.S` | `pub2x53` |
| 35 | Overnattings- og serveringsvirksomhet | `BNPB.PUB2X55_56.VL.S` | `pub2x55_56` |
| 36 | Informasjon og kommunikasjon | `BNPB.PUB2X58_63.VL.S` | `pub2x58_63` |
| 37 | Finansierings- og forsikringsvirksomhet | `BNPB.PUB2X64_66.VL.S` | `pub2x64_66` |
| 38 | Omsetning og drift av fast eiendom | `BNPB.PUB2X68A.VL.S` | `pub2x68a` |
| 39 | Boligtjenester, egen bolig | `BNPB.PUB2X68B.VL.S` | `pub2x68b` |
| 40 | Faglig, vitenskapelig og teknisk tjenesteyting | `BNPB.PUB2X69_75.VL.S` | `pub2x69_75` |
| 41 | Forretningsmessig tjenesteyting | `BNPB.PUB2X77_82.VL.S` | `pub2x77_82` |
| 42 | Offentlig admistrasjon og forsvar | `BNPB.PUB2X84.VL.S` | `pub2x84` |
| 43 | Undervisning | `BNPB.PUB2X85.VL.S` | `pub2x85` |
| 44 | Helse- og omsorgstjenester | `BNPB.PUB2X86_88.VL.S` | `pub2x86_88` |
| 45 | Kultur, underholdning og annen tjenesteyting | `BNPB.PUB2X90_97.VL.S` | `pub2x90_97` |
| 46 | Fastlands-Norge (markedsverdi) | `BNPB.NR23_9FN.VL.S` | `nr23_9fn` |
| 47 | &nbsp;&nbsp;&nbsp;&nbsp;Offentlig forvaltning | `BNPB.NR24_5.VL.S` | `nr24_5` |
| 48 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Statsforvaltning | `BNPB.NR24_.VL.S` | `nr24_` |
| 49 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Sivil forvaltning | `BNPB.NR24SIVIL.VL.S` | `nr24sivil` |
| 50 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Forsvar | `BNPB.NR2482.VL.S` | `nr2482` |
| 51 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Kommuneforvaltning | `BNPB.NR25_.VL.S` | `nr25_` |
| 52 | MEMO: Markedsrettet virksomhet Fastlands-Norge | `BNPB.NR23FN.VL.S` | `nr23fn` |
| 53 | Fastlands-Norge (basisverdi) | `BNPB.NR23_6FN.VL.S` | `nr23_6fn` |
| 94 |  | `BNPB.NR23MARK.VL.S.M` | `nr23mark` |

### Bruttopr_VL.U → bnpb_fast_u

SSB tabell **09171**, variabel `NACE`, statistikkvariabel `BNPB2` (mill. kr).

| Rad | Etikett i gammelt ark | FAME-serie | SSB-kode |
| ---: | --- | --- | --- |
| 6 | Totalt for næringer | `BNPB.NR23_6.VL.U` | `nr23_6` |
| 7 | Jordbruk og skogbruk | `BNPB.PUB2X01_02.VL.U` | `pub2x01_02` |
| 8 | Fiske, fangst og akvakultur | `BNPB.PUB2X03.VL.U` | `pub2x03` |
| 9 | Bergverksdrift | `BNPB.PUB2X05.VL.U` | `pub2x05` |
| 10 | Utvinnning av råolje og naturgass, inkl. tjenester | `BNPB.NR2X06_09.VL.U` | `nr2x06_09` |
| 11 | &nbsp;&nbsp;&nbsp;&nbsp;Utvinning av råolje og naturgass | `BNPB.PUB2X06.VL.U` | `pub2x06` |
| 12 | &nbsp;&nbsp;&nbsp;&nbsp;Tjenester tilknyttet utvinning av råolje og naturgass | `BNPB.PUB2X09.VL.U` | `pub2x09` |
| 13 | Industri | `BNPB.NR23IND.VL.U` | `nr23ind` |
| 14 | &nbsp;&nbsp;&nbsp;&nbsp;Nærings-, drikkevare- og tobakksindustri | `BNPB.PUB2X10_12.VL.U` | `pub2x10_12` |
| 15 | &nbsp;&nbsp;&nbsp;&nbsp;Tekstil-, beklednings- og lærvareindustri | `BNPB.PUB2X13_15.VL.U` | `pub2x13_15` |
| 16 | &nbsp;&nbsp;&nbsp;&nbsp;Trelast- og trevareindustri, unntatt møbler | `BNPB.nr2315.VL.U` | `nr2315` |
| 17 | &nbsp;&nbsp;&nbsp;&nbsp;Produksjon av papir og papirvarer | `BNPB.nr2316.VL.U` | `nr2316` |
| 18 | &nbsp;&nbsp;&nbsp;&nbsp;Trykking og reproduksjon av innspilte opptak | `BNPB.PUB2X18.VL.U` | `pub2x18` |
| 19 | &nbsp;&nbsp;&nbsp;&nbsp;Oljeraffinering, kjemisk og farmasøytisk industri | `BNPB.PUB2X19_21.VL.U` | `pub2x19_21` |
| 20 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Produksjon av kjemiske råvarer | `BNPB.NR2316.VL.U` | `nr2316` |
| 21 | &nbsp;&nbsp;&nbsp;&nbsp;Gummivare- og plastindustri, mineralproduktindustri | `BNPB.PUB2X22_23.VL.U` | `pub2x22_23` |
| 22 | &nbsp;&nbsp;&nbsp;&nbsp;Produksjon av metaller | `BNPB.PUB2X24.VL.U` | `pub2x24` |
| 23 | &nbsp;&nbsp;&nbsp;&nbsp;Produksjon av metallvarer, elektrisk utstyr og maskiner | `BNPB.PUB2X25_28.VL.U` | `pub2x25_28` |
| 24 | &nbsp;&nbsp;&nbsp;&nbsp;Verftsindustri og transportmiddelindustri | `BNPB.PUB2X29_30.VL.U` | `pub2x29_30` |
| 25 | &nbsp;&nbsp;&nbsp;&nbsp;Produksjon av møbler og annen industriproduksjon | `BNPB.PUB2X31_32.VL.U` | `pub2x31_32` |
| 26 | &nbsp;&nbsp;&nbsp;&nbsp;Reparasjon og installasjon av maskiner og utstyr | `BNPB.PUB2X33.VL.U` | `pub2x33` |
| 27 | Elektrisitets-, gass- og varmtvannsforsyning | `BNPB.PUB2X35.VL.U` | `pub2x35` |
| 28 | Vannforsyning, avløp og renovasjon | `BNPB.PUB2X36_39.VL.U` | `pub2x36_39` |
| 29 | Bygge- og anleggsvirksomhet | `BNPB.PUB2X41_43.VL.U` | `pub2x41_43` |
| 30 | Varehandel og reparasjon av motorvogner | `BNPB.PUB2X45_47.VL.U` | `pub2x45_47` |
| 31 | Rørtransport | `BNPB.PUB2X49B.VL.U` | `pub2x49b` |
| 32 | Utenriks sjøfart | `BNPB.PUB2X50A.VL.U` | `pub2x50a` |
| 33 | Transport utenom utenriks sjøfart | `BNPB.PUB2X49A_52.VL.U` | `pub2x49a_52` |
| 34 | Post og distribusjonsvirksomhet | `BNPB.PUB2X53.VL.U` | `pub2x53` |
| 35 | Overnattings- og serveringsvirksomhet | `BNPB.PUB2X55_56.VL.U` | `pub2x55_56` |
| 36 | Informasjon og kommunikasjon | `BNPB.PUB2X58_63.VL.U` | `pub2x58_63` |
| 37 | Finansierings- og forsikringsvirksomhet | `BNPB.PUB2X64_66.VL.U` | `pub2x64_66` |
| 38 | Omsetning og drift av fast eiendom | `BNPB.PUB2X68A.VL.U` | `pub2x68a` |
| 39 | Boligtjenester, egen bolig | `BNPB.PUB2X68B.VL.U` | `pub2x68b` |
| 40 | Faglig, vitenskapelig og teknisk tjenesteyting | `BNPB.PUB2X69_75.VL.U` | `pub2x69_75` |
| 41 | Forretningsmessig tjenesteyting | `BNPB.PUB2X77_82.VL.U` | `pub2x77_82` |
| 42 | Offentlig admistrasjon og forsvar | `BNPB.PUB2X84.VL.U` | `pub2x84` |
| 43 | Undervisning | `BNPB.PUB2X85.VL.U` | `pub2x85` |
| 44 | Helse- og omsorgstjenester | `BNPB.PUB2X86_88.VL.U` | `pub2x86_88` |
| 45 | Kultur, underholdning og annen tjenesteyting | `BNPB.PUB2X90_97.VL.U` | `pub2x90_97` |
| 46 | Fastlands-Norge (markedsverdi) | `BNPB.NR23_9FN.VL.U` | `nr23_9fn` |
| 47 | &nbsp;&nbsp;&nbsp;&nbsp;Offentlig forvaltning | `BNPB.NR24_5.VL.U` | `nr24_5` |
| 48 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Statsforvaltning | `BNPB.NR24_.VL.U` | `nr24_` |
| 49 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Sivil forvaltning | `BNPB.NR24SIVIL.VL.U` | `nr24sivil` |
| 50 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Forsvar | `BNPB.NR2482.VL.U` | `nr2482` |
| 51 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Kommuneforvaltning | `BNPB.NR25_.VL.U` | `nr25_` |
| 52 | MEMO: Markedsrettet virksomhet Fastlands-Norge | `BNPB.NR23FN.VL.U` | `nr23fn` |
| 53 | Fastlands-Norge (basisverdi) | `BNPB.NR23_6FN.VL.U` | `nr23_6fn` |

### Bruttopro_VR.U → bnpb_lopende_u

SSB tabell **09171**, variabel `NACE`, statistikkvariabel `BNPB` (mill. kr).

| Rad | Etikett i gammelt ark | FAME-serie | SSB-kode |
| ---: | --- | --- | --- |
| 6 | Totalt for næringer | `BNPB.NR23_6.VR.U` | `nr23_6` |
| 7 | Jordbruk og skogbruk | `BNPB.PUB2X01_02.VR.U` | `pub2x01_02` |
| 8 | Fiske, fangst og akvakultur | `BNPB.PUB2X03.VR.U` | `pub2x03` |
| 9 | Bergverksdrift | `BNPB.PUB2X05.VR.U` | `pub2x05` |
| 10 | Utvinnning av råolje og naturgass, inkl. tjenester | `BNPB.NR2X06_09.VR.U` | `nr2x06_09` |
| 11 | &nbsp;&nbsp;&nbsp;&nbsp;Utvinning av råolje og naturgass | `BNPB.PUB2X06.VR.U` | `pub2x06` |
| 12 | &nbsp;&nbsp;&nbsp;&nbsp;Tjenester tilknyttet utvinning av råolje og naturgass | `BNPB.PUB2X09.VR.U` | `pub2x09` |
| 13 | Industri | `BNPB.NR23IND.VR.U` | `nr23ind` |
| 14 | &nbsp;&nbsp;&nbsp;&nbsp;Nærings-, drikkevare- og tobakksindustri | `BNPB.PUB2X10_12.VR.U` | `pub2x10_12` |
| 15 | &nbsp;&nbsp;&nbsp;&nbsp;Tekstil-, beklednings- og lærvareindustri | `BNPB.PUB2X13_15.VR.U` | `pub2x13_15` |
| 16 | &nbsp;&nbsp;&nbsp;&nbsp;Trelast- og trevareindustri, unntatt møbler | `BNPB.nr2315.VR.U` | `nr2315` |
| 17 | &nbsp;&nbsp;&nbsp;&nbsp;Produksjon av papir og papirvarer | `BNPB.nr2316.VR.U` | `nr2316` |
| 18 | &nbsp;&nbsp;&nbsp;&nbsp;Trykking og reproduksjon av innspilte opptak | `BNPB.PUB2X18.VR.U` | `pub2x18` |
| 19 | &nbsp;&nbsp;&nbsp;&nbsp;Oljeraffinering, kjemisk og farmasøytisk industri | `BNPB.PUB2X19_21.VR.U` | `pub2x19_21` |
| 20 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Produksjon av kjemiske råvarer | `BNPB.NR2316.VR.U` | `nr2316` |
| 21 | &nbsp;&nbsp;&nbsp;&nbsp;Gummivare- og plastindustri, mineralproduktindustri | `BNPB.PUB2X22_23.VR.U` | `pub2x22_23` |
| 22 | &nbsp;&nbsp;&nbsp;&nbsp;Produksjon av metaller | `BNPB.PUB2X24.VR.U` | `pub2x24` |
| 23 | &nbsp;&nbsp;&nbsp;&nbsp;Produksjon av metallvarer, elektrisk utstyr og maskiner | `BNPB.PUB2X25_28.VR.U` | `pub2x25_28` |
| 24 | &nbsp;&nbsp;&nbsp;&nbsp;Verftsindustri og transportmiddelindustri | `BNPB.PUB2X29_30.VR.U` | `pub2x29_30` |
| 25 | &nbsp;&nbsp;&nbsp;&nbsp;Produksjon av møbler og annen industriproduksjon | `BNPB.PUB2X31_32.VR.U` | `pub2x31_32` |
| 26 | &nbsp;&nbsp;&nbsp;&nbsp;Reparasjon og installasjon av maskiner og utstyr | `BNPB.PUB2X33.VR.U` | `pub2x33` |
| 27 | Elektrisitets-, gass- og varmtvannsforsyning | `BNPB.PUB2X35.VR.U` | `pub2x35` |
| 28 | Vannforsyning, avløp og renovasjon | `BNPB.PUB2X36_39.VR.U` | `pub2x36_39` |
| 29 | Bygge- og anleggsvirksomhet | `BNPB.PUB2X41_43.VR.U` | `pub2x41_43` |
| 30 | Varehandel og reparasjon av motorvogner | `BNPB.PUB2X45_47.VR.U` | `pub2x45_47` |
| 31 | Rørtransport | `BNPB.PUB2X49B.VR.U` | `pub2x49b` |
| 32 | Utenriks sjøfart | `BNPB.PUB2X50A.VR.U` | `pub2x50a` |
| 33 | Transport utenom utenriks sjøfart | `BNPB.PUB2X49A_52.VR.U` | `pub2x49a_52` |
| 34 | Post og distribusjonsvirksomhet | `BNPB.PUB2X53.VR.U` | `pub2x53` |
| 35 | Overnattings- og serveringsvirksomhet | `BNPB.PUB2X55_56.VR.U` | `pub2x55_56` |
| 36 | Informasjon og kommunikasjon | `BNPB.PUB2X58_63.VR.U` | `pub2x58_63` |
| 37 | Finansierings- og forsikringsvirksomhet | `BNPB.PUB2X64_66.VR.U` | `pub2x64_66` |
| 38 | Omsetning og drift av fast eiendom | `BNPB.PUB2X68A.VR.U` | `pub2x68a` |
| 39 | Boligtjenester, egen bolig | `BNPB.PUB2X68B.VR.U` | `pub2x68b` |
| 40 | Faglig, vitenskapelig og teknisk tjenesteyting | `BNPB.PUB2X69_75.VR.U` | `pub2x69_75` |
| 41 | Forretningsmessig tjenesteyting | `BNPB.PUB2X77_82.VR.U` | `pub2x77_82` |
| 42 | Offentlig admistrasjon og forsvar | `BNPB.PUB2X84.VR.U` | `pub2x84` |
| 43 | Undervisning | `BNPB.PUB2X85.VR.U` | `pub2x85` |
| 44 | Helse- og omsorgstjenester | `BNPB.PUB2X86_88.VR.U` | `pub2x86_88` |
| 45 | Kultur, underholdning og annen tjenesteyting | `BNPB.PUB2X90_97.VR.U` | `pub2x90_97` |
| 46 | Fastlands-Norge (markedsverdi) | `BNPB.NR23_6FN.VR.U` | `nr23_6fn` |
| 47 | &nbsp;&nbsp;&nbsp;&nbsp;Offentlig forvaltning | `BNPB.NR24_5.VR.U` | `nr24_5` |
| 48 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Statsforvaltning | `BNPB.NR24_.VR.U` | `nr24_` |
| 49 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Sivil forvaltning | `BNPB.NR24SIVIL.VR.U` | `nr24sivil` |
| 50 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Forsvar | `BNPB.NR2482.VR.U` | `nr2482` |
| 51 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Kommuneforvaltning | `BNPB.NR25_.VR.U` | `nr25_` |
| 52 | MEMO: Markedsrettet virksomhet Fastlands-Norge | `BNPB.NR23FN.VR.U` | `nr23fn` |
| 53 | Fastlands-Norge (basisverdi) | `BNPB.NR23_6FN.VR.U` | `nr23_6fn` |

### Driftsresultat → driftsresultat_aar

SSB tabell **09170**, variabel `NACE`, statistikkvariabel `DRI` (mill. kr).

| Rad | Etikett i gammelt ark | FAME-serie | SSB-kode |
| ---: | --- | --- | --- |
| 6 | Totalt for næringer | `DRI.NR23_6.VR` | `nr23_6` |
| 7 | Jordbruk og skogbruk | `DRIB.PUB2X01_02.VR` | `pub2x01_02` |
| 8 | Fiske, fangst og akvakultur | `DRI.PUB2X03.VR` | `pub2x03` |
| 9 | Bergverksdrift | `DRI.PUB2X05.VR` | `pub2x05` |
| 10 | Utvinnning av råolje og naturgass, inkl. tjenester | `DRI.NR2X06_09.VR` | `nr2x06_09` |
| 11 | &nbsp;&nbsp;&nbsp;&nbsp;Utvinning av råolje og naturgass | `DRI.PUB2X06.VR` | `pub2x06` |
| 12 | &nbsp;&nbsp;&nbsp;&nbsp;Tjenester tilknyttet utvinning av råolje og naturgass | `DRI.PUB2X09.VR` | `pub2x09` |
| 13 | Industri | `DRI.NR23IND.VR` | `nr23ind` |
| 14 | &nbsp;&nbsp;&nbsp;&nbsp;Nærings-, drikkevare- og tobakksindustri | `DRI.PUB2X10_12.VR` | `pub2x10_12` |
| 15 | &nbsp;&nbsp;&nbsp;&nbsp;Tekstil-, beklednings- og lærvareindustri | `DRI.PUB2X13_15.VR` | `pub2x13_15` |
| 16 | &nbsp;&nbsp;&nbsp;&nbsp;Trelast- og trevareindustri, unntatt møbler | `DRI.nr2315.VR` | `nr2315` |
| 17 | &nbsp;&nbsp;&nbsp;&nbsp;Produksjon av papir og papirvarer | `DRI.nr2316.VR` | `nr2316` |
| 18 | &nbsp;&nbsp;&nbsp;&nbsp;Trykking og reproduksjon av innspilte opptak | `DRI.PUB2X18.VR` | `pub2x18` |
| 19 | &nbsp;&nbsp;&nbsp;&nbsp;Oljeraffinering, kjemisk og farmasøytisk industri | `DRI.PUB2X19_21.VR` | `pub2x19_21` |
| 20 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Produksjon av kjemiske råvarer | `DRI.NR2316.VR` | `nr2316` |
| 21 | &nbsp;&nbsp;&nbsp;&nbsp;Gummivare- og plastindustri, mineralproduktindustri | `DRI.PUB2X22_23.VR` | `pub2x22_23` |
| 22 | &nbsp;&nbsp;&nbsp;&nbsp;Produksjon av metaller | `DRI.PUB2X24.VR` | `pub2x24` |
| 23 | &nbsp;&nbsp;&nbsp;&nbsp;Produksjon av metallvarer, elektrisk utstyr og maskiner | `DRI.PUB2X25_28.VR` | `pub2x25_28` |
| 24 | &nbsp;&nbsp;&nbsp;&nbsp;Verftsindustri og transportmiddelindustri | `DRI.PUB2X29_30.VR` | `pub2x29_30` |
| 25 | &nbsp;&nbsp;&nbsp;&nbsp;Produksjon av møbler og annen industriproduksjon | `DRI.PUB2X31_32.VR` | `pub2x31_32` |
| 26 | &nbsp;&nbsp;&nbsp;&nbsp;Reparasjon og installasjon av maskiner og utstyr | `DRI.PUB2X33.VR` | `pub2x33` |
| 27 | Elektrisitets-, gass- og varmtvannsforsyning | `DRI.PUB2X35.VR` | `pub2x35` |
| 28 | Vannforsyning, avløp og renovasjon | `DRI.PUB2X36_39.VR` | `pub2x36_39` |
| 29 | Bygge- og anleggsvirksomhet | `DRI.PUB2X41_43.VR` | `pub2x41_43` |
| 30 | Varehandel og reparasjon av motorvogner | `DRI.PUB2X45_47.VR` | `pub2x45_47` |
| 31 | Rørtransport | `DRI.PUB2X49B.VR` | `pub2x49b` |
| 32 | Utenriks sjøfart | `DRI.PUB2X50A.VR` | `pub2x50a` |
| 33 | Transport utenom utenriks sjøfart | `DRI.PUB2X49A_52.VR` | `pub2x49a_52` |
| 34 | Post og distribusjonsvirksomhet | `DRI.PUB2X53.VR` | `pub2x53` |
| 35 | Overnattings- og serveringsvirksomhet | `DRI.PUB2X55_56.VR` | `pub2x55_56` |
| 36 | Informasjon og kommunikasjon | `DRI.PUB2X58_63.VR` | `pub2x58_63` |
| 37 | Finansierings- og forsikringsvirksomhet | `DRI.PUB2X64_66.VR` | `pub2x64_66` |
| 38 | Omsetning og drift av fast eiendom | `DRI.PUB2X68A.VR` | `pub2x68a` |
| 39 | Boligtjenester, egen bolig | `DRI.PUB2X68B.VR` | `pub2x68b` |
| 40 | Faglig, vitenskapelig og teknisk tjenesteyting | `DRI.PUB2X69_75.VR` | `pub2x69_75` |
| 41 | Forretningsmessig tjenesteyting | `DRI.PUB2X77_82.VR` | `pub2x77_82` |
| 42 | Offentlig admistrasjon og forsvar | `DRI.PUB2X84.VR` | `pub2x84` |
| 43 | Undervisning | `DRI.PUB2X85.VR` | `pub2x85` |
| 44 | Helse- og omsorgstjenester | `DRI.PUB2X86_88.VR` | `pub2x86_88` |
| 45 | Kultur, underholdning og annen tjenesteyting | `DRI.PUB2X90_97.VR` | `pub2x90_97` |
| 46 | Fastlands-Norge (markedsverdi) | `DRI.NR23_6FN.VR` | `nr23_6fn` |
| 47 | &nbsp;&nbsp;&nbsp;&nbsp;Offentlig forvaltning | `DRI.NR24_5.VR` | `nr24_5` |
| 48 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Statsforvaltning | `DRI.NR24_.VR` | `nr24_` |
| 49 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Sivil forvaltning | `DRI.NR24SIVIL.VR` | `nr24sivil` |
| 50 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Forsvar | `DRI.NR2482.VR` | `nr2482` |
| 51 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Kommuneforvaltning | `DRI.NR25_.VR` | `nr25_` |

### Sysselsetting_SA → sysselsatte_sa

SSB tabell **09175**, variabel `NACE`, statistikkvariabel `SysselsSesJust` (1 000 personer).

Serienavnet ble bygget i arket som `PES.` + næringskode + `.VR.S`.

| Rad | Etikett i gammelt ark | FAME-serie | SSB-kode |
| ---: | --- | --- | --- |
| 10 | Totalt for næringer | `PES.nr23_6.VR.S` | `nr23_6` |
| 11 | Jordbruk og skogbruk | `PES.pub2X01_02.VR.S` | `pub2x01_02` |
| 12 | Fiske, fangst og akvakultur | `PES.pub2X03.VR.S` | `pub2x03` |
| 13 | Bergverksdrift | `PES.pub2X05.VR.S` | `pub2x05` |
| 14 | Utvinning av råolje og naturgass, inkl. tjenester | `PES.nr2X06_09.VR.S` | `nr2x06_09` |
| 15 | &nbsp;&nbsp;&nbsp;&nbsp;Utvinning av råolje og naturgass | `PES.pub2X06.VR.S` | `pub2x06` |
| 16 | &nbsp;&nbsp;&nbsp;&nbsp;Tjenester tilknyttet utvinning av råolje og naturgass | `PES.pub2X09.VR.S` | `pub2x09` |
| 17 | Industri | `PES.nr23ind.VR.S` | `nr23ind` |
| 18 | &nbsp;&nbsp;&nbsp;&nbsp;Nærings-, drikkevare- og tobakksindustri | `PES.pub2X10_12.VR.S` | `pub2x10_12` |
| 19 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Næringsmidler u/fiskeforedling  inkl. drikkevarer og tobakk | `PES.nr2310.VR.S` | `nr2310` |
| 20 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Bearbeiding og konservering av fisk mv | `PES.nr2312.VR.S` | `nr2312` |
| 21 | &nbsp;&nbsp;&nbsp;&nbsp;Tekstil-, beklednings- og lærvareindustri | `PES.pub2X13_15.VR.S` | `pub2x13_15` |
| 22 | &nbsp;&nbsp;&nbsp;&nbsp;Trelast- og trevareindustri, unntatt møbler | `PES.nr2315.VR.S` | `nr2315` |
| 23 | &nbsp;&nbsp;&nbsp;&nbsp;Produksjon av papir og papirvarer | `PES.nr2316.VR.S` | `nr2316` |
| 24 | &nbsp;&nbsp;&nbsp;&nbsp;Trykking og reproduksjon av innspilte opptak | `PES.pub2X18.VR.S` | `pub2x18` |
| 25 | &nbsp;&nbsp;&nbsp;&nbsp;Oljeraffinering, kjemisk og farmasøytisk industri | `PES.pub2X19_21.VR.S` | `pub2x19_21` |
| 26 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Produksjon av kjemiske råvarer | `PES.nr2319.VR.S` | `nr2319` |
| 27 | &nbsp;&nbsp;&nbsp;&nbsp;Gummivare- og plastindustri, mineralproduktindustri | `PES.pub2X22_23.VR.S` | `pub2x22_23` |
| 28 | &nbsp;&nbsp;&nbsp;&nbsp;Produksjon av metaller | `PES.pub2X24.VR.S` | `pub2x24` |
| 29 | &nbsp;&nbsp;&nbsp;&nbsp;Produksjon av metallvarer, elektrisk utstyr og maskiner | `PES.pub2X25_28.VR.S` | `pub2x25_28` |
| 30 | &nbsp;&nbsp;&nbsp;&nbsp;Verftsindustri og annen transportmiddelindustri | `PES.pub2X29_30.VR.S` | `pub2x29_30` |
| 31 | &nbsp;&nbsp;&nbsp;&nbsp;Produksjon av møbler og annen industriproduksjon | `PES.pub2X31_32.VR.S` | `pub2x31_32` |
| 32 | &nbsp;&nbsp;&nbsp;&nbsp;Reparasjon og installasjon av maskiner og utstyr | `PES.pub2X33.VR.S` | `pub2x33` |
| 33 | Elektrisitets-, gass- og varmtvannsforsyning | `PES.pub2X35.VR.S` | `pub2x35` |
| 34 | Vannforsyning, avløp og renovasjon | `PES.pub2X36_39.VR.S` | `pub2x36_39` |
| 35 | Bygge- og anleggsvirksomhet | `PES.pub2X41_43.VR.S` | `pub2x41_43` |
| 36 | Varehandel og reparasjon av motorvogner | `PES.pub2X45_47.VR.S` | `pub2x45_47` |
| 37 | Rørtransport | `PES.pub2X49B.VR.S` | `pub2x49b` |
| 38 | Utenriks sjøfart | `PES.pub2X50A.VR.S` | `pub2x50a` |
| 39 | Transport utenom utenriks sjøfart | `PES.pub2X49A_52.VR.S` | `pub2x49a_52` |
| 40 | Post og distribusjonsvirksomhet | `PES.pub2X53.VR.S` | `pub2x53` |
| 41 | Overnattings- og serveringsvirksomhet | `PES.pub2X55_56.VR.S` | `pub2x55_56` |
| 42 | Informasjon og kommunikasjon | `PES.pub2X58_63.VR.S` | `pub2x58_63` |
| 43 | Finansierings- og forsikringsvirksomhet | `PES.pub2X64_66.VR.S` | `pub2x64_66` |
| 44 | Omsetning og drift av fast eiendom | `PES.pub2X68A.VR.S` | `pub2x68a` |
| 46 | Faglig, vitenskapelig og teknisk tjenesteyting | `PES.pub2X69_75.VR.S` | `pub2x69_75` |
| 47 | Forretningsmessig tjenesteyting | `PES.pub2X77_82.VR.S` | `pub2x77_82` |
| 48 | Offentlig administrasjon og forsvar | `PES.pub2X84.VR.S` | `pub2x84` |
| 49 | Undervisning | `PES.pub2X85.VR.S` | `pub2x85` |
| 50 | Helse- og omsorgstjenester | `PES.pub2X86_88.VR.S` | `pub2x86_88` |
| 51 | Kultur, underholdning og annen tjenesteyting | `PES.pub2X90_97.VR.S` | `pub2x90_97` |
| 52 | &nbsp;&nbsp;&nbsp;&nbsp;Offentlig forvaltning | `PES.nr24_5.VR.S` | `nr24_5` |
| 53 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Statsforvaltning | `PES.nr24_.VR.S` | `nr24_` |
| 54 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Sivil forvaltning | `PES.nr24sivil.VR.S` | `nr24sivil` |
| 55 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Forsvar | `PES.nr2482.VR.S` | `nr2482` |
| 56 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Kommuneforvaltning | `PES.nr25_.VR.S` | `nr25_` |
| 57 | Fastlands-Norge | `PES.nr23_6fn.VR.S` | `nr23_6fn` |
| 58 | &nbsp;&nbsp;&nbsp;&nbsp;Markedsrettet virksomhet Fastlands-Norge | `PES.nr23fn.VR.S` | `nr23fn` |
| 59 | Markedsrettet virksomhet | `PES.nr23mark.VR.S` | `nr23mark` |
| 60 | Ikke-markedsrettet virksomhet | `PES.nrimark.VR.S` | `nrimark` |

### Sysselsetting_U → sysselsatte_u

SSB tabell **09175**, variabel `NACE`, statistikkvariabel `Sysselsatte` (1 000 personer).

Serienavnet ble bygget i arket som `PES.` + næringskode + `.VR.U`.

| Rad | Etikett i gammelt ark | FAME-serie | SSB-kode |
| ---: | --- | --- | --- |
| 10 | Totalt for næringer | `PES.nr23_6.VR.U` | `nr23_6` |
| 11 | Jordbruk og skogbruk | `PES.pub2X01_02.VR.U` | `pub2x01_02` |
| 12 | Fiske, fangst og akvakultur | `PES.pub2X03.VR.U` | `pub2x03` |
| 13 | Bergverksdrift | `PES.pub2X05.VR.U` | `pub2x05` |
| 14 | Utvinning av råolje og naturgass, inkl. tjenester | `PES.nr2X06_09.VR.U` | `nr2x06_09` |
| 15 | &nbsp;&nbsp;&nbsp;&nbsp;Utvinning av råolje og naturgass | `PES.pub2X06.VR.U` | `pub2x06` |
| 16 | &nbsp;&nbsp;&nbsp;&nbsp;Tjenester tilknyttet utvinning av råolje og naturgass | `PES.pub2X09.VR.U` | `pub2x09` |
| 17 | Industri | `PES.nr23ind.VR.U` | `nr23ind` |
| 18 | &nbsp;&nbsp;&nbsp;&nbsp;Nærings-, drikkevare- og tobakksindustri | `PES.pub2X10_12.VR.U` | `pub2x10_12` |
| 19 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Næringsmidler u/fiskeforedling  inkl. drikkevarer og tobakk | `PES.nr2310.VR.U` | `nr2310` |
| 20 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Bearbeiding og konservering av fisk mv | `PES.nr2312.VR.U` | `nr2312` |
| 21 | &nbsp;&nbsp;&nbsp;&nbsp;Tekstil-, beklednings- og lærvareindustri | `PES.pub2X13_15.VR.U` | `pub2x13_15` |
| 22 | &nbsp;&nbsp;&nbsp;&nbsp;Trelast- og trevareindustri, unntatt møbler | `PES.nr2315.VR.U` | `nr2315` |
| 23 | &nbsp;&nbsp;&nbsp;&nbsp;Produksjon av papir og papirvarer | `PES.nr2316.VR.U` | `nr2316` |
| 24 | &nbsp;&nbsp;&nbsp;&nbsp;Trykking og reproduksjon av innspilte opptak | `PES.pub2X18.VR.U` | `pub2x18` |
| 25 | &nbsp;&nbsp;&nbsp;&nbsp;Oljeraffinering, kjemisk og farmasøytisk industri | `PES.pub2X19_21.VR.U` | `pub2x19_21` |
| 26 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Produksjon av kjemiske råvarer | `PES.nr2319.VR.U` | `nr2319` |
| 27 | &nbsp;&nbsp;&nbsp;&nbsp;Gummivare- og plastindustri, mineralproduktindustri | `PES.pub2X22_23.VR.U` | `pub2x22_23` |
| 28 | &nbsp;&nbsp;&nbsp;&nbsp;Produksjon av metaller | `PES.pub2X24.VR.U` | `pub2x24` |
| 29 | &nbsp;&nbsp;&nbsp;&nbsp;Produksjon av metallvarer, elektrisk utstyr og maskiner | `PES.pub2X25_28.VR.U` | `pub2x25_28` |
| 30 | &nbsp;&nbsp;&nbsp;&nbsp;Verftsindustri og annen transportmiddelindustri | `PES.pub2X29_30.VR.U` | `pub2x29_30` |
| 31 | &nbsp;&nbsp;&nbsp;&nbsp;Produksjon av møbler og annen industriproduksjon | `PES.pub2X31_32.VR.U` | `pub2x31_32` |
| 32 | &nbsp;&nbsp;&nbsp;&nbsp;Reparasjon og installasjon av maskiner og utstyr | `PES.pub2X33.VR.U` | `pub2x33` |
| 33 | Elektrisitets-, gass- og varmtvannsforsyning | `PES.pub2X35.VR.U` | `pub2x35` |
| 34 | Vannforsyning, avløp og renovasjon | `PES.pub2X36_39.VR.U` | `pub2x36_39` |
| 35 | Bygge- og anleggsvirksomhet | `PES.pub2X41_43.VR.U` | `pub2x41_43` |
| 36 | Varehandel og reparasjon av motorvogner | `PES.pub2X45_47.VR.U` | `pub2x45_47` |
| 37 | Rørtransport | `PES.pub2X49B.VR.U` | `pub2x49b` |
| 38 | Utenriks sjøfart | `PES.pub2X50A.VR.U` | `pub2x50a` |
| 39 | Transport utenom utenriks sjøfart | `PES.pub2X49A_52.VR.U` | `pub2x49a_52` |
| 40 | Post og distribusjonsvirksomhet | `PES.pub2X53.VR.U` | `pub2x53` |
| 41 | Overnattings- og serveringsvirksomhet | `PES.pub2X55_56.VR.U` | `pub2x55_56` |
| 42 | Informasjon og kommunikasjon | `PES.pub2X58_63.VR.U` | `pub2x58_63` |
| 43 | Finansierings- og forsikringsvirksomhet | `PES.pub2X64_66.VR.U` | `pub2x64_66` |
| 44 | Omsetning og drift av fast eiendom | `PES.pub2X68A.VR.U` | `pub2x68a` |
| 46 | Faglig, vitenskapelig og teknisk tjenesteyting | `PES.pub2X69_75.VR.U` | `pub2x69_75` |
| 47 | Forretningsmessig tjenesteyting | `PES.pub2X77_82.VR.U` | `pub2x77_82` |
| 48 | Offentlig administrasjon og forsvar | `PES.pub2X84.VR.U` | `pub2x84` |
| 49 | Undervisning | `PES.pub2X85.VR.U` | `pub2x85` |
| 50 | Helse- og omsorgstjenester | `PES.pub2X86_88.VR.U` | `pub2x86_88` |
| 51 | Kultur, underholdning og annen tjenesteyting | `PES.pub2X90_97.VR.U` | `pub2x90_97` |
| 52 | &nbsp;&nbsp;&nbsp;&nbsp;Offentlig forvaltning | `PES.nr24_5.VR.U` | `nr24_5` |
| 53 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Statsforvaltning | `PES.nr24_.VR.U` | `nr24_` |
| 54 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Sivil forvaltning | `PES.nr24sivil.VR.U` | `nr24sivil` |
| 55 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Forsvar | `PES.nr2482.VR.U` | `nr2482` |
| 56 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Kommuneforvaltning | `PES.nr25_.VR.U` | `nr25_` |
| 57 | Fastlands-Norge | `PES.nr23_6fn.VR.U` | `nr23_6fn` |
| 58 | &nbsp;&nbsp;&nbsp;&nbsp;Markedsrettet virksomhet Fastlands-Norge | `PES.nr23fn.VR.U` | `nr23fn` |
| 59 | Markedsrettet virksomhet | `PES.nr23mark.VR.U` | `nr23mark` |
| 60 | Ikke-markedsrettet virksomhet | `PES.nrimark.VR.U` | `nrimark` |

### Utførte timeverk → timeverk_sa

SSB tabell **09175**, variabel `NACE`, statistikkvariabel `TimeverkSesJust` (mill. timeverk).

| Rad | Etikett i gammelt ark | FAME-serie | SSB-kode |
| ---: | --- | --- | --- |

### Bruttoinv_VL.SA → bruttoinv_fast_sa

SSB tabell **09183**, variabel `NACE`, statistikkvariabel `FastePriserSes` (mill. kr).

Serienavnet ble bygget i arket som `BIF.` + næringskode + `.VL.S`.

| Rad | Etikett i gammelt ark | FAME-serie | SSB-kode |
| ---: | --- | --- | --- |
| 10 | Totalt for næringer | `BIF.nr83_6.VL.S` | `nr83_6` |
| 11 | Jordbruk og skogbruk | `BIF.pub2X01_02.VL.S` | `pub2x01_02` |
| 12 | Fiske, fangst og akvakultur | `BIF.pub2X03.VL.S` | `pub2x03` |
| 13 | Bergverksdrift | `BIF.pub2X05.VL.S` | `pub2x05` |
| 14 | Utvinning av råolje og naturgass, inkl. tjenester | `BIF.nr2X06_09.VL.S` | `nr2x06_09` |
| 15 | &nbsp;&nbsp;&nbsp;&nbsp;Utvinning av råolje og naturgass | `BIF.pub2X06.VL.S` | `pub2x06` |
| 16 | &nbsp;&nbsp;&nbsp;&nbsp;Tjenester tilknyttet utvinning av råolje og naturgass | `BIF.pub2X09.VL.S` | `pub2x09` |
| 17 | Industri | `BIF.nr23ind.VL.S` | `nr23ind` |
| 18 | &nbsp;&nbsp;&nbsp;&nbsp;Nærings-, drikkevare- og tobakksindustri | `BIF.pub2X10_12.VL.S` | `pub2x10_12` |
| 19 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Næringsmidler u/fiskeforedling  inkl. drikkevarer og tobakk | `BIF.nr2310.VL.S` | `nr2310` |
| 20 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Bearbeiding og konservering av fisk mv | `BIF.nr2312.VL.S` | `nr2312` |
| 21 | &nbsp;&nbsp;&nbsp;&nbsp;Tekstil-, beklednings- og lærvareindustri | `BIF.pub2X13_15.VL.S` | `pub2x13_15` |
| 22 | &nbsp;&nbsp;&nbsp;&nbsp;Trelast- og trevareindustri, unntatt møbler | `BIF.nr2315.VL.S` | `nr2315` |
| 23 | &nbsp;&nbsp;&nbsp;&nbsp;Produksjon av papir og papirvarer | `BIF.nr2316.VL.S` | `nr2316` |
| 24 | &nbsp;&nbsp;&nbsp;&nbsp;Trykking og reproduksjon av innspilte opptak | `BIF.pub2X18.VL.S` | `pub2x18` |
| 25 | &nbsp;&nbsp;&nbsp;&nbsp;Oljeraffinering, kjemisk og farmasøytisk industri | `BIF.pub2X19_21.VL.S` | `pub2x19_21` |
| 26 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Produksjon av kjemiske råvarer | `BIF.nr2319.VL.S` | `nr2319` |
| 27 | &nbsp;&nbsp;&nbsp;&nbsp;Gummivare- og plastindustri, mineralproduktindustri | `BIF.pub2X22_23.VL.S` | `pub2x22_23` |
| 28 | &nbsp;&nbsp;&nbsp;&nbsp;Produksjon av metaller | `BIF.pub2X24.VL.S` | `pub2x24` |
| 29 | &nbsp;&nbsp;&nbsp;&nbsp;Produksjon av metallvarer, elektrisk utstyr og maskiner | `BIF.pub2X25_28.VL.S` | `pub2x25_28` |
| 30 | &nbsp;&nbsp;&nbsp;&nbsp;Verftsindustri og annen transportmiddelindustri | `BIF.pub2X29_30.VL.S` | `pub2x29_30` |
| 31 | &nbsp;&nbsp;&nbsp;&nbsp;Produksjon av møbler og annen industriproduksjon | `BIF.pub2X31_32.VL.S` | `pub2x31_32` |
| 32 | &nbsp;&nbsp;&nbsp;&nbsp;Reparasjon og installasjon av maskiner og utstyr | `BIF.pub2X33.VL.S` | `pub2x33` |
| 33 | Elektrisitets-, gass- og varmtvannsforsyning | `BIF.pub2X35.VL.S` | `pub2x35` |
| 34 | Vannforsyning, avløp og renovasjon | `BIF.pub2X36_39.VL.S` | `pub2x36_39` |
| 35 | Bygge- og anleggsvirksomhet | `BIF.pub2X41_43.VL.S` | `pub2x41_43` |
| 36 | Varehandel og reparasjon av motorvogner | `BIF.pub2X45_47.VL.S` | `pub2x45_47` |
| 37 | Rørtransport | `BIF.pub2X49B.VL.S` | `pub2x49b` |
| 38 | Utenriks sjøfart | `BIF.pub2X50A.VL.S` | `pub2x50a` |
| 39 | Transport utenom utenriks sjøfart | `BIF.pub2X49A_52.VL.S` | `pub2x49a_52` |
| 40 | Post og distribusjonsvirksomhet | `BIF.pub2X53.VL.S` | `pub2x53` |
| 41 | Overnattings- og serveringsvirksomhet | `BIF.pub2X55_56.VL.S` | `pub2x55_56` |
| 42 | Informasjon og kommunikasjon | `BIF.pub2X58_63.VL.S` | `pub2x58_63` |
| 43 | Finansierings- og forsikringsvirksomhet | `BIF.pub2X64_66.VL.S` | `pub2x64_66` |
| 44 | Omsetning og drift av fast eiendom | `BIF.pub2X68A.VL.S` | `pub2x68a` |
| 45 | Boligtjenester, egen bolig | `BIF.pub2X68B.VL.S` | `pub2x68b` |
| 46 | Faglig, vitenskapelig og teknisk tjenesteyting | `BIF.pub2X69_75.VL.S` | `pub2x69_75` |
| 47 | Forretningsmessig tjenesteyting | `BIF.pub2X77_82.VL.S` | `pub2x77_82` |
| 48 | Offentlig administrasjon og forsvar | `BIF.pub2X84.VL.S` | `pub2x84` |
| 49 | Undervisning | `BIF.pub2X85.VL.S` | `pub2x85` |
| 50 | Helse- og omsorgstjenester | `BIF.pub2X86_88.VL.S` | `pub2x86_88` |
| 51 | Kultur, underholdning og annen tjenesteyting | `BIF.pub2X90_97.VL.S` | `pub2x90_97` |
| 52 | &nbsp;&nbsp;&nbsp;&nbsp;Offentlig forvaltning | `BIF.nr84_5.VL.S` | `nr84_5` |
| 53 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Statsforvaltning | `BIF.nr24_.VL.S` | `nr24_` |
| 54 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Sivil forvaltning | `BIF.nr24sivil.VL.S` | `nr24sivil` |
| 55 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Forsvar | `BIF.nr2482.VL.S` | `nr2482` |
| 56 | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Kommuneforvaltning | `BIF.nr25_.VL.S` | `nr25_` |
| 57 | Fastlands-Norge | `BIF.nr23_6fn.VL.S` | `nr23_6fn` |
| 58 | &nbsp;&nbsp;&nbsp;&nbsp;Markedsrettet virksomhet Fastlands-Norge | `BIF.nr23fn.VL.S` | `nr23fn` |
| 59 | &nbsp;&nbsp;&nbsp;&nbsp;Markedsrettet virksomhet | `BIF.nr23mark.VL.S` | `nr23mark` |
| 60 |  | `BIF.NR83_6FNXOF.VL.S` | `nr83_6fnxof` |

## Beregnede ark

Disse arkene hentet ingen data. De regnet på arkene over, og beregningene er flyttet til `knr/bygg.py`.

| Ark i gammelt ark | Datasett her | Uttrykk |
| --- | --- | --- |
| Volumvekst_hoved | `makro_volumvekst` | (x_t/x_{t-1}-1)×100 på faste priser SA |
| Prisvekst_hoved | `makro_prisvekst` | implisitt deflator, firekvartalsendring |
| Vekter_EFNULAGER | `makro_vekter_efn` | andel av makrok.nrefn |
| Vekstbidrag_EFNULAGER | `makro_bidrag_efn` | Δx_t/makrok.nrefn_{t-1}×100 |
| Vekter_SANV | `makro_vekter_sanv` | andel av makrok.nrsanv |
| Vekstbidrag_SANV | `makro_bidrag_sanv` | Δx_t/makrok.nrsanv_{t-1}×100 |
| Volumvekst_brutto_S | `bnpb_volumvekst` | (x_t/x_{t-1}-1)×100 |
| Vekter_brutto | `bnpb_vekter` | andel av nr23_6fn, løpende priser |
| Vekstbidrag_brutto | `bnpb_vekstbidrag` | Δx_t/nr23_6fn_{t-1}×100 |
| Sysselsetting_vekst | `sysselsatte_vekst` | (x_t/x_{t-1}-1)×100 |
| Sysselsetting_endring | `sysselsatte_endring` | x_t - x_{t-1} |
| Bruttoinv_volumvekst | `bruttoinv_volumvekst` | (x_t/x_{t-1}-1)×100 |
| Forløp | `—` | intern KVARTS-kjøring, ikke i SSBs åpne data |

## Nye datasett

Hentet fra samme SSB-tabeller, men uten motstykke i det gamle arket.

| Datasett | Kilde | Innhold |
| --- | --- | --- |
| `makro_lopende_sa` | tabell 09190 / `PriserSesJust` | Løpende priser, sesongjustert |
| `timeverk_u` | tabell 09175 / `Timeverk` | Utførte timeverk, ujustert |
| `bruttoinv_lopende_u` | tabell 09183 / `LPriser` | Bruttoinvestering. Løpende priser, ujustert |
| `eksport_fast_sa` | tabell 09177 / `FpriserSes` | Eksport. Faste priser, sesongjustert |
| `eksport_fast_u` | tabell 09177 / `Fpriser` | Eksport. Faste priser, ujustert |
| `import_fast_sa` | tabell 09178 / `FpriserSes` | Import. Faste priser, sesongjustert |
| `bruttoinv_kapitalart_sa` | tabell 09183 / `FastePriserSes` | Bruttoinvestering etter kapitalart. Faste priser, sesongjustert |
