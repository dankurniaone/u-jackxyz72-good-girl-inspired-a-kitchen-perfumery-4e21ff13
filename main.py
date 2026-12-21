import os

ENTRY = """Kitchen Good Girl inspired, 50g
Bright flowers over coffee and cacao, warm sweet base below.
Buy 20% dilutions in DPG (clear carrier), easy to weigh. A 0.1g kitchen scale is enough; tare between additions. Weigh into a dry glass bottle in this order: vanilla absolute 3.50g, tonka bean absolute 1.00g, cacao absolute 1.50g, coffee CO2 1.50g, almond accord 2.00g, tuberose absolute 3.00g, jasmine sambac absolute 2.50g, then perfumer's alcohol 35.00g.
Total 50.00g; 3.00g neat scent, light 6% eau de toilette.
Almond accord only, never neat bitter almond oil. Obey supplier safety sheets and any lower IFRA leave-on limit, tonka especially.
Cap, shake 1 minute, label with date. Keep dark 4 weeks, shake daily week one, then every 2-3 days. Rest 48 hours; coffee-filter into spray bottle if sediment.
Patch test 1 drop of this 6% blend on inner elbow; wait 24 hours. Wash off and stop if it itches, burns or reddens. Flammable: keep from flames, eyes, broken skin, children and pets.
"""


def write_entry():
    targets = []
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        targets.append(os.path.join(output_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    targets.append(os.path.join("output", "entry.txt"))
    for path in targets:
        try:
            folder = os.path.dirname(path)
            if folder:
                os.makedirs(folder, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(ENTRY)
        except OSError:
            pass


if __name__ == "__main__":
    write_entry()
