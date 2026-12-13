"""The product photo prompt formula: template plus example.

Every photographic decision a seller would otherwise guess at is
locked as a slot: product, material and colour; seamless
background colour; camera angle chosen from three named options;
an 85mm lens at f/8 so the whole product stays sharp; a softbox
key light upper-left with a white bounce card right, the classic
two-card studio setup; 5500K daylight balance so colours stay
true; a soft shadow to ground the product; one scale prop so
buyers read its size; a style slot; and the negative locks --
no hands, no text -- plus a square crop for marketplaces. The
filled example resolves every slot on one specific small product,
a matte-black 350ml steel bottle, in a scene that could be shot
exactly as written. Swap the bracketed words and nothing else
needs rewriting, which is what makes the formula reusable.
"""
import os
from pathlib import Path

FORMULA = (
    "FORMULA: [PRODUCT + material + colour] centred on [seamless "
    "background colour], [45-degree hero / flat-lay / macro] "
    "angle, 85mm lens, f/8, softbox key light upper-left, white "
    "bounce card right, 5500K daylight, soft shadow beneath, one "
    "[scale prop], style: [clean catalogue / warm lifestyle], "
    "true colour, sharp label, dust retouched off, no hands, no "
    "text, square crop. EXAMPLE: Matte-black 350ml steel bottle "
    "centred on warm sand seamless paper, 45-degree hero angle, "
    "85mm, f/8, softbox upper-left, bounce card right, 5500K, "
    "soft shadow, one eucalyptus sprig for scale, clean catalogue "
    "style, true colour, sharp logo, no hands, no text, square "
    "crop."
)
LIMIT = 780
WORD_LIMIT = 120


def validate(text: str) -> str:
    if not 1 <= len(text) <= LIMIT:
        raise ValueError(len(text))
    if len(text.split()) > WORD_LIMIT:
        raise ValueError(len(text.split()))
    for slot in ("[PRODUCT", "[seamless", "[scale prop]",
                 "[clean catalogue", "85mm", "f/8", "softbox",
                 "EXAMPLE:", "350ml steel bottle"):
        if slot not in text:
            raise ValueError(f"missing {slot}")
    return text


def emit(text: str) -> Path:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(validate(text), encoding="utf-8")
    return target


if __name__ == "__main__":
    emit(FORMULA)
