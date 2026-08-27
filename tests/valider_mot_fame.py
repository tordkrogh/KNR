"""Sammenlign SSB-hentede tall med tallene som ligger i det gamle FAME-arket.

Kjør:
    python -m tests.valider_mot_fame [sti/til/gammelt_ark.xlsx]

Skriver en tabell med maksimalt relativt avvik per blokk. Hensikten er å
dokumentere at overgangen fra FAME til SSBs åpne API ikke endrer tallene.
"""

from __future__ import annotations

import sys
from pathlib import Path

import openpyxl
import pandas as pd

from knr import bygg
from knr import perioder as P

GAMMEL = Path("data/KNR_2kvartal_2026.xlsx")

# (ark, første datarad, siste datarad, radetikett-kolonne for kode, datasett-id)
# Kodene i det gamle arket ligger enten i FAME Persistence2 (Hoved/Bruttopr/
# Driftsresultat) eller i kolonne B (Sysselsetting/Timeverk/Bruttoinv).
FAME_BLOKKER = [
    ("Hoved_VL.S", 6, 55, "persistence", "makro_fast_sa", 4, "makro"),
    ("Hoved_VL.U", 7, 56, "persistence", "makro_fast_u", 5, "makro"),
    ("Hoved_VR.U", 7, 56, "persistence", "makro_lopende_u", 5, "makro"),
    ("Bruttopr_VL.S", 6, 53, "persistence", "bnpb_fast_sa", 4, "naering"),
    ("Bruttopr_VL.U", 6, 53, "persistence", "bnpb_fast_u", 4, "naering"),
    ("Bruttopro_VR.U", 6, 53, "persistence", "bnpb_lopende_u", 4, "naering"),
    ("Driftsresultat", 6, 51, "persistence", "driftsresultat_aar", 4, "naering"),
    ("Sysselsetting_SA", 10, 60, "kolonne_b", "sysselsatte_sa", 8, "naering"),
    ("Sysselsetting_U", 10, 60, "kolonne_b", "sysselsatte_u", 8, "naering"),
    ("Utførte timeverk", 10, 60, "kolonne_b", "timeverk_sa", 8, "naering"),
    ("Bruttoinv_VL.SA", 10, 60, "kolonne_b", "bruttoinv_fast_sa", 8, "naering"),
]


def les_persistence(wb) -> dict[tuple[str, int], str]:
    import re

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


def kode_fra_fame(fame: str, dimensjon: str) -> str:
    """Oversett FAME-navn til SSB-kode.

    makro-blokker: 'KOH.NRPRIV.VL.S'      -> 'koh.nrpriv'
    næringsblokker: 'BNPB.PUB2X01_02.VL.S' -> 'pub2x01_02'
    """
    deler = fame.lower().split(".")
    if dimensjon == "naering":
        return deler[1]
    return ".".join(deler[:2])


def hent_gamle_verdier(ws, rad: int, hoderad: int) -> dict[pd.Period, float]:
    ut = {}
    for kol in range(3, ws.max_column + 1):
        dato = ws.cell(hoderad, kol).value
        verdi = ws.cell(rad, kol).value
        if dato is None or not hasattr(dato, "year"):
            continue
        if not isinstance(verdi, (int, float)):
            continue
        p = pd.Period(f"{dato.year}Q{(dato.month - 1) // 3 + 1}", freq="Q")
        ut[p] = float(verdi)
    return ut


def main() -> int:
    gammel = Path(sys.argv[1]) if len(sys.argv) > 1 else GAMMEL
    if not gammel.exists():
        print(f"Finner ikke {gammel}")
        return 1

    wb = openpyxl.load_workbook(gammel, data_only=True)
    wbf = openpyxl.load_workbook(gammel, data_only=False)
    pers = les_persistence(wbf)

    konfig = bygg.les_konfig("config/knr.toml")
    g = bygg.bygg(konfig, cache_dir="cache")

    rader = []
    for ark, r0, r1, kodekilde, ds_id, hoderad, dimensjon in FAME_BLOKKER:
        ws = wb[ark]
        wsf = wbf[ark]
        ds = g[ds_id]
        n_ok = n_avvik = n_mangler = 0
        maks_avvik = 0.0
        verste = ""
        for rad in range(r0, r1 + 1):
            if kodekilde == "persistence":
                fame = pers.get((ark, rad))
                if not fame:
                    continue
                kode = kode_fra_fame(fame, dimensjon)
            else:
                b = wsf.cell(rad, 2).value
                if not isinstance(b, str) or not b.strip():
                    continue
                kode = b.strip().lower()

            if kode not in ds.ramme.columns:
                n_mangler += 1
                continue

            gamle = hent_gamle_verdier(ws, rad, hoderad)
            nye = ds.ramme[kode]
            for p, gv in gamle.items():
                if p not in nye.index or pd.isna(nye[p]):
                    continue
                nv = float(nye[p])
                skala = max(abs(gv), abs(nv), 1.0)
                rel = abs(nv - gv) / skala
                if rel <= 1e-6:
                    n_ok += 1
                else:
                    n_avvik += 1
                    if rel > maks_avvik:
                        maks_avvik = rel
                        verste = f"{kode} {p} gammel={gv:,.1f} ny={nv:,.1f}"
        rader.append(
            {
                "ark": ark,
                "datasett": ds_id,
                "like": n_ok,
                "avvik": n_avvik,
                "kode mangler": n_mangler,
                "maks rel. avvik": maks_avvik,
                "verste": verste,
            }
        )

    tab = pd.DataFrame(rader)
    with pd.option_context("display.width", 200, "display.max_colwidth", 60):
        print(tab.to_string(index=False))
    totalt_avvik = int(tab["avvik"].sum())
    print(f"\nTotalt sammenlignet: {int(tab['like'].sum()) + totalt_avvik} celler, "
          f"{totalt_avvik} med avvik > 1e-6 relativt.")
    _ = P
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
