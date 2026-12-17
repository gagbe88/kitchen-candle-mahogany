"""Write the make.fun contest entry to /output/entry.txt, falling back to output/entry.txt."""

from pathlib import Path

ENTRY = """Mahogany and teak candle for a first pour

An original blend drawn from the public notes of a mahogany teakwood candle: rich mahogany, black teakwood, dark oak, and frosted lavender on top. This is my own blend, not the proprietary formula.

For one 600 ml heat proof jar about 75 mm wide, weigh 454 g soy wax, 41 g fragrance oil at a 9 percent load, and one medium cotton wick of about 1 g. Have a thermometer and a scale ready.

Melt the wax in a clean jug in a water bath on low heat, stirring now and then until it reads 80 C and looks clear.

Off the heat, let it fall to 65 C, add the 41 g of fragrance, and stir gently for two minutes.

Stand the wick centered, pour at 60 C, and stop 15 mm below the rim. Tap the jug once to knock out bubbles.

Cool undisturbed for 24 hours, trim the wick to 5 mm, then cure 7 days before the first burn.

Safety: never leave a burning candle alone, and stop when 10 mm of wax remains."""

PRIMARY = Path("/output/entry.txt")
FALLBACK = Path("output/entry.txt")
LIMIT = 1000


def write_entry(text: str) -> Path:
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} characters, the limit is {LIMIT}")
    for target in (PRIMARY, FALLBACK):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text, encoding="utf-8")
            return target
        except OSError:
            continue
    raise SystemExit("could not write the entry file")


if __name__ == "__main__":
    path = write_entry(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} characters)")
