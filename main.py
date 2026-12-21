"""Good Girl-inspired kitchen perfumery recipe (<=1000 characters)."""

import os

ENTRY = """Midnight Stiletto - Inspired Kitchen Perfume, 20g (20% parfum)
Homage only, not the original formula: almond-coffee over white florals, tonka-cacao-vanilla base.
Weigh (0.01g scale, glass beaker):
Perfumer's alcohol (or fractionated coconut oil) 16.00g
Top: almond fragrance oil 0.25g; coffee CO2 extract 0.35g
Heart: tuberose absolute 0.75g; jasmine sambac absolute 0.85g
Base: tonka bean absolute 0.80g; cacao absolute 0.45g; vanilla oleoresin 0.55g
Mix (gloves on): warm thick base 5 min in warm water, stir; add heart, then top. Add carrier slowly, stir 1 min, funnel into amber spray bottle, cap, shake, label/date.
Macerate 4 weeks in dark, cool cupboard: shake daily week 1, then weekly. Blotter-test at weeks 2 and 4; if cloudy, chill 24h, coffee-filter, rest 48h.
Safety: flammable - no flame/eyes; external use only. Patch-test 1 spray inside elbow, wait 24h; stop if red/itchy. Follow supplier IFRA limits (esp. tonka); avoid broken skin; ask clinician if pregnant/allergic."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, f"entry must be 1-1000 chars, got {len(ENTRY)}"
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        # Local fallback when /output is not writable (judge env uses /output).
        os.makedirs("output", exist_ok=True)
        out_path = "output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)
    print(f"\n[{len(ENTRY)} characters -> {out_path}]")


if __name__ == "__main__":
    main()
