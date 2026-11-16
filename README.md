# Braille Cell Converter

Encode six-dot cell patterns as Unicode Braille or decode them back into numbered dots.

![Sample run from Braille Cell Converter](docs/demo.webp)

## Run

Install Python 3.11 or newer. Run these commands from the repository root.

```sh
python app.py sample.json
```

Replace `sample.json` with a JSON file following the same structure. The app prints a JSON report to standard output.

Use a cells array or a text string. Dot positions run 1–3 down the left column and 4–6 down the right. An empty array is a blank cell. This converter handles six-dot patterns by geometry. Language-specific Braille contractions are outside its scope.

## Verify

Run `python check.py` with Python 3.11 or newer after the build step when applicable. The check verifies the bundled scenario and confirms that an invalid input returns an error.
