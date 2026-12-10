from pathlib import Path

RECIPE = """Sauvage-inspired DIY EDP, ~30 mL, 20% oils. Scale 0.01 g; 1 drop ~0.03 g.

Concentrate 5.00 g = 100%
TOP 40%, citrus opening: Calabrian bergamot FCF 2.00 g (~67 drops)
HEART 30%, peppered lavender: lavender 1.00 g (20%, ~33 drops), Sichuan pepper CO2 0.40 g (8%, ~13), star anise 0.10 g (2%, 3)
BASE 30%, dry amber, soft vanilla: ambroxan crystals 1.20 g (24%), vanilla absolute 0.30 g (6%, ~10)
Sum: 40+20+8+2+24+6 = 100.
Diluent: 95% perfumer's ethanol 20.00 g (~25 mL). 5.00/25.00 = 20% EDP.

Steps:
1. Dissolve ambroxan in 8 g ethanol (warm the sealed jar in hot tap water, no flame); add vanilla.
2. Add star anise, pepper, lavender, then bergamot last. Seal in amber glass, rest 7 days at 15-20 C, shaking daily.
3. Add the other 12 g ethanol (~15 mL). Macerate 3 weeks dark, chill 48 h, filter, bottle.

Safety: patch-test inner arm 24-48 h. Ethanol is flammable: no flame or sparks; ventilate; keep from eyes. FCF bergamot avoids phototoxicity. Store sealed, cool, dark, away from children."""


def main() -> None:
    out_path = Path("/output/entry.txt")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
