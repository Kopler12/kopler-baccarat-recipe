"""Write a DIY Baccarat Rouge 540-inspired home perfume recipe.

Stdlib only. The entry is an original inspired-by blend built from the
fragrance's public notes, not the commercial formula.
"""

from pathlib import Path

# I kept the sweetness on a short leash so the saffron stays airy instead of syrupy.
# The long maceration is deliberate: this blend reads harsh early and only turns glassy with patience.

ENTRY = """BR540-Inspired Home Perfume (30 ml, ~18% parfum)
Original blend from public notes—not MFK formula.

Materials (perfumer/aroma suppliers): perfumer alcohol 96%, dipropylene glycol (DPG), Hedione, Iso E Super, Ambroxan (amberwood/ambergris), ethyl maltol crystals, saffron tincture, jasmine absolute, fir balsam absolute, Atlas cedarwood oil, oakmoss absolute (low-atranol).

Make 10% stocks in DPG: Ambroxan, ethyl maltol. Concentrate, drops (~20=1 ml): Ambroxan 10% 60, Iso E Super 40, Hedione 30, ethyl maltol 10% 24, jasmine 12, saffron tincture 10, fir balsam 8, cedarwood 6, oakmoss 2. Stir base to heart to top; rest 48 h.
Dilute 5.4 ml concentrate + 24.6 ml alcohol in amber spray bottle. Shake; macerate cool/dark 3-4 weeks, shaking weekly. Harsh? +1-2 ml alcohol. Thin? +0.5 ml concentrate, rest 1 week.

Wear 2-3 sprays chest/neck: airy saffron-jasmine over burnt-sugar amberwood and cedar. Patch-test first; avoid eyes/broken skin. Store upright, cool, dark; best after 6 weeks."""


def check_gate(text: str) -> bool:
    """Gate: UTF-8 text, 1-1000 characters, not only whitespace.

    Brief: a DIY recipe with ingredients, proportions, maceration and
    dilution steps, plus wearing/storage notes.
    """
    if not (1 <= len(text) <= 1000) or not text.strip():
        return False
    text.encode("utf-8")
    lowered = text.lower()
    required = ("saffron", "jasmine", "amberwood", "cedar", "macerate", "dilute")
    return all(word in lowered for word in required)


def main() -> None:
    assert check_gate(ENTRY), "entry failed the gate/brief check"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
