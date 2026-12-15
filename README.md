# Braille Cell Converter

Encode six- or eight-dot cell patterns as Unicode Braille or decode them back into numbered dots.

![Sample run from Braille Cell Converter](docs/demo.webp)

## Run

Install Python 3.11 or newer. Run these commands from the repository root.

```sh
python app.py sample.json
```

Replace `sample.json` with a JSON file following the same structure. The app prints a JSON report to standard output.

Use a cells array or a text string. Dot positions run 1–3 down the left column and 4–6 down the right. An empty array is a blank cell. This converter handles six-dot patterns by geometry. Language-specific Braille contractions are outside its scope.

Add "dotCount": 8 to encode or decode eight-dot Braille patterns. Dots 7 and 8 sit below the existing left and right columns respectively. Six dots remain the default. The CLI accepts UTF-8 JSON files with an optional byte order mark.

## Verify

Run `python check.py` with Python 3.11 or newer after the build step when applicable. The check exercises the bundled scenario and boundary cases through the command-line interface.
