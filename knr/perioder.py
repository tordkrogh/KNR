"""Hjelpefunksjoner for kvartals- og årsperioder."""

from __future__ import annotations

import calendar
import re

import pandas as pd

KVARTAL = re.compile(r"^(\d{4})K([1-4])$")


def til_periode(kode: str) -> pd.Period:
    """'2026K2' -> Period('2026Q2', 'Q')."""
    m = KVARTAL.match(kode)
    if not m:
        raise ValueError(f"Ugyldig kvartalskode: {kode!r}")
    return pd.Period(f"{m.group(1)}Q{m.group(2)}", freq="Q")


def til_ssb(periode: pd.Period) -> str:
    """Period('2026Q2') -> '2026K2'."""
    return f"{periode.year}K{periode.quarter}"


def kvartalsserie(fra: str, til: str) -> list[str]:
    """Alle SSB-kvartalskoder fra og til, inklusive."""
    p0, p1 = til_periode(fra), til_periode(til)
    if p1 < p0:
        raise ValueError(f"{til} er før {fra}")
    return [til_ssb(p) for p in pd.period_range(p0, p1, freq="Q")]


def aarsserie(fra: str, til: str) -> list[str]:
    """Årskodene som dekker kvartalsintervallet."""
    return [str(a) for a in range(til_periode(fra).year, til_periode(til).year + 1)]


def dager_i_kvartal(aar: int, kvartal: int) -> int:
    maaneder = range(3 * (kvartal - 1) + 1, 3 * kvartal + 1)
    return sum(calendar.monthrange(aar, m)[1] for m in maaneder)


def dager_i_aar(aar: int) -> int:
    return 366 if calendar.isleap(aar) else 365


def aar_til_kvartal(aarsverdier: dict[str, float | None]) -> dict[str, float | None]:
    """Fordel årstall på kvartaler etter antall dager.

    Dette er samme metode som FAME-serien DRI.*.VR bygget på: årsverdien
    fordeles med en konstant dagsrate gjennom året, slik at summen av de fire
    kvartalene er lik årstallet.
    """
    ut: dict[str, float | None] = {}
    for aarstekst, verdi in aarsverdier.items():
        aar = int(aarstekst)
        if verdi is None:
            for k in range(1, 5):
                ut[f"{aar}K{k}"] = None
            continue
        rate = verdi / dager_i_aar(aar)
        for k in range(1, 5):
            ut[f"{aar}K{k}"] = rate * dager_i_kvartal(aar, k)
    return ut


def norsk_kvartal(periode: pd.Period) -> str:
    """Period('2026Q2') -> '2. kv. 2026'."""
    return f"{periode.quarter}. kv. {periode.year}"
