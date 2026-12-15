BRAILLE_START = 0x2800
MAX_CELLS = 10_000


def analyze(data):
    if not isinstance(data, dict) or ("cells" in data) == ("text" in data):
        raise ValueError("Provide one JSON object with either cells or text")
    dot_count = data.get("dotCount", 6)
    if type(dot_count) is not int or dot_count not in (6, 8):
        raise ValueError("dotCount must be 6 or 8")

    if "cells" in data:
        cells = data["cells"]
        if not isinstance(cells, list) or len(cells) > MAX_CELLS:
            raise ValueError("Provide up to 10,000 cells")
        masks = []
        for cell in cells:
            if not isinstance(cell, list) or any(type(dot) is not int or not 1 <= dot <= dot_count for dot in cell):
                raise ValueError(f"Each cell uses dot positions 1 through {dot_count}")
            if len(set(cell)) != len(cell):
                raise ValueError("Dot positions cannot repeat within a cell")
            masks.append(sum(1 << (dot - 1) for dot in cell))
        text = "".join(chr(BRAILLE_START + mask) for mask in masks)
    else:
        text = data["text"]
        end = BRAILLE_START + (1 << dot_count)
        if not isinstance(text, str) or len(text) > MAX_CELLS or any(
            not BRAILLE_START <= ord(symbol) < end for symbol in text
        ):
            raise ValueError(f"Text must consist of up to 10,000 Braille symbols with up to {dot_count} dots")
        masks = [ord(symbol) - BRAILLE_START for symbol in text]

    cells = [[dot for dot in range(1, dot_count + 1) if mask & (1 << (dot - 1))] for mask in masks]
    return {"text": text, "cells": cells, "codePoints": [f"U+{ord(symbol):04X}" for symbol in text]}


if __name__ == "__main__":
    import json
    from pathlib import Path
    import sys
    try:
        path, = sys.argv[1:]
        result = analyze(json.loads(Path(path).read_text(encoding="utf-8-sig")))
        print(json.dumps(result, ensure_ascii=True, allow_nan=False))
    except (OSError, ValueError, TypeError, KeyError, AttributeError, OverflowError) as error:
        print(f"Invalid input: {error}", file=sys.stderr)
        sys.exit(2)
