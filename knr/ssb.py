"""Klient mot SSBs åpne statistikkbank-API (PxWebApi v0).

Erstatter FAMEData()-kallene i det gamle regnearket. Alle svar mellomlagres på
disk slik at gjentatte kjøringer er raske og kan gjøres uten nettverk.
"""

from __future__ import annotations

import hashlib
import json
import logging
import time
import urllib.error
import urllib.request
from dataclasses import dataclass
from pathlib import Path

LOG = logging.getLogger(__name__)

BASE = "https://data.ssb.no/api/v0/{sprak}/table/{tabell}"
TIMEOUT = 120
FORSOK = 4


class SSBFeil(RuntimeError):
    """Feil i kommunikasjon med SSB-API-et."""


@dataclass(frozen=True)
class Serie:
    """En hentet tidsserie.

    verdier er ordnet slik at nøkkelen er periodekoden SSB bruker
    ("2026K2" for kvartal, "2025" for år).
    """

    tabell: str
    kode: str
    innhold: str
    etikett: str
    nivaa: int
    verdier: dict[str, float | None]


class SSBKlient:
    def __init__(self, cache_dir: Path, sprak: str = "no", oppfrisk: bool = False):
        self.cache_dir = Path(cache_dir)
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        self.sprak = sprak
        self.oppfrisk = oppfrisk

    # -- lavnivå ----------------------------------------------------------

    def _cachefil(self, tabell: str, nokkel: str) -> Path:
        sha = hashlib.sha256(nokkel.encode("utf-8")).hexdigest()[:16]
        return self.cache_dir / f"{tabell}_{sha}.json"

    def _hent(self, url: str, data: bytes | None, cachefil: Path) -> dict:
        if cachefil.exists() and not self.oppfrisk:
            LOG.debug("cache: %s", cachefil.name)
            return json.loads(cachefil.read_text("utf-8"))

        hodet = {"Content-Type": "application/json", "Accept": "application/json"}
        siste: Exception | None = None
        for forsok in range(FORSOK):
            try:
                req = urllib.request.Request(url, data=data, headers=hodet)
                with urllib.request.urlopen(req, timeout=TIMEOUT) as svar:
                    rå = svar.read().decode("utf-8")
                break
            except (urllib.error.URLError, TimeoutError, OSError) as exc:  # nettverk
                siste = exc
                pause = 2 ** (forsok + 1)
                LOG.warning("SSB-kall feilet (%s), nytt forsøk om %ss", exc, pause)
                time.sleep(pause)
        else:
            raise SSBFeil(f"Fikk ikke svar fra SSB etter {FORSOK} forsøk: {siste}")

        cachefil.write_text(rå, "utf-8")
        return json.loads(rå)

    # -- metadata ---------------------------------------------------------

    def metadata(self, tabell: str) -> dict:
        url = BASE.format(sprak=self.sprak, tabell=tabell)
        return self._hent(url, None, self._cachefil(tabell, f"meta:{self.sprak}"))

    def perioder(self, tabell: str, dim: str = "Tid") -> list[str]:
        meta = self.metadata(tabell)
        for var in meta["variables"]:
            if var["code"] == dim:
                return list(var["values"])
        raise SSBFeil(f"Tabell {tabell} har ingen variabel {dim!r}")

    def etiketter(self, tabell: str, dim: str) -> dict[str, str]:
        """kode (lowercase) -> valueText fra SSB-metadata."""
        meta = self.metadata(tabell)
        for var in meta["variables"]:
            if var["code"] == dim:
                return {
                    k.lower(): t for k, t in zip(var["values"], var["valueTexts"])
                }
        raise SSBFeil(f"Tabell {tabell} har ingen variabel {dim!r}")

    # -- data -------------------------------------------------------------

    def hent_datasett(
        self,
        tabell: str,
        dim: str,
        koder: list[str],
        innhold: str,
        perioder: list[str],
    ) -> list[Serie]:
        """Hent én ContentsCode for flere klassifikasjonskoder."""
        faktiske = self._normaliser_koder(tabell, dim, koder)
        spørring = {
            "query": [
                {"code": dim, "selection": {"filter": "item", "values": faktiske}},
                {
                    "code": "ContentsCode",
                    "selection": {"filter": "item", "values": [innhold]},
                },
                {"code": "Tid", "selection": {"filter": "item", "values": perioder}},
            ],
            "response": {"format": "json-stat2"},
        }
        nokkel = json.dumps(spørring, sort_keys=True, ensure_ascii=False)
        url = BASE.format(sprak=self.sprak, tabell=tabell)
        svar = self._hent(url, nokkel.encode("utf-8"), self._cachefil(tabell, nokkel))
        return self._pakk_ut(svar, tabell, dim, innhold, faktiske)

    def _normaliser_koder(self, tabell: str, dim: str, koder: list[str]) -> list[str]:
        """SSB er case-sensitiv i spørringer. Map til tabellens egen skrivemåte."""
        meta = self.metadata(tabell)
        meta_koder: dict[str, str] = {}
        for var in meta["variables"]:
            if var["code"] == dim:
                meta_koder = {v.lower(): v for v in var["values"]}
                break
        if not meta_koder:
            raise SSBFeil(f"Tabell {tabell} har ingen variabel {dim!r}")
        ut, mangler = [], []
        for k in koder:
            if k.lower() in meta_koder:
                ut.append(meta_koder[k.lower()])
            else:
                mangler.append(k)
        if mangler:
            raise SSBFeil(f"Tabell {tabell} mangler kodene {mangler} i {dim}")
        return ut

    @staticmethod
    def _pakk_ut(
        svar: dict, tabell: str, dim: str, innhold: str, koder: list[str]
    ) -> list[Serie]:
        dims = svar["id"]
        størrelser = dict(zip(dims, svar["size"]))
        idx = {d: i for i, d in enumerate(dims)}

        kode_dim = svar["dimension"][dim]["category"]
        kode_idx = kode_dim["index"]
        kode_etikett = kode_dim.get("label", {})
        tid_idx = svar["dimension"]["Tid"]["category"]["index"]
        tid_sortert = sorted(tid_idx, key=lambda k: tid_idx[k])

        # json-stat2 kan levere value som liste eller som sparse dict
        rå = svar["value"]
        if isinstance(rå, dict):
            verdiliste: list[float | None] = [None] * (
                _produkt(svar["size"])
            )
            for k, v in rå.items():
                verdiliste[int(k)] = v
        else:
            verdiliste = list(rå)

        steg = _stegvektor(svar["size"])

        serier: list[Serie] = []
        for kode in koder:
            k_pos = kode_idx[kode]
            verdier: dict[str, float | None] = {}
            for periode in tid_sortert:
                pos = 0
                for d in dims:
                    if d == dim:
                        p = k_pos
                    elif d == "Tid":
                        p = tid_idx[periode]
                    else:  # ContentsCode og evt. andre – bare én valgt verdi
                        p = 0
                    pos += p * steg[idx[d]]
                verdier[periode] = verdiliste[pos]
            etikett_rå = kode_etikett.get(kode, kode)
            nivaa, etikett = del_nivaa(etikett_rå)
            serier.append(
                Serie(
                    tabell=tabell,
                    kode=kode.lower(),
                    innhold=innhold,
                    etikett=etikett,
                    nivaa=nivaa,
                    verdier=verdier,
                )
            )
        _ = størrelser
        return serier


def _produkt(størrelser: list[int]) -> int:
    ut = 1
    for s in størrelser:
        ut *= s
    return ut


def _stegvektor(størrelser: list[int]) -> list[int]:
    """Row-major steglengder, slik json-stat2 indekserer."""
    steg = [1] * len(størrelser)
    for i in range(len(størrelser) - 2, -1, -1):
        steg[i] = steg[i + 1] * størrelser[i + 1]
    return steg


def del_nivaa(etikett: str) -> tuple[int, str]:
    """SSB markerer hierarki med '¬'. Skill ut nivå og ren etikett."""
    tekst = etikett.strip()
    nivaa = 0
    while tekst.startswith("¬"):
        nivaa += 1
        tekst = tekst[1:].strip()
    return nivaa, tekst
