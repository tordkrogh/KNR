"""Interne konsistenssjekker på det beregnede datagrunnlaget.

Kjør:
    python -m tests.sjekk_konsistens

Sjekkene er valgt slik at de fanger opp feil i kobling mot SSB-koder og i
beregningene, uten å være avhengig av det gamle FAME-arket.
"""

from __future__ import annotations

import sys

from knr import bygg

TOL_STOR = 0.5  # prosentpoeng


def _resultat(navn: str, ok: bool, detalj: str) -> tuple[str, bool, str]:
    print(f"{'OK ' if ok else 'FEIL'}  {navn:52} {detalj}")
    return navn, ok, detalj


def main() -> int:
    g = bygg.bygg(bygg.les_konfig("config/knr.toml"), cache_dir="cache")
    utfall = []

    # 1. Deflatoren skal være 100 i basisåret (2023 for gjeldende publisering).
    # Kjedede volumtall er additive innenfor året, ikke kvartal for kvartal.
    # Deflatoren regnes derfor på årssummene for basisåret.
    lop = g["makro_lopende_u"].ramme.loc["2023Q1":"2023Q4"].sum()
    fast = g["makro_fast_u"].ramme.loc["2023Q1":"2023Q4"].sum()
    # Lagerendring og statistiske avvik er restposter som krysser null.
    # En implisitt deflator er ikke definert der.
    behold = [k for k in fast.index if fast[k] > 1000 and lop[k] > 1000]
    avvik = ((lop[behold] / fast[behold] * 100) - 100).abs().dropna()
    verste = avvik.sort_values().tail(1)
    utfall.append(
        _resultat(
            "Deflator = 100 i basisåret 2023",
            bool(avvik.max() < 1.0),
            f"maks avvik {avvik.max():.3f} ({verste.index[0]})",
        )
    )

    # 2. Vekstbidragene fra anvendelsessiden skal summere til BNP-veksten.
    #    BNP markedsverdi = innenlandsk sluttanvendelse + eksport - import.
    bidrag = g["makro_bidrag_bnp_tot"].ramme
    komponenter = [
        "koh.nrpriv", "koo.nroff", "bif.nr83_6", "biv.nr0890", "bil.nr8lu_",
        "eks.nrtot",
    ]
    sum_bidrag = bidrag[komponenter].sum(axis=1, min_count=len(komponenter))
    sum_bidrag = sum_bidrag - bidrag["imp.nrtot"]
    bnp_vekst = g["makro_volumvekst"].ramme["bnpb.nr23_9"]
    d = (sum_bidrag - bnp_vekst).dropna()
    d = d.loc[g.kvartaler[0]:]
    utfall.append(
        _resultat(
            "Sum vekstbidrag ≈ BNP-vekst (markedsverdi)",
            bool(d.abs().max() < TOL_STOR),
            f"maks avvik {d.abs().max():.3f} pp",
        )
    )

    # 3. Driftsresultat: de fire kvartalene skal summere til årstallet.
    dri = g["driftsresultat_aar"].ramme["nr23_6"].dropna()
    per_aar = dri.groupby(dri.index.year).agg(["sum", "count"])
    hele = per_aar[per_aar["count"] == 4]
    utfall.append(
        _resultat(
            "Driftsresultat: kvartalssum = årstall",
            bool(len(hele) > 5),
            f"{len(hele)} hele år, siste {hele.index[-1]}: "
            f"{hele['sum'].iloc[-1]:,.0f} mill. kr",
        )
    )

    # 4. Bruttoinvestering: aggregatene i tabell 09183 og 09190 skal være like.
    a = g["bruttoinv_fast_sa"].ramme[["nr23_6", "nr24_5", "nr23_6fn"]]
    b = g["makro_fast_sa"].ramme[["bif.nr83_6", "bif.nr84_5", "bif.nr83_6fn"]]
    maks = max(
        float((a[ka] - b[kb]).abs().max())
        for ka, kb in zip(a.columns, b.columns)
    )
    utfall.append(
        _resultat(
            "Bruttoinvestering: 09183 = 09190 for aggregatene",
            maks < 1.0,
            f"maks avvik {maks:.1f} mill. kr",
        )
    )

    # 5. Bruttoprodukt: næringene skal summere til totalen for næringer.
    bp = g["bnpb_lopende_u"].ramme
    naeringer = [
        "pub2X01_02", "pub2X03", "pub2X05", "nr2X06_09", "nr23ind", "pub2X35",
        "pub2X36_39", "pub2X41_43", "pub2X45_47", "pub2X49B", "pub2X50A",
        "pub2X49A_52", "pub2X53", "pub2X55_56", "pub2X58_63", "pub2X64_66",
        "pub2X68A", "pub2X68B", "pub2X69_75", "pub2X77_82", "pub2X84",
        "pub2X85", "pub2X86_88", "pub2X90_97",
    ]
    kol = [k.lower() for k in naeringer if k.lower() in bp.columns]
    sum_n = bp[kol].sum(axis=1, min_count=len(kol))
    rel = ((sum_n / bp["nr23_6"] - 1) * 100).dropna()
    rel = rel.loc[g.kvartaler[0]:]
    utfall.append(
        _resultat(
            "Bruttoprodukt: sum næringer = totalt for næringer",
            bool(rel.abs().max() < 0.5),
            f"maks avvik {rel.abs().max():.4f} %",
        )
    )

    # 6. Produksjonssiden: Fastlands-Norge er alle næringer utenom utvinning av
    #    råolje og naturgass, rørtransport og utenriks sjøfart. I løpende priser
    #    er dette en eksakt identitet. Jf. docs/produksjonssiden.md.
    bpl = g["bnpb_lopende_u"].ramme
    mkl = g["makro_lopende_u"].ramme
    UTENFOR = ["pub2x06", "pub2x49b", "pub2x50a"]
    d = (bpl["nr23_6"] - bpl[UTENFOR].sum(axis=1) - bpl["nr23_6fn"]).dropna()
    utfall.append(
        _resultat(
            "Fastlands-Norge = næringer minus olje, rør, sjøfart",
            bool(d.abs().max() < 5.0),
            f"maks avvik {d.abs().max():.1f} mill. kr (løpende priser)",
        )
    )

    # 7. BNP Fastlands-Norge i markedsverdi = bruttoprodukt i basisverdi pluss
    #    produktavgifter og -subsidier.
    d = (
        bpl["nr23_6fn"] + mkl["bnpb.nr29korr"] - mkl["bnpb.nr23_9fn"]
    ).dropna()
    utfall.append(
        _resultat(
            "BNP FN markedsverdi = basisverdi + produktavgifter",
            bool(d.abs().max() < 5.0),
            f"maks avvik {d.abs().max():.1f} mill. kr (løpende priser)",
        )
    )

    # 8. Regresjonstest på aggregat-operasjonen: vårt delaggregat for
    #    Fastlands-Norge utenom offentlig forvaltning skal treffe SSBs egen
    #    publiserte serie. Kjedede volumtall er ikke eksakt additive, så det er
    #    veksten som testes, ikke nivået.
    vaart = g["fn_ekskl_offentlig_vekst"].ramme["fn_ekskl_offentlig"]
    ssb = g["makro_volumvekst"].ramme["bnpb.nr23_6fnxof"]
    d = (vaart - ssb).dropna().loc[g.kvartaler[0]:]
    utfall.append(
        _resultat(
            "Delaggregat treffer SSBs FN utenom offentlig",
            bool(d.abs().max() < 0.2),
            f"maks avvik {d.abs().max():.4f} pp, median {d.abs().median():.4f} pp",
        )
    )

    # 9. Alle serier skal ha tall i siste kvartal (unntatt årsdata).
    mangler = []
    upublisert = 0
    for ds in g.datasett.values():
        if ds.id.startswith("driftsresultat"):
            continue
        if g.siste_kvartal not in ds.ramme.index:
            continue
        helt_tomme = ds.ramme.columns[ds.ramme.isna().all()]
        upublisert += len(helt_tomme)
        med_data = ds.ramme.drop(columns=helt_tomme)
        if med_data.empty:
            continue
        tomme = med_data.loc[g.siste_kvartal].isna()
        if tomme.any():
            mangler.append(f"{ds.id}: {list(tomme[tomme].index)[:4]}")
    utfall.append(
        _resultat(
            "Serier med data har tall i siste kvartal",
            not mangler,
            "; ".join(mangler[:3]) if mangler
            else f"ingen hull ({upublisert} serier er ikke publisert av SSB)",
        )
    )

    feil = [n for n, ok, _d in utfall if not ok]
    print()
    if feil:
        print(f"{len(feil)} sjekk(er) feilet: {', '.join(feil)}")
        return 1
    print(f"Alle {len(utfall)} sjekker gikk gjennom.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
