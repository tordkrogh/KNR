"""Skriver regnearket.

Utdatafilen inneholder bare ferdige tall – ingen eksterne oppslag og ingen
kjeder av arkformler. Oppsettet er:

  Les meg          hva filen er, hvor tallene kommer fra, hvordan den bygges
  Nøkkeltall       siste kvartal med vekst og vekstbidrag
  <presentasjons>  ett ark per størrelse, kvartaler bortover, næringer nedover
  Data (lang)      alle tall i langt format, klart for pivottabell
  Serieoversikt    katalog over serier, SSB-tabell og kode
"""

from __future__ import annotations

import logging
from pathlib import Path

import pandas as pd
from openpyxl import Workbook
from openpyxl.chart import LineChart, Reference
from openpyxl.formatting.rule import ColorScaleRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.worksheet.table import Table, TableStyleInfo

from . import perioder as P
from .bygg import Datasett, Grunnlag, lang_tabell

LOG = logging.getLogger(__name__)

# -- Utseende ---------------------------------------------------------------

BLA = "1F3864"
LYSBLA = "DCE6F1"
GRA = "F2F2F2"
GRONN = "375623"

F_TITTEL = Font(name="Calibri", size=14, bold=True, color=BLA)
F_UNDER = Font(name="Calibri", size=10, italic=True, color="595959")
F_HODE = Font(name="Calibri", size=10, bold=True, color="FFFFFF")
F_ETIKETT = Font(name="Calibri", size=10)
F_AGG = Font(name="Calibri", size=10, bold=True)
F_LENKE = Font(name="Calibri", size=10, color="0563C1", underline="single")

FYLL_HODE = PatternFill("solid", fgColor=BLA)
FYLL_SISTE = PatternFill("solid", fgColor=LYSBLA)
FYLL_BAND = PatternFill("solid", fgColor=GRA)

KANT_HODE = Border(bottom=Side(style="thin", color=BLA))

TALLFORMAT = {
    "mill. kr": "#,##0",
    "prosent": "0.0",
    "prosentpoeng": "0.00",
    "indeks": "0.0",
    "1 000 personer": "#,##0.0",
    "mill. timeverk": "#,##0.0",
}
STANDARDFORMAT = "#,##0.00"

# Enheter der en fargeskala hjelper leseren
FARGESKALA_ENHETER = {"prosent", "prosentpoeng"}


def tallformat(enhet: str) -> str:
    return TALLFORMAT.get(enhet, STANDARDFORMAT)


# ---------------------------------------------------------------------------


def skriv(g: Grunnlag, sti: str | Path) -> Path:
    sti = Path(sti)
    sti.parent.mkdir(parents=True, exist_ok=True)
    wb = Workbook()
    wb.remove(wb.active)

    _ark_les_meg(wb, g)
    _ark_nokkeltall(wb, g)

    for spec in g.konfig.get("ark", []):
        blokker = _blokker(g, spec)
        if blokker is None:
            continue
        _ark_bredt(wb, g, blokker, spec)

    _ark_lang(wb, g)
    _ark_oppslag(wb, g)
    _ark_serieoversikt(wb, g)

    wb.save(sti)
    LOG.info("Skrev %s (%d ark)", sti, len(wb.sheetnames))
    return sti


# ---------------------------------------------------------------------------
# Les meg
# ---------------------------------------------------------------------------


def _ark_les_meg(wb: Workbook, g: Grunnlag) -> None:
    ws = wb.create_sheet("Les meg")
    ws.sheet_properties.tabColor = BLA
    ws.column_dimensions["A"].width = 30
    ws.column_dimensions["B"].width = 95
    ws.sheet_view.showGridLines = False

    rad = 1

    def linje(merkelapp: str, verdi: str = "", stil: str = "normal") -> None:
        nonlocal rad
        ws.cell(rad, 1, merkelapp)
        c = ws.cell(rad, 2, verdi)
        if stil == "tittel":
            ws.cell(rad, 1).font = F_TITTEL
        elif stil == "overskrift":
            ws.cell(rad, 1).font = F_AGG
        else:
            ws.cell(rad, 1).font = F_ETIKETT
            c.font = F_ETIKETT
        c.alignment = Alignment(wrap_text=True, vertical="top")
        rad += 1

    linje("Kvartalsvis nasjonalregnskap", "", "tittel")
    linje(
        "",
        "Tallene hentes direkte fra SSBs åpne statistikkbank og erstatter de "
        "tidligere FAMEData()-oppslagene mot den interne FAME-databasen.",
    )
    rad += 1
    linje("Siste kvartal", P.norsk_kvartal(g.siste_kvartal), "overskrift")
    linje("Visningsvindu", f"{P.norsk_kvartal(g.kvartaler[0])} – "
                          f"{P.norsk_kvartal(g.kvartaler[-1])} "
                          f"({len(g.kvartaler)} kvartaler)")
    linje("Hentet fra SSB", g.hentet)
    linje("Antall serier", str(sum(len(d.ramme.columns) for d in g.datasett.values())))
    rad += 1

    linje("Kilder", "", "overskrift")
    for tabell, info in sorted(g.tabellinfo.items()):
        ws.cell(rad, 1, f"SSB tabell {tabell}").font = F_ETIKETT
        c = ws.cell(rad, 2, info["tittel"])
        c.font = F_ETIKETT
        c.alignment = Alignment(wrap_text=True, vertical="top")
        rad += 1
        c = ws.cell(rad, 2, info["url"])
        c.hyperlink = info["url"]
        c.font = F_LENKE
        rad += 1
    rad += 1

    linje("Slik bygges filen på nytt", "", "overskrift")
    linje("1", "pip install -r requirements.txt")
    linje("2", "python -m knr.cli build --oppfrisk")
    linje(
        "3",
        "Filen skrives til output/. Uten --oppfrisk brukes mellomlagrede "
        "SSB-svar i cache/, som gjør at kjøringen også virker uten nett.",
    )
    linje(
        "Endre innhold",
        "config/knr.toml styrer hvilke serier som hentes, hvilke størrelser "
        "som beregnes og hvilke ark som skrives. Ingen kodeendring er "
        "nødvendig for å legge til eller fjerne serier.",
    )
    rad += 1

    linje("Slik er tallene beregnet", "", "overskrift")
    for tekst in [
        "Volumvekst: vekst fra foregående kvartal i faste priser, sesongjustert.",
        "Prisvekst: implisitt deflator, ((løpende_t/løpende_t-4) / "
        "(faste_t/faste_t-4) - 1) × 100.",
        "Vekter: seriens andel av aggregatet i samme kvartal, i prosent.",
        "Vekstbidrag: (x_t - x_t-1) / aggregat_t-1 × 100, i prosentpoeng. "
        "Det er det samme som vekt_t-1 × volumvekst_t / 100 for poster med "
        "positive nivåer, men gjelder også for lagerendring.",
        "Rullerende årsvekst: snittet av fire kvartaler mot snittet av de fire "
        "foregående.",
        "Driftsresultat publiseres bare årlig av SSB. Årstallet fordeles på "
        "kvartaler etter antall dager, samme metode som den gamle "
        "FAME-serien DRI.*.VR.",
    ]:
        c = ws.cell(rad, 2, "• " + tekst)
        c.font = F_ETIKETT
        c.alignment = Alignment(wrap_text=True, vertical="top")
        rad += 1
    rad += 1

    linje("Avvik fra det gamle arket", "", "overskrift")
    for tekst in [
        "Løpende priser: FAME-serien VR.U i det gamle arket var en eldre "
        "årgang. Den ga en implisitt deflator på 90–95 i basisåret 2023, der "
        "den skal være 100. SSB-tallene her er konsistente med faste priser.",
        "Bruttoprodukt, rad «Produksjon av kjemiske råvarer»: det gamle arket "
        "hentet BNPB.NR2316 (papir og papirvarer). Riktig kode er nr2319, som "
        "brukes her.",
        "Driftsresultat i jordbruk og skogbruk: det gamle arket brukte "
        "DRIB-serien (driftsresultat inkludert blandet inntekt). SSBs åpne "
        "tabell 09170 publiserer bare driftsresultat (DRI), som er lavere.",
        "Vekstbidrag: det gamle arket brukte vekt fra samme kvartal i "
        "EFNULAGER-arket og forrige kvartal i SANV-arket, og kunne ikke "
        "håndtere lagerendring. Bidraget regnes nå rett fra nivåtallene og "
        "summerer til aggregatets vekst.",
        "Nivåtall for kvartaler tilbake i tid kan avvike fra det gamle arket "
        "fordi SSB reviderer historikken ved hver publisering.",
        "Arket «Forløp» er ikke med. Det bygget på en intern KVARTS-kjøring "
        "(nb26b19) som ikke finnes i SSBs åpne data.",
    ]:
        c = ws.cell(rad, 2, "• " + tekst)
        c.font = F_ETIKETT
        c.alignment = Alignment(wrap_text=True, vertical="top")
        rad += 1


# ---------------------------------------------------------------------------
# Nøkkeltall
# ---------------------------------------------------------------------------


def _ark_nokkeltall(wb: Workbook, g: Grunnlag) -> None:
    ws = wb.create_sheet("Nøkkeltall")
    ws.sheet_properties.tabColor = GRONN
    ws.sheet_view.showGridLines = False

    koder = g.konfig.get("nokkeltall", {}).get("koder", [])
    niv = g["makro_fast_sa"]
    vekst = g["makro_volumvekst"].ramme
    roll = g["makro_volumvekst_roll4"].ramme
    pris = g["makro_prisvekst"].ramme
    bidrag = g["makro_bidrag_bnp"].ramme
    lopende = g["makro_lopende_u"].ramme

    kvartaler = g.kvartaler[-4:]
    siste = g.siste_kvartal

    ws.cell(1, 1, f"Nøkkeltall – {P.norsk_kvartal(siste)}").font = F_TITTEL
    ws.cell(2, 1, "Faste priser, sesongjustert. Vekst i prosent, vekstbidrag i "
                  "prosentpoeng. Løpende priser er ujustert.").font = F_UNDER

    hoderad = 4
    kolonner = [
        ("Størrelse", 52),
        ("Kode", 18),
        ("Nivå, mill. kr", 15),
        ("Løpende, mill. kr", 16),
    ]
    kolonner += [(f"Volumvekst {P.norsk_kvartal(k)}", 14) for k in kvartaler]
    kolonner += [
        ("Rullerende årsvekst", 14),
        (f"Prisvekst {P.norsk_kvartal(siste)}", 14),
        ("Vekstbidrag BNP FN", 15),
    ]
    for i, (navn, bredde) in enumerate(kolonner, start=1):
        c = ws.cell(hoderad, i, navn)
        c.font = F_HODE
        c.fill = FYLL_HODE
        c.alignment = Alignment(wrap_text=True, vertical="bottom",
                                horizontal="center" if i > 2 else "left")
        ws.column_dimensions[get_column_letter(i)].width = bredde
    ws.row_dimensions[hoderad].height = 34

    rad = hoderad + 1
    for kode in koder:
        kode = kode.lower()
        if kode not in niv.ramme.columns:
            continue
        etikett = niv.etiketter.get(kode, kode)
        nivaa = niv.nivaa.get(kode, 0)
        c = ws.cell(rad, 1, "    " * nivaa + etikett)
        c.font = F_ETIKETT if nivaa else F_AGG
        ws.cell(rad, 2, kode).font = Font(name="Consolas", size=9, color="808080")

        verdier = [
            (3, niv.ramme.at[siste, kode], "#,##0"),
            (4, lopende.at[siste, kode] if siste in lopende.index else None, "#,##0"),
        ]
        for j, k in enumerate(kvartaler):
            verdier.append((5 + j, vekst.at[k, kode], "0.0"))
        verdier += [
            (5 + len(kvartaler), roll.at[siste, kode], "0.0"),
            (6 + len(kvartaler), pris.at[siste, kode], "0.0"),
        ]
        # Vekstbidrag er bare meningsfullt for anvendelsessidens komponenter.
        # For BNP-aggregatene selv er andelen av BNP ikke en dekomponering.
        if not kode.startswith(("bnpb.", "makrok.")):
            verdier.append((7 + len(kvartaler), bidrag.at[siste, kode], "0.00"))
        else:
            verdier.append((7 + len(kvartaler), None, "0.00"))
        for kol, verdi, fmt in verdier:
            c = ws.cell(rad, kol)
            if verdi is not None and not pd.isna(verdi):
                c.value = float(verdi)
            c.number_format = fmt
            c.font = F_ETIKETT
        if rad % 2 == 0:
            for kol in range(1, len(kolonner) + 1):
                ws.cell(rad, kol).fill = FYLL_BAND
        rad += 1

    ws.freeze_panes = ws.cell(hoderad + 1, 3)
    # Fargeskala på vekstkolonnene
    forste = get_column_letter(5)
    siste_kol = get_column_letter(5 + len(kvartaler))
    ws.conditional_formatting.add(
        f"{forste}{hoderad+1}:{siste_kol}{rad-1}",
        ColorScaleRule(
            start_type="num", start_value=-2, start_color="F8696B",
            mid_type="num", mid_value=0, mid_color="FFFFFF",
            end_type="num", end_value=2, end_color="63BE7B",
        ),
    )
    ws.auto_filter.ref = f"A{hoderad}:{get_column_letter(len(kolonner))}{rad-1}"


# ---------------------------------------------------------------------------
# Brede presentasjonsark
# ---------------------------------------------------------------------------


def _blokker(g: Grunnlag, spec: dict) -> list[Datasett] | None:
    """Løs opp arkspesifikasjonen til datasettene som skal vises.

    Et ark oppgir enten `datasett = "id"` for hele datasettet, eller en eller
    flere `[[ark.blokk]]` med `datasett` og valgfritt `koder`, når bare noen
    serier skal med. Returnerer None om noe mangler, slik at arket hoppes over.
    """
    if spec.get("blokk"):
        oppsett = [
            (b["datasett"], [k.lower() for k in b.get("koder", [])])
            for b in spec["blokk"]
        ]
    else:
        oppsett = [(spec["datasett"], [])]

    mangler = [ds_id for ds_id, _ in oppsett if ds_id not in g.datasett]
    if mangler:
        LOG.warning("Hopper over arket %r: ukjente datasett %s", spec["ark"], mangler)
        return None

    ut = []
    for ds_id, koder in oppsett:
        ds = g[ds_id]
        if not koder:
            ut.append(ds)
            continue
        ukjente = [k for k in koder if k not in ds.ramme.columns]
        if ukjente:
            LOG.warning(
                "Hopper over arket %r: %s finnes ikke i %s",
                spec["ark"], ukjente, ds_id,
            )
            return None
        ut.append(ds.kopi_med(ramme=ds.ramme[koder]))
    return ut


def _ark_bredt(
    wb: Workbook, g: Grunnlag, datasett: list[Datasett], spec: dict
) -> None:
    """Bredt ark: kvartaler bortover, størrelser nedover.

    Flere datasett på samme ark får hver sin mellomtittel, og hver rad beholder
    tallformatet til sitt eget datasett. Det gjør det mulig å stille nivåer,
    vekstrater og bidrag opp mot hverandre i én tabell.
    """
    navn = spec["ark"][:31]
    ws = wb.create_sheet(navn)
    ws.sheet_view.showGridLines = False

    kvartaler = list(g.kvartaler)
    kvindeks = pd.PeriodIndex(kvartaler, freq="Q")
    flere = len(datasett) > 1

    ws.cell(1, 1, spec.get("tittel") or datasett[0].navn).font = F_TITTEL
    if flere:
        undertekst = spec.get("undertittel", "") or "Se «Serieoversikt» for kilder."
    else:
        undertekst = f"{datasett[0].enhet}. Kilde: {datasett[0].kilde}."
    if spec.get("merknad"):
        undertekst = (undertekst + " " + spec["merknad"]).strip()
    ws.cell(2, 1, undertekst).font = F_UNDER

    hoderad = 4
    ws.cell(hoderad, 1, "Størrelse").font = F_HODE
    ws.cell(hoderad, 2, "Kode").font = F_HODE
    for i, k in enumerate(kvartaler):
        c = ws.cell(hoderad, 3 + i, P.norsk_kvartal(k))
        c.font = F_HODE
        c.alignment = Alignment(horizontal="center")
        ws.column_dimensions[get_column_letter(3 + i)].width = 11
    for kol in range(1, 3 + len(kvartaler)):
        ws.cell(hoderad, kol).fill = FYLL_HODE
        ws.cell(hoderad, kol).border = KANT_HODE
    ws.column_dimensions["A"].width = 62 if flere else 54
    ws.column_dimensions["B"].width = 16

    rad = hoderad + 1
    prosentrader: list[int] = []
    for ds in datasett:
        # Noen aggregater i kodelistene publiseres ikke for alle størrelser
        # (f.eks. markedsrettet virksomhet i løpende priser). Tomme rader
        # utelates.
        ramme = ds.ramme.reindex(kvindeks).dropna(axis=1, how="all")
        if ramme.empty:
            continue
        fmt = tallformat(ds.enhet)

        # Gruppetittel bare når datasettet har flere serier. For enkeltserier
        # ville tittelen gjentatt radetiketten.
        if flere and len(ramme.columns) > 1:
            c = ws.cell(rad, 1, f"{ds.navn} ({ds.enhet})")
            c.font = Font(name="Calibri", size=10, bold=True, color=BLA)
            rad += 1

        for kode in ramme.columns:
            etikett = ds.etiketter.get(kode, kode)
            nivaa = ds.nivaa.get(kode, 0)
            if flere and len(ramme.columns) == 1:
                etikett = f"{etikett} ({ds.enhet})"
            c = ws.cell(rad, 1, "    " * nivaa + etikett)
            c.font = F_ETIKETT if nivaa else F_AGG
            ws.cell(rad, 2, kode).font = Font(
                name="Consolas", size=9, color="808080"
            )
            for i, k in enumerate(kvartaler):
                verdi = ramme.at[k, kode]
                c = ws.cell(rad, 3 + i)
                if not pd.isna(verdi):
                    c.value = float(verdi)
                c.number_format = fmt
                c.font = F_ETIKETT
            if ds.enhet in FARGESKALA_ENHETER:
                prosentrader.append(rad)
            rad += 1

    sluttrad = rad - 1
    sistekol = 2 + len(kvartaler)

    # Marker siste kvartal
    for r in range(hoderad, sluttrad + 1):
        ws.cell(r, sistekol).fill = FYLL_HODE if r == hoderad else FYLL_SISTE

    ws.freeze_panes = ws.cell(hoderad + 1, 3)
    ws.auto_filter.ref = f"A{hoderad}:B{sluttrad}"

    if prosentrader:
        omraade = " ".join(
            f"C{r}:{get_column_letter(sistekol)}{r}" for r in prosentrader
        )
        ws.conditional_formatting.add(
            omraade,
            ColorScaleRule(
                start_type="percentile", start_value=5, start_color="F8696B",
                mid_type="num", mid_value=0, mid_color="FFFFFF",
                end_type="percentile", end_value=95, end_color="63BE7B",
            ),
        )

    if spec.get("graf") and not flere:
        _legg_til_graf(ws, hoderad, sluttrad, sistekol, datasett[0])


def _legg_til_graf(
    ws, hoderad: int, sluttrad: int, sistekol: int, ds: Datasett, antall: int = 4
) -> None:
    graf = LineChart()
    graf.title = ds.navn
    graf.y_axis.title = ds.enhet
    graf.height = 8
    graf.width = 24
    data = Reference(
        ws, min_col=2, max_col=sistekol,
        min_row=hoderad + 1, max_row=min(hoderad + antall, sluttrad),
    )
    graf.add_data(data, titles_from_data=True, from_rows=True)
    kategorier = Reference(ws, min_col=3, max_col=sistekol, min_row=hoderad)
    graf.set_categories(kategorier)
    ws.add_chart(graf, f"A{sluttrad + 3}")


# ---------------------------------------------------------------------------
# Langt format + katalog
# ---------------------------------------------------------------------------


def _ark_lang(wb: Workbook, g: Grunnlag) -> None:
    tab = lang_tabell(g)
    ws = wb.create_sheet("Data (lang)")
    ws.sheet_properties.tabColor = GRONN

    ws.append(list(tab.columns))
    for rad in tab.itertuples(index=False, name=None):
        ws.append(list(rad))

    for i, kol in enumerate(tab.columns, start=1):
        bokstav = get_column_letter(i)
        ws.column_dimensions[bokstav].width = {
            "gruppe": 14, "datasett": 26, "størrelse": 46, "kode": 16,
            "serie": 46, "nivå": 7, "enhet": 16, "kvartal": 12,
            "år": 7, "kv": 5, "verdi": 14,
        }.get(kol, 14)
        ws.cell(1, i).font = F_HODE
        ws.cell(1, i).fill = FYLL_HODE

    verdikol = list(tab.columns).index("verdi") + 1
    for r in range(2, len(tab) + 2):
        ws.cell(r, verdikol).number_format = "#,##0.000"

    ref = f"A1:{get_column_letter(len(tab.columns))}{len(tab) + 1}"
    tabell = Table(displayName="KNR_data", ref=ref)
    tabell.tableStyleInfo = TableStyleInfo(
        name="TableStyleLight9", showRowStripes=True
    )
    ws.add_table(tabell)
    ws.freeze_panes = "A2"


def _ark_oppslag(wb: Workbook, g: Grunnlag) -> None:
    """Ark med levende formler: velg datasett og kode, få serien ut.

    Slår opp i «Data (lang)» med SUMIFS. Kombinasjonen datasett + kode +
    kvartal er unik, så summen er selve verdien.
    """
    ws = wb.create_sheet("Oppslag")
    ws.sheet_view.showGridLines = False
    ws.column_dimensions["A"].width = 18
    ws.column_dimensions["B"].width = 30
    ws.column_dimensions["C"].width = 18
    ws.column_dimensions["D"].width = 30
    ws.column_dimensions["E"].width = 18
    ws.column_dimensions["F"].width = 4

    ws.cell(1, 1, "Oppslag").font = F_TITTEL
    ws.cell(2, 1, "Skriv eller velg datasett og kode. Kolonnene fylles fra "
                  "arket «Data (lang)» med SUMIFS – endre fritt.").font = F_UNDER

    # Startverdier: BNP Fastlands-Norge i tre målestokker
    valg = [
        ("makro_fast_sa", "bnpb.nr23_9fn"),
        ("makro_volumvekst", "bnpb.nr23_9fn"),
        ("makro_lopende_u", "bnpb.nr23_9fn"),
    ]
    ws.cell(4, 1, "Datasett").font = F_AGG
    ws.cell(4, 2, "Kode").font = F_AGG
    for i, (ds_id, kode) in enumerate(valg):
        ws.cell(5 + i, 1, ds_id).font = F_ETIKETT
        ws.cell(5 + i, 2, kode).font = F_ETIKETT

    hoderad = 10
    ws.cell(hoderad, 1, "Kvartal").font = F_HODE
    ws.cell(hoderad, 1).fill = FYLL_HODE
    for i in range(len(valg)):
        c = ws.cell(hoderad, 2 + i)
        c.value = f"=A{5+i}&\" / \"&B{5+i}"
        c.font = F_HODE
        c.fill = FYLL_HODE
        c.alignment = Alignment(wrap_text=True, horizontal="center")
        ws.column_dimensions[get_column_letter(2 + i)].width = 26
    ws.row_dimensions[hoderad].height = 30

    lang = "'Data (lang)'"
    for r, kvartal in enumerate(g.kvartaler, start=hoderad + 1):
        ws.cell(r, 1, P.norsk_kvartal(kvartal)).font = F_ETIKETT
        for i in range(len(valg)):
            c = ws.cell(r, 2 + i)
            c.value = (
                f"=IFERROR(SUMIFS({lang}!$K:$K,"
                f"{lang}!$B:$B,${get_column_letter(1)}${5+i},"
                f"{lang}!$D:$D,${get_column_letter(2)}${5+i},"
                f"{lang}!$H:$H,$A{r}),\"\")"
            )
            c.number_format = "#,##0.000"
            c.font = F_ETIKETT

    ws.freeze_panes = ws.cell(hoderad + 1, 2)

    # Nedtrekksliste over datasett, hentet fra Serieoversikt
    dv = DataValidation(
        type="list",
        formula1=f"=Serieoversikt!$A$2:$A${len(g.datasett) + 1}",
        allow_blank=True,
        showDropDown=False,
    )
    dv.error = "Velg et datasett-id fra arket Serieoversikt."
    ws.add_data_validation(dv)
    dv.add(f"A5:A{4 + len(valg)}")


def _ark_serieoversikt(wb: Workbook, g: Grunnlag) -> None:
    ws = wb.create_sheet("Serieoversikt")
    hode = [
        ("Datasett", 26), ("Gruppe", 14), ("Størrelse", 52), ("Enhet", 18),
        ("Kilde", 62), ("Antall serier", 13), ("Første kvartal", 14),
        ("Siste kvartal", 14),
    ]
    for i, (navn, bredde) in enumerate(hode, start=1):
        c = ws.cell(1, i, navn)
        c.font = F_HODE
        c.fill = FYLL_HODE
        ws.column_dimensions[get_column_letter(i)].width = bredde

    rad = 2
    for ds in g.datasett.values():
        ikke_tom = ds.ramme.dropna(how="all")
        ws.cell(rad, 1, ds.id).font = Font(name="Consolas", size=9)
        ws.cell(rad, 2, ds.gruppe).font = F_ETIKETT
        ws.cell(rad, 3, ds.navn).font = F_ETIKETT
        ws.cell(rad, 4, ds.enhet).font = F_ETIKETT
        ws.cell(rad, 5, ds.kilde).font = F_ETIKETT
        ws.cell(rad, 6, len(ds.ramme.columns)).font = F_ETIKETT
        if not ikke_tom.empty:
            ws.cell(rad, 7, P.norsk_kvartal(ikke_tom.index[0])).font = F_ETIKETT
            ws.cell(rad, 8, P.norsk_kvartal(ikke_tom.index[-1])).font = F_ETIKETT
        rad += 1

    ws.auto_filter.ref = f"A1:H{rad - 1}"
    ws.freeze_panes = "A2"
