import os

ENTRY = """Good Girl, rebuilt on a kitchen scale

Make 100g at 12%: 12g cosmetic fragrance oils, 88g perfumer's alcohol. Tare one clean amber bottle on a 0.1g scale, then add in this order, checking the running total: vanilla 2.8g (2.8), tonka +1.6 (4.4), cacao +1.2 (5.6), tuberose +2.4 (8.0), jasmine sambac +1.8 (9.8), almond +1.2 (11.0), coffee +1.0 (12.0). The floral heart is tuberose and jasmine sambac; coffee and cacao sit in the middle; almond, tonka and vanilla form the base.

Add 44g alcohol, cap, shake gently and rest 48 hours. Add the other 44g, label the date, then macerate four weeks in a cool dark cupboard, shaking once a week. Judge it on paper at weeks two and four, not day one. If it turns cloudy, chill overnight and coffee-filter once; a slight haze is fine.

Patch-test diluted on inner elbow for 24 hours before wearing. Keep away from flame, eyes and broken skin, and stop if it itches. First spray should read white flowers over cocoa-coffee warmth, not dessert syrup.
"""


def write_entry():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(env_dir)
    targets.extend(["/output", os.path.join(os.getcwd(), "output")])
    seen = set()
    for folder in targets:
        if folder in seen:
            continue
        seen.add(folder)
        try:
            os.makedirs(folder, exist_ok=True)
            with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
                fh.write(ENTRY)
        except OSError:
            pass


if __name__ == "__main__":
    write_entry()
