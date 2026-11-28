"""Genereer het overzicht 'Wat er inmiddels ligt' als SVG in Npuls-huisstijl.

Gebruik, vanuit de root van de repo:
    python .claude/skills/update-datastroom/genereer_aanbod.py assets/aanbod.svg

Pas alleen het blok GEGEVENS aan. De opmaak eronder volgt vanzelf.
"""

import sys

from npuls_svg import BLAUW, GEEL, GROEN, LICHT_ROZE, ORANJE, ROZE, WIT, ZWART, Tekening, check_kleur, maak_voet

# ---------------------------------------------------------------------------
# GEGEVENS
# ---------------------------------------------------------------------------
TITEL = "Wat er inmiddels ligt"
ONDERTITEL = "Een instelling die wil beginnen, begint niet bij nul."
SLOTREGEL = "Beginnen is geen bouwtraject meer, maar installeren en draaien."
STAND = "november 2026"

# Zes kaarten, drie per rij, in leesvolgorde. kleur = blauw | oranje | groen | roze | geel.
KAARTEN = [
    (
        "Methode",
        "blauw",
        ["Uit promotieonderzoek.", "Wetenschappelijk gerepliceerd bij", "zes instellingen en gepubliceerd."],
    ),
    (
        "Pilots",
        "oranje",
        [
            "Praktijkpilots bij mbo-instellingen",
            "met echte data en een vaste",
            "effectmeting.",
        ],
    ),
    (
        "Toolkit en e-learning",
        "groen",
        [
            "Draagvlak, spelregels, het",
            "ethische gesprek en evaluatie.",
            "Plus een e-learningmodule.",
        ],
    ),
    ("Juridisch", "roze", ["Eén sectorbrede DPIA", "voor de Uitnodigingsregel."]),
    (
        "App",
        "geel",
        [
            "Installeren met één commando.",
            "Draait bij de instelling, de",
            "gegevens blijven binnen.",
        ],
    ),
    (
        "Ondersteuning",
        "blauw",
        [
            "Informatiesessie, hulp bij de",
            "data en twee dagen op locatie",
            "met een data scientist.",
        ],
    ),
]

# ---------------------------------------------------------------------------
# OPMAAK
# ---------------------------------------------------------------------------
KLEUR = {"blauw": BLAUW, "oranje": ORANJE, "groen": GROEN, "roze": ROZE, "geel": GEEL}
W, H = 1200, 640
KAART_X = (40, 420, 800)  # linkerkant van elke kolom
KAART_Y = (140, 320)  # bovenkant van elke rij
KAART_W, KAART_H = 360, 156
SLOT_Y, SLOT_H = 500, 56
VOET_Y = 612


def kaart(t: Tekening, x: float, y: float, label: str, kleur: str, regels: list[str]) -> None:
    t.out.append(
        f'<rect x="{x}" y="{y}" width="{KAART_W}" height="{KAART_H}" rx="14" fill="{WIT}" '
        f'stroke="{ZWART}" stroke-width="1.6"/>'
    )
    # Gekleurde balk links in de kaart
    t.out.append(f'<rect x="{x + 1}" y="{y + 14}" width="7" height="{KAART_H - 28}" rx="3.5" fill="{KLEUR[kleur]}"/>')
    breedte = len(label) * 8.6 + 28
    t.out.append(f'<rect x="{x + 24}" y="{y + 20}" width="{breedte}" height="30" rx="15" fill="{KLEUR[kleur]}"/>')
    tekst = GEEL if kleur == "blauw" else ZWART
    check_kleur(KLEUR[kleur], tekst)
    t.text(x + 24 + breedte / 2, y + 40, label, size=14.5, weight=600, fill=tekst)
    for i, regel in enumerate(regels):
        t.text(x + 26, y + 82 + i * 22, regel, size=15, anchor="start")


def beschrijving() -> str:
    """Tekstalternatief voor schermlezers, afgeleid uit GEGEVENS."""
    kaarten = " ".join(f"{label}: {' '.join(regels)}" for label, _, regels in KAARTEN)
    return f"{ONDERTITEL} {kaarten} {SLOTREGEL}"


t = Tekening(W, H)
t.achtergrond()
t.kop(TITEL, ONDERTITEL)

for i, (label, kleur, regels) in enumerate(KAARTEN):
    kaart(t, KAART_X[i % 3], KAART_Y[i // 3], label, kleur, regels)

t.out.append(f'<rect x="40" y="{SLOT_Y}" width="{W - 80}" height="{SLOT_H}" rx="14" fill="{LICHT_ROZE}"/>')
t.text(W / 2, SLOT_Y + SLOT_H / 2 + 6, SLOTREGEL, size=18, weight=600)

t.voet(VOET_Y, maak_voet(STAND))
t.schrijf(sys.argv[1], TITEL, beschrijving())
