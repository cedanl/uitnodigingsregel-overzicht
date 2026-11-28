"""Genereer de datastroom van de Uitnodigingsregel als SVG in Npuls-huisstijl.

Gebruik, vanuit de root van de repo:
    python .claude/skills/update-datastroom/genereer_datastroom.py assets/datastroom.svg

Pas alleen het blok GEGEVENS aan. De opmaak eronder volgt vanzelf.
"""

import sys

from npuls_svg import BLAUW, GEEL, GRIJS, GROEN, ORANJE, ROZE, Tekening, maak_voet

# ---------------------------------------------------------------------------
# GEGEVENS
# ---------------------------------------------------------------------------
TITEL = "Van data tot gesprek"
ONDERTITEL = "Gegevens die de instelling al heeft, worden een uitnodiging voor een gesprek."
STAND = "november 2026"

# Vakken op één rij: kolom 0-3.
#   soort = gegevens (roze) | bewerking (oranje) | uitkomst (groen) | gesprek (geel)
#   regels: eerste regel is de titel; een regel als (tekst, "blauw") wordt blauw (alleen op roze).
VAKKEN = {
    "data": {
        "kolom": 0,
        "soort": "gegevens",
        "regels": [
            "Eigen gegevens",
            "aanmelding, vooropleiding,",
            "verzuim, demografie",
            ("eerdere en huidig cohort", "blauw"),
        ],
    },
    "rekenen": {
        "kolom": 1,
        "soort": "bewerking",
        "regels": ["Signaleren", "leren van eerdere jaren,", "risico inschatten", "in de app"],
    },
    "ranglijst": {
        "kolom": 2,
        "soort": "uitkomst",
        "regels": [
            "Ranglijst",
            "studenten op volgorde",
            "van risico, met rapport",
            "over de kwaliteit",
        ],
    },
    "gesprek": {
        "kolom": 3,
        "soort": "gesprek",
        "regels": [
            "Gesprek",
            "SLB'er of mentor",
            "nodigt eerst de",
            "bovenkant van de lijst uit",
        ],
    },
}

# (van, naar, label)
LIJNEN = [
    ("data", "rekenen", ""),
    ("rekenen", "ranglijst", ""),
    ("ranglijst", "gesprek", ""),
]

LEGENDA = [
    ("gegevens", "Gegevens"),
    ("bewerking", "Bewerking"),
    ("uitkomst", "Uitkomst"),
    ("gesprek", "Gesprek"),
]

# ---------------------------------------------------------------------------
# OPMAAK
# ---------------------------------------------------------------------------
KLEUR = {"gegevens": ROZE, "bewerking": ORANJE, "uitkomst": GROEN, "gesprek": GEEL}
W, H = 1200, 380
KOLOM_X = (165, 455, 745, 1035)  # midden van elke kolom
VAK_Y = 150  # bovenkant van de rij
VAK_W, VAK_H = 236, 104
LEGENDA_Y, VOET_Y = 316, 352


def lijn(t: Tekening, van: str, naar: str, label: str) -> None:
    start = KOLOM_X[VAKKEN[van]["kolom"]] + VAK_W / 2
    eind = KOLOM_X[VAKKEN[naar]["kolom"]] - VAK_W / 2 - 6
    midden = VAK_Y + VAK_H / 2
    t.path(f"M{start},{midden} L{eind},{midden}", pijl=True)
    if label:
        t.text((start + eind) / 2, midden - 10, label, size=11.5, fill=GRIJS)


def regels(vak: dict) -> list[tuple]:
    """Zet de regels van GEGEVENS om naar de vorm die box() verwacht."""
    titel, *rest = vak["regels"]
    omgezet = [(titel, True)]
    for r in rest:
        omgezet.append((r[0], False, BLAUW) if isinstance(r, tuple) else (r, False))
    return omgezet


def beschrijving() -> str:
    """Tekstalternatief voor schermlezers, afgeleid uit GEGEVENS."""

    def naam(v: str) -> str:
        return VAKKEN[v]["regels"][0]

    delen = []
    for van, naar, label in LIJNEN:
        extra = f" ({label})" if label else ""
        delen.append(f"{naam(van)} naar {naam(naar)}{extra}.")
    return " ".join(delen)


t = Tekening(W, H)
t.achtergrond()
t.kop(TITEL, ONDERTITEL)

# Lijnen eerst, zodat de vakken erover liggen
for van, naar, label in LIJNEN:
    lijn(t, van, naar, label)

for vak in VAKKEN.values():
    rx = 40 if vak["soort"] == "uitkomst" else 12
    t.box(
        KOLOM_X[vak["kolom"]],
        VAK_Y,
        VAK_W,
        VAK_H,
        KLEUR[vak["soort"]],
        regels(vak),
        rx=rx,
        sizes=(15, 12.5),
        line_h=18,
    )

t.legenda(40, LEGENDA_Y, [(KLEUR[soort], label) for soort, label in LEGENDA])
t.voet(VOET_Y, maak_voet(STAND))
t.schrijf(sys.argv[1], TITEL, beschrijving())
