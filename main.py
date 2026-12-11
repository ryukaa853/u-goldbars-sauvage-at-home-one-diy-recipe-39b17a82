#!/usr/bin/env python3
"""Sauvage at Home: One DIY Recipe — make.fun program/v1 entry.

Writes one short DIY recipe that rebuilds the Dior Sauvage scent at home
from its public notes to /output/entry.txt. Outside the grader's sandbox,
MAKEFUN_OUTPUT_DIR stands in for /output:

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

The recipe is a fixed, deterministic text: same bytes on every run.
"""

import os
from pathlib import Path

RECIPE = (
    "SAUVAGE AT HOME - 30 mL EDP (~17%)\n"
    "CONCENTRATE (5 mL): bergamot EO (bergaptene-free) 30 drops; lavender EO 20; "
    "Sichuan pepper tincture 10; star anise EO 6; ambroxan 10% 15; "
    "vanilla absolute 10% 12; dipropylene glycol (DPG) to 5 mL.\n"
    "BLEND in order: ambroxan, vanilla, star anise, lavender, pepper, "
    "bergamot last; stir gently, rest 24 h.\n"
    "MACERATE: sealed amber bottle, dark cupboard, 4 weeks; shake weekly.\n"
    "DILUTE: add perfumer's alcohol to 30 mL (final ~17%); rest 48 h; "
    "chill, filter, bottle.\n"
    "RESULT: bright bergamot opening, peppered lavender heart, "
    "warm ambroxan-vanilla drydown.\n"
    "SAFETY: patch-test diluted blend on inner arm, wait 24 h; alcohol is "
    "flammable - no flames, ventilate; store cool, dark, out of children's "
    "reach; never apply undiluted oils."
)


def validate(text: str) -> None:
    """The sealed gate takes 1-1000 chars of non-whitespace UTF-8 text."""
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry must be 1-1000 chars, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be blank or whitespace-only")


def main() -> None:
    validate(RECIPE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")
    print(f"wrote {out_dir}/entry.txt ({len(RECIPE)} chars)")


if __name__ == "__main__":
    main()
