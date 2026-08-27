"""Lager docs/kildekart.md: hver FAME-serie i det gamle arket mot SSB-kilden.

Kjør:
    python -m tools.lag_kildekart
"""

from __future__ import annotations

import re
from pathlib import Path

import openpyxl

from knr import bygg

GAMMEL = Path("data/KNR_2kvartal_2026.xlsx")
UT = Path("docs/kildekart.md")

# ark i det gamle arket -> datasett-id her
ARK_TIL_DATASETT = {
    "Hoved_VL.S": "makro_fast_sa",
    "Hoved_VL.U": "makro_fast_u",
    "Hoved_VR.U": "makro_lopende_u",
    "Bruttopr_VL.S": "bnpb_fast_sa",
    "Bruttopr_VL.U": "bnpb_fast_u",
    "Bruttopro_VR.U": "bnpb_lopende_u",
    "Driftsresultat": "driftsresultat_aar",
    "Sysselsetting_SA": "sysselsatte_sa",
    "Sysselsetting_U": "sysselsatte_u",
    "Utførte timeverk": "timeverk_sa",
    "Bruttoinv_VL.SA": "bruttoinv_fast_sa",
}

# de avledede arkene i det gamle arket
AVLEDEDE_ARK = {
    "Volumvekst_hoved": ("makro_volumvekst", "(x_t/x_{t-1}-1)×100 på faste priser SA"),
    "Prisvekst_hoved": ("makro_prisvekst", "implisitt deflator, firekvartalsendring"),
    "Vekter_EFNULAGER": ("makro_vekter_efn", "andel av makrok.nrefn"),
    "Vekstbidrag_EFNULAGER": ("makro_bidrag_efn", "Δx_t/makrok.nrefn_{t-1}×100"),
    "Vekter_SANV": ("makro_vekter_sanv", "andel av makrok.nrsanv"),
    "Vekstbidrag_SANV": ("makro_bidrag_sanv", "Δx_t/makrok.nrsanv_{t-1}×100"),
    "Volumvekst_brutto_S": ("bnpb_volumvekst", "(x_t/x_{t-1}-1)×100"),
    "Vekter_brutto": ("bnpb_vekter", "andel av nr23_6fn, løpende priser"),
    "Vekstbidrag_brutto": ("bnpb_vekstbidrag", "Δx_t/nr23_6fn_{t-1}×100"),
    "Sysselsetting_vekst": ("sysselsatte_vekst", "(x_t/x_{t-1}-1)×100"),
    "Sysselsetting_endring": ("sysselsatte_endring", "x_t - x_{t-1}"),
    "Bruttoinv_volumvekst": ("bruttoinv_volumvekst", "(x_t/x_{t-1}-1)×100"),
    "Forløp": ("—", "intern KVARTS-kjøring, ikke i SSBs åpne data"),
}


def _etikett(verdi) -> str:
    """SSB og det gamle arket markerer hierarki med ¬. Vis det som innrykk."""
    tekst = str(verdi or "").strip()
    nivaa = 0
    while tekst.startswith("¬"):
        nivaa += 1
        tekst = tekst[1:].strip()
    return ("&nbsp;" * 4 * nivaa) + tekst


def les_persistence(wb) -> dict[tuple[str, int], str]:
    ut = {}
    ws = wb["FAME Persistence2"]
    for rad in ws.iter_rows(min_row=2, max_row=ws.max_row):
        ark, celle, serie = rad[0].value, rad[1].value, rad[3].value
        if not ark or not isinstance(celle, str) or not isinstance(serie, str):
            continue
        m = re.match(r"^\$[A-Z]+\$(\d+)$", celle)
        if m:
            ut[(ark, int(m.group(1)))] = serie.strip().strip("()")
    return ut


def main() -> int:
    wb = openpyxl.load_workbook(GAMMEL, data_only=False)
    pers = les_persistence(wb)
    konfig = bygg.les_konfig("config/knr.toml")
    ds_spec = {d["id"]: d for d in konfig["datasett"]}

    linjer = [
        "# Kildekart: FAME-serier mot SSBs statistikkbank",
        "",
        "Generert av `python -m tools.lag_kildekart` fra "
        "`data/KNR_2kvartal_2026.xlsx` og `config/knr.toml`.",
        "",
        "Seriekodene er de samme i FAME og hos SSB. Det som skiller er "
        "endelsen, som velger `ContentsCode` i SSB-tabellen.",
        "",
        "## Datauttrekk",
        "",
    ]

    for ark, ds_id in ARK_TIL_DATASETT.items():
        spec = ds_spec[ds_id]
        ws = wb[ark]
        linjer += [
            f"### {ark} → {ds_id}",
            "",
            f"SSB tabell **{spec['tabell']}**, variabel `{spec['dim']}`, "
            f"statistikkvariabel `{spec['innhold']}` ({spec['enhet']}).",
            "",
            "| Rad | Etikett i gammelt ark | FAME-serie | SSB-kode |",
            "| ---: | --- | --- | --- |",
        ]
        naering = spec["koder"] != "makro"
        rader = sorted(r for (a, r) in pers if a == ark)
        if rader:
            for r in rader:
                fame = pers[(ark, r)]
                if not re.match(r"^[A-Za-z]+\.[A-Za-z0-9_]+\.(VL|VR)", fame):
                    continue
                deler = fame.lower().split(".")
                kode = deler[1] if naering else ".".join(deler[:2])
                linjer.append(
                    f"| {r} | {_etikett(ws.cell(r, 1).value)} | `{fame}` | "
                    f"`{kode}` |"
                )
        else:
            # Sysselsetting, timeverk og investering bygget serienavnet i arket
            # fra prefiks i B5, næringskode i kolonne B og endelse i B2.
            prefiks = str(ws.cell(5, 2).value or "").strip("( ")
            endelse = str(ws.cell(2, 2).value or "").strip()
            linjer[-2:-2] = [
                f"Serienavnet ble bygget i arket som "
                f"`{prefiks}` + næringskode + `{endelse}`.",
                "",
            ]
            for r in range(10, ws.max_row + 1):
                kode = ws.cell(r, 2).value
                if not isinstance(kode, str) or not kode.strip():
                    continue
                fame = f"{prefiks}{kode}{endelse}"
                linjer.append(
                    f"| {r} | {_etikett(ws.cell(r, 1).value)} | `{fame}` | "
                    f"`{kode.lower()}` |"
                )
        linjer.append("")

    linjer += [
        "## Beregnede ark",
        "",
        "Disse arkene hentet ingen data. De regnet på arkene over, og "
        "beregningene er flyttet til `knr/bygg.py`.",
        "",
        "| Ark i gammelt ark | Datasett her | Uttrykk |",
        "| --- | --- | --- |",
    ]
    for ark, (ds_id, uttrykk) in AVLEDEDE_ARK.items():
        linjer.append(f"| {ark} | `{ds_id}` | {uttrykk} |")
    linjer.append("")

    linjer += [
        "## Nye datasett",
        "",
        "Hentet fra samme SSB-tabeller, men uten motstykke i det gamle arket.",
        "",
        "| Datasett | Kilde | Innhold |",
        "| --- | --- | --- |",
    ]
    dekket = set(ARK_TIL_DATASETT.values())
    for d in konfig["datasett"]:
        if d["id"] in dekket:
            continue
        linjer.append(
            f"| `{d['id']}` | tabell {d['tabell']} / `{d['innhold']}` | "
            f"{d['navn']} |"
        )
    linjer.append("")

    UT.parent.mkdir(parents=True, exist_ok=True)
    UT.write_text("\n".join(linjer), "utf-8")
    print(f"Skrev {UT} ({len(linjer)} linjer)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
