"""One Pound, One Perfect Banana Cake -- make.fun entry.

Writes one complete classic banana cake recipe (under 1000 characters)
to entry.txt inside the output directory the harness provides.
"""

import os

RECIPE = """1 lb (454g) flour; 1 lb (454g) butter; 1 lb (454g) sugar; 1 lb (454g) eggs (9 large, beaten); 1 lb (454g) very ripe bananas (4 large, mashed); 1 tsp baking soda; 1/2 tsp salt; 1 tsp vanilla.
Oven 350F (175C). Butter and line a 9x5in (23x13cm) loaf tin.
1 Beat butter+sugar 3 min until pale and fluffy. 2 Beat in eggs a little at a time, then vanilla. 3 Fold in banana. 4 Sift in flour, soda and salt; fold just until no dry flour shows. 5 Scrape into tin, smooth top. Bake 60-70 min until deep gold and cracked, skewer clean.
Cool 10 min in tin, then out onto a rack. Slice warm: buttery, caramel-edged, soft and damp, smelling of warm banana in every bite.
VARIATIONS: Choc chip: fold in 100g dark choc chips. Walnut streusel: 50g chopped walnuts + 2 tbsp brown sugar on top.
TIPS: Use black-spotted soft bananas: sweeter, moister, far more banana flavour. Stop at the last white streak; overmixing makes a tough, dry crumb. Middle rack, door shut 40 min, or it sinks in the middle."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = RECIPE.strip()
    if not 1 <= len(text) <= 1000:
        raise SystemExit(f"recipe is {len(text)} chars, must be 1-1000")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


if __name__ == "__main__":
    main()
