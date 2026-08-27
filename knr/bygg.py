"""Bygger hele datagrunnlaget: hent fra SSB, beregn avledede størrelser.

Alt regnestykke som tidligere lå som Excel-formler er samlet her, slik at
regnearket bare inneholder ferdige tall.
"""

from __future__ import annotations

import logging
import tomllib
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd

from . import perioder as P
from .ssb import Serie, SSBKlient

LOG = logging.getLogger(__name__)


@dataclass
class Datasett:
    """Én tabell med kvartalsserier: rader = perioder, kolonner = koder."""

    id: str
    gruppe: str
    navn: str
    enhet: str
    ramme: pd.DataFrame
    kilde: str = ""  # "SSB 09190 / FastePriserSesJust" eller "beregnet: qoq(...)"
    etiketter: dict[str, str] = field(default_factory=dict)
    nivaa: dict[str, int] = field(default_factory=dict)

    def kopi_med(self, **endringer) -> "Datasett":
        felt = dict(
            id=self.id,
            gruppe=self.gruppe,
            navn=self.navn,
            enhet=self.enhet,
            ramme=self.ramme,
            kilde=self.kilde,
            etiketter=self.etiketter,
            nivaa=self.nivaa,
        )
        felt.update(endringer)
        return Datasett(**felt)


@dataclass
class Grunnlag:
    """Ferdig beregnet datagrunnlag."""

    datasett: dict[str, Datasett]
    kvartaler: list[pd.Period]  # visningsvindu
    alle_kvartaler: list[pd.Period]
    siste_kvartal: pd.Period
    konfig: dict
    hentet: str
    tabellinfo: dict[str, dict]

    def __getitem__(self, nokkel: str) -> Datasett:
        return self.datasett[nokkel]

    def i_gruppe(self, gruppe: str) -> list[Datasett]:
        return [d for d in self.datasett.values() if d.gruppe == gruppe]


# ---------------------------------------------------------------------------
# Konfigurasjon
# ---------------------------------------------------------------------------


def les_konfig(sti: str | Path) -> dict:
    with open(sti, "rb") as f:
        return tomllib.load(f)


# ---------------------------------------------------------------------------
# Hovedinngang
# ---------------------------------------------------------------------------


def bygg(
    konfig: dict,
    cache_dir: str | Path = "cache",
    oppfrisk: bool = False,
) -> Grunnlag:
    kjoring = konfig["kjoring"]
    klient = SSBKlient(cache_dir, sprak=kjoring.get("sprak", "no"), oppfrisk=oppfrisk)

    siste = _finn_siste_kvartal(klient, konfig, kjoring)
    fra = kjoring["hent_fra"]
    kvartalskoder = P.kvartalsserie(fra, siste)
    LOG.info("Henter %s–%s (%d kvartaler)", fra, siste, len(kvartalskoder))

    datasett: dict[str, Datasett] = {}
    tabellinfo: dict[str, dict] = {}

    for spec in konfig["datasett"]:
        ds = _hent_datasett(klient, konfig, spec, kvartalskoder, fra, siste)
        datasett[ds.id] = ds
        if spec["tabell"] not in tabellinfo:
            meta = klient.metadata(spec["tabell"])
            tabellinfo[spec["tabell"]] = {
                "tittel": meta["title"],
                "url": f"https://www.ssb.no/statbank/table/{spec['tabell']}",
            }

    for spec in konfig.get("spesial", []):
        ds = _bygg_spesial(spec, datasett)
        datasett[ds.id] = ds

    for spec in konfig.get("avledet", []):
        ds = _bygg_avledet(spec, datasett)
        datasett[ds.id] = ds

    alle = [P.til_periode(k) for k in kvartalskoder]
    vindu = int(kjoring.get("vindu_kvartaler", 41))
    return Grunnlag(
        datasett=datasett,
        kvartaler=alle[-vindu:],
        alle_kvartaler=alle,
        siste_kvartal=alle[-1],
        konfig=konfig,
        hentet=datetime.now(timezone.utc).astimezone().strftime("%Y-%m-%d %H:%M %Z"),
        tabellinfo=tabellinfo,
    )


def _finn_siste_kvartal(klient: SSBKlient, konfig: dict, kjoring: dict) -> str:
    if kjoring.get("hent_til", "auto") != "auto":
        return kjoring["hent_til"]
    kandidater = []
    for spec in konfig["datasett"]:
        if spec.get("frekvens") == "aar":
            continue
        perioder = klient.perioder(spec["tabell"])
        kandidater.append(perioder[-1])
    # Bruk det tidligste "siste kvartal" slik at ingen tabell er ufullstendig
    return min(kandidater, key=P.til_periode)


# ---------------------------------------------------------------------------
# Henting
# ---------------------------------------------------------------------------


def _hent_datasett(
    klient: SSBKlient,
    konfig: dict,
    spec: dict,
    kvartalskoder: list[str],
    fra: str,
    til: str,
) -> Datasett:
    koder = konfig["koder"][spec["koder"]]
    aarlig = spec.get("frekvens") == "aar"

    if aarlig:
        aarskoder = P.aarsserie(fra, til)
        tilgjengelig = set(klient.perioder(spec["tabell"]))
        aarskoder = [a for a in aarskoder if a in tilgjengelig]
        serier = klient.hent_datasett(
            spec["tabell"], spec["dim"], koder, spec["innhold"], aarskoder
        )
        serier = [
            Serie(
                tabell=s.tabell,
                kode=s.kode,
                innhold=s.innhold,
                etikett=s.etikett,
                nivaa=s.nivaa,
                verdier=P.aar_til_kvartal(s.verdier),
            )
            for s in serier
        ]
    else:
        tilgjengelig = set(klient.perioder(spec["tabell"]))
        ønsket = [k for k in kvartalskoder if k in tilgjengelig]
        serier = klient.hent_datasett(
            spec["tabell"], spec["dim"], koder, spec["innhold"], ønsket
        )

    ramme = _til_ramme(serier, kvartalskoder, koder)
    kilde = f"SSB tabell {spec['tabell']} / {spec['innhold']}"
    if aarlig:
        kilde += " (årstall fordelt på kvartal etter antall dager)"
    return Datasett(
        id=spec["id"],
        gruppe=spec["gruppe"],
        navn=spec["navn"],
        enhet=spec["enhet"],
        ramme=ramme,
        kilde=kilde,
        etiketter={s.kode: s.etikett for s in serier},
        nivaa={s.kode: s.nivaa for s in serier},
    )


def _til_ramme(
    serier: list[Serie], kvartalskoder: list[str], kodeorden: list[str]
) -> pd.DataFrame:
    indeks = pd.PeriodIndex([P.til_periode(k) for k in kvartalskoder], freq="Q")
    kolonner = {}
    for s in serier:
        rad = {
            P.til_periode(k): v
            for k, v in s.verdier.items()
            if P.KVARTAL.match(k)
        }
        kolonner[s.kode] = pd.Series(rad, dtype="float64").reindex(indeks)
    ramme = pd.DataFrame(kolonner, index=indeks)
    orden = [k.lower() for k in kodeorden if k.lower() in ramme.columns]
    return ramme[orden]


# ---------------------------------------------------------------------------
# Avledninger – alt som før var Excel-formler
# ---------------------------------------------------------------------------


def qoq(r: pd.DataFrame) -> pd.DataFrame:
    """Vekst fra foregående kvartal, prosent."""
    return (r / r.shift(1) - 1) * 100


def yoy(r: pd.DataFrame) -> pd.DataFrame:
    """Vekst fra samme kvartal året før, prosent."""
    return (r / r.shift(4) - 1) * 100


def roll4(r: pd.DataFrame) -> pd.DataFrame:
    """Rullerende firekvartalers vekst: snitt(t-3..t) mot snitt(t-7..t-4)."""
    snitt = r.rolling(4).mean()
    return (snitt / snitt.shift(4) - 1) * 100


def diff1(r: pd.DataFrame) -> pd.DataFrame:
    """Endring i nivå fra foregående kvartal."""
    return r - r.shift(1)


def aggregat(r: pd.DataFrame, basis: str, trekk_fra: list[str]) -> pd.Series:
    """Delaggregat: basis minus en liste næringer.

    Brukes til å bygge BNP Fastlands-Norge utenom valgte næringer, jf.
    docs/produksjonssiden.md. I løpende priser er dette en eksakt identitet. I
    kjedede faste priser er aggregatene kjedet hver for seg, så subtraksjonen er
    eksakt i referanseåret og drifter bakover i tid. For vekstrater er utslaget
    lite: metoden gjenskaper SSBs egen serie for Fastlands-Norge utenom
    offentlig forvaltning med under 0,11 prosentpoengs avvik.
    """
    manglende = [k for k in [basis, *trekk_fra] if k not in r.columns]
    if manglende:
        raise KeyError(f"Kodene {manglende} finnes ikke i datasettet")
    return r[basis] - r[trekk_fra].sum(axis=1, min_count=len(trekk_fra))


def vekst_uten_bidrag(
    r: pd.DataFrame, basis: str, holdt_utenfor: list[str]
) -> pd.Series:
    """Veksten i basis som om de utvalgte næringene hadde vært uendret.

        vekst_t - sum over de utvalgte av (x_t - x_{t-1}) / basis_{t-1} * 100

    Til forskjell fra aggregat() reskaleres ikke veksten opp til restaggregatets
    størrelse. Målet svarer på «hva hadde veksten vært uten utslaget fra disse
    næringene», og er derfor direkte sammenlignbart med den publiserte veksten.
    """
    manglende = [k for k in [basis, *holdt_utenfor] if k not in r.columns]
    if manglende:
        raise KeyError(f"Kodene {manglende} finnes ikke i datasettet")
    vekst = (r[basis] / r[basis].shift(1) - 1) * 100
    bidrag = (
        r[holdt_utenfor]
        .diff(1)
        .sum(axis=1, min_count=len(holdt_utenfor))
        .div(r[basis].shift(1))
        * 100
    )
    return vekst - bidrag


def deflator(lopende: pd.DataFrame, faste: pd.DataFrame) -> pd.DataFrame:
    """Implisitt prisdeflator, løpende/faste x 100."""
    return (lopende / faste) * 100


def deflator_yoy(lopende: pd.DataFrame, faste: pd.DataFrame) -> pd.DataFrame:
    """Prisvekst fra samme kvartal året før.

    Samme uttrykk som i det gamle arket:
        ((verdi_t/verdi_{t-4}) / (volum_t/volum_{t-4}) - 1) * 100
    """
    verdivekst = lopende / lopende.shift(4)
    volumvekst = faste / faste.shift(4)
    return (verdivekst / volumvekst - 1) * 100


def andel(r: pd.DataFrame, nevner: str) -> pd.DataFrame:
    """Andel av en aggregatserie i samme datasett, prosent."""
    if nevner not in r.columns:
        raise KeyError(f"Nevneren {nevner!r} finnes ikke i datasettet")
    return r.div(r[nevner], axis=0) * 100


def vekstbidrag(nivaa: pd.DataFrame, nevner: str) -> pd.DataFrame:
    """Vekstbidrag i prosentpoeng, regnet direkte fra nivåtallene.

        bidrag_t = (x_t - x_{t-1}) / A_{t-1} * 100

    For serier med positive nivåer er dette det samme som
    vekt_{t-1} x volumvekst_t / 100, men uttrykket over gjelder også for
    lagerendring og andre poster som kan være negative eller krysse null. Der
    er vekst i prosent udefinert, og det gamle arket måtte derfor ha en egen
    «Bidrag fra lager»-rad. Summen av bidragene svarer til aggregatets vekst.
    """
    if nevner not in nivaa.columns:
        raise KeyError(f"Nevneren {nevner!r} finnes ikke i datasettet")
    aggregat = nivaa[nevner]
    return nivaa.diff(1).div(aggregat.shift(1), axis=0) * 100


def ratio(teller: pd.DataFrame, nevner: pd.DataFrame) -> pd.DataFrame:
    felles = teller.columns.intersection(nevner.columns)
    return teller[felles] / nevner[felles]


_EN_KILDE = {"qoq": qoq, "yoy": yoy, "roll4": roll4, "diff": diff1}
_TO_KILDER = {
    "deflator": deflator,
    "deflator_yoy": deflator_yoy,
    "ratio": ratio,
}
# Operasjoner som tar ett datasett pluss en nevnerkode
_MED_NEVNER = {"andel": andel, "vekstbidrag": vekstbidrag}
# Operasjoner som bygger én serie av en basiskode og en liste næringer
_MED_UTVALG = {"aggregat": aggregat, "vekst_uten_bidrag": vekst_uten_bidrag}


def _bygg_avledet(spec: dict, datasett: dict[str, Datasett]) -> Datasett:
    op = spec["op"]
    kilde = spec["kilde"]

    if op in _MED_UTVALG:
        kd = datasett[kilde]
        utvalg = [k.lower() for k in spec["naeringer"]]
        basis = spec["basis"].lower()
        serie = _MED_UTVALG[op](kd.ramme, basis, utvalg)
        etiketter_utvalg = ", ".join(kd.etiketter.get(k, k) for k in utvalg)
        return Datasett(
            id=spec["id"],
            gruppe=spec["gruppe"],
            navn=spec["navn"],
            enhet=spec["enhet"],
            ramme=pd.DataFrame({spec["id"]: serie}),
            kilde=(
                f"beregnet: {op} fra {kilde}, basis {basis}, "
                f"næringer holdt utenfor: {etiketter_utvalg}"
            ),
            etiketter={spec["id"]: spec["navn"]},
            nivaa={spec["id"]: 0},
        )

    if op in _EN_KILDE:
        kd = datasett[kilde]
        ramme = _EN_KILDE[op](kd.ramme)
        kildetekst = f"beregnet: {op}({kilde})"
        etiketter, nivaa = kd.etiketter, kd.nivaa
    elif op in _MED_NEVNER:
        kd = datasett[kilde]
        ramme = _MED_NEVNER[op](kd.ramme, spec["nevner"].lower())
        kildetekst = f"beregnet: {op} med {spec['nevner']} som nevner, fra {kilde}"
        etiketter, nivaa = kd.etiketter, kd.nivaa
    elif op in _TO_KILDER:
        a, b = datasett[kilde[0]], datasett[kilde[1]]
        ramme = _TO_KILDER[op](a.ramme, b.ramme)
        kildetekst = f"beregnet: {op}({kilde[0]}, {kilde[1]})"
        etiketter, nivaa = a.etiketter, a.nivaa
    else:
        raise ValueError(f"Ukjent operasjon {op!r} for {spec['id']}")

    return Datasett(
        id=spec["id"],
        gruppe=spec["gruppe"],
        navn=spec["navn"],
        enhet=spec["enhet"],
        ramme=ramme,
        kilde=kildetekst,
        etiketter=dict(etiketter),
        nivaa=dict(nivaa),
    )


def _bygg_spesial(spec: dict, datasett: dict[str, Datasett]) -> Datasett:
    """Serie satt sammen av ledd fra flere datasett (+/-)."""
    sum_serie: pd.Series | None = None
    beskrivelse = []
    for fortegn, ds_id, kode in spec["ledd"]:
        ds = datasett[ds_id]
        kode = kode.lower()
        if kode not in ds.ramme.columns:
            raise KeyError(f"{spec['id']}: {kode} finnes ikke i {ds_id}")
        ledd = ds.ramme[kode] if fortegn == "+" else -ds.ramme[kode]
        sum_serie = ledd.copy() if sum_serie is None else sum_serie.add(ledd)
        beskrivelse.append(f"{fortegn}{ds_id}:{kode}")

    ramme = pd.DataFrame({spec["id"]: sum_serie})
    return Datasett(
        id=spec["id"],
        gruppe="spesial",
        navn=spec["navn"],
        enhet=spec["enhet"],
        ramme=ramme,
        kilde="beregnet: " + " ".join(beskrivelse),
        etiketter={spec["id"]: spec["navn"]},
        nivaa={spec["id"]: 0},
    )


# ---------------------------------------------------------------------------
# Lang (tidy) tabell
# ---------------------------------------------------------------------------


def lang_tabell(g: Grunnlag, bare_vindu: bool = True) -> pd.DataFrame:
    """Alle serier i langt format – utgangspunkt for pivottabeller."""
    kvartaler = g.kvartaler if bare_vindu else g.alle_kvartaler
    rader = []
    for ds in g.datasett.values():
        ramme = ds.ramme.reindex(pd.PeriodIndex(kvartaler, freq="Q"))
        for kode in ramme.columns:
            etikett = ds.etiketter.get(kode, kode)
            nivaa = ds.nivaa.get(kode, 0)
            for periode, verdi in ramme[kode].items():
                if pd.isna(verdi):
                    continue
                rader.append(
                    (
                        ds.gruppe,
                        ds.id,
                        ds.navn,
                        kode,
                        etikett,
                        nivaa,
                        ds.enhet,
                        P.norsk_kvartal(periode),
                        periode.year,
                        periode.quarter,
                        float(verdi),
                    )
                )
    return pd.DataFrame(
        rader,
        columns=[
            "gruppe",
            "datasett",
            "størrelse",
            "kode",
            "serie",
            "nivå",
            "enhet",
            "kvartal",
            "år",
            "kv",
            "verdi",
        ],
    )
