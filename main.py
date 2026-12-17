"""Write the make.fun contest entry to /output/entry.txt, falling back to output/entry.txt."""

from pathlib import Path

ENTRY = """Mahogany and teak candle for a first pour

Original blend inspired by public notes, no proprietary formula claimed. Rich mahogany, black teakwood, and dark oak sit under a breath of frosted lavender.

You need 454 g soy wax, 41 g fragrance oil at a 9 percent load, one medium cotton wick of about 1 g for a 75 mm heat proof jar, a thermometer, and a gram scale. This is a small batch, so weigh everything twice.

Melt the wax in a clean jug in a water bath. Keep the heat low and stir now and then until it reads 80 C and looks clear.

Off the heat, let it drop to 65 C, add the fragrance, and stir gently for a minute.

Stand the wick centered in the jar. Pour slowly at 60 C and stop 15 mm below the rim.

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
