"""Kommandolinje for KNR-regnearket.

    python -m knr.cli build                 # bygg regnearket (bruker cache)
    python -m knr.cli build --oppfrisk      # hent ferske tall fra SSB
    python -m knr.cli csv                   # skriv langt format til CSV
    python -m knr.cli vis bnpb.nr23_9fn     # skriv en serie til terminalen
"""

from __future__ import annotations

import argparse
import logging
import sys
from pathlib import Path

import pandas as pd

from . import bygg as B
from . import perioder as P
from . import regneark

STANDARD_KONFIG = Path("config/knr.toml")
STANDARD_UT = Path("output")


def _felles(p: argparse.ArgumentParser) -> None:
    p.add_argument("--konfig", type=Path, default=STANDARD_KONFIG)
    p.add_argument("--cache", type=Path, default=Path("cache"))
    p.add_argument(
        "--oppfrisk",
        action="store_true",
        help="hopp over mellomlagrede SSB-svar og hent på nytt",
    )
    p.add_argument("-v", "--verbose", action="store_true")


def hovedfunksjon(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="knr", description=__doc__)
    under = ap.add_subparsers(dest="kommando", required=True)

    p_build = under.add_parser("build", help="bygg Excel-filen")
    _felles(p_build)
    p_build.add_argument("--ut", type=Path, default=None, help="sti til .xlsx")

    p_csv = under.add_parser("csv", help="skriv langt format til CSV")
    _felles(p_csv)
    p_csv.add_argument("--ut", type=Path, default=STANDARD_UT / "knr_lang.csv")
    p_csv.add_argument(
        "--full-historikk",
        action="store_true",
        help="ta med hele den hentede historikken, ikke bare visningsvinduet",
    )

    p_vis = under.add_parser("vis", help="skriv en serie til terminalen")
    _felles(p_vis)
    p_vis.add_argument("kode")
    p_vis.add_argument("--datasett", default="makro_fast_sa")
    p_vis.add_argument("--n", type=int, default=12)

    args = ap.parse_args(argv)
    logging.basicConfig(
        level=logging.DEBUG if args.verbose else logging.INFO,
        format="%(levelname)-7s %(message)s",
    )

    konfig = B.les_konfig(args.konfig)
    g = B.bygg(konfig, cache_dir=args.cache, oppfrisk=args.oppfrisk)

    if args.kommando == "build":
        ut = args.ut or (
            STANDARD_UT / f"KNR_{g.siste_kvartal.quarter}kvartal_"
            f"{g.siste_kvartal.year}.xlsx"
        )
        regneark.skriv(g, ut)
        print(f"Skrev {ut}")
        return 0

    if args.kommando == "csv":
        tab = B.lang_tabell(g, bare_vindu=not args.full_historikk)
        args.ut.parent.mkdir(parents=True, exist_ok=True)
        tab.to_csv(args.ut, index=False, sep=";", decimal=",", encoding="utf-8-sig")
        print(f"Skrev {args.ut} ({len(tab):,} rader)")
        return 0

    if args.kommando == "vis":
        ds = g.datasett.get(args.datasett)
        if ds is None:
            print(f"Ukjent datasett: {args.datasett}", file=sys.stderr)
            print("Tilgjengelig:", ", ".join(sorted(g.datasett)), file=sys.stderr)
            return 1
        kode = args.kode.lower()
        if kode not in ds.ramme.columns:
            print(f"Ukjent kode: {kode}", file=sys.stderr)
            return 1
        serie = ds.ramme[kode].dropna().tail(args.n)
        print(f"{ds.navn} – {ds.etiketter.get(kode, kode)} ({ds.enhet})")
        for periode, verdi in serie.items():
            print(f"  {P.norsk_kvartal(periode):>14}  {verdi:>14,.2f}")
        _ = pd
        return 0

    return 1


if __name__ == "__main__":
    raise SystemExit(hovedfunksjon())
