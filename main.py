import os

RECIPE = """Good Girl, inspired: two-jar kitchen EDP, 50.0g (15% scent)
0.1g scale, glass jars, skin-safe absolutes/extracts only.
Scent 7.5g, split 40/20/40:
Heart 3.0g: tuberose absolute 1.7g, jasmine sambac absolute 1.3g.
Middle 1.5g: coffee absolute 0.9g, cacao absolute 0.6g.
Base 3.0g: vanilla absolute 1.6g, tonka bean absolute 0.8g, almond extract 0.6g.
Alcohol 42.5g: perfumer's/190-proof grain, never rubbing alcohol.
Flowers first, dark middle under, sweet base last; potent almond/tonka smallest.
1. Jar A: 28.0g alcohol + base and middle. Cap, shake 1 min.
2. Jar B: 14.5g alcohol + tuberose, jasmine sambac. Cap, shake 1 min.
3. Seal both, dark/cool, 7 days; shake daily. Apart, flowers stay bright.
4. Pour B into A, shake 1 min, cure dark 21 more days (28 total), shake often. If cloudy, filter, rest 2 days. Dark bottle, label date.
Safety: flammable, away from flame. Patch test 1 spray, inner elbow, wait 24h; skip if itchy/red. Avoid broken skin, eyes, children. First wear 1-2 sprays.
"""


def write_entry():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(os.path.join(env_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    targets.append(os.path.join("output", "entry.txt"))
    for path in targets:
        try:
            folder = os.path.dirname(path)
            if folder:
                os.makedirs(folder, exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(RECIPE)
        except OSError:
            continue


if __name__ == "__main__":
    write_entry()
