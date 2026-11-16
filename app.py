def analyze(data):
    if ("cells" in data) == ("text" in data):
        raise ValueError("Provide exactly one of cells or text")
    if "cells" in data:
        cells = data["cells"]
        if not isinstance(cells, list) or len(cells) > 10000:
            raise ValueError("Provide up to 10,000 cells")
        symbols = []
        for cell in cells:
            if not isinstance(cell, list) or any(type(dot) is not int or not 1 <= dot <= 6 for dot in cell):
                raise ValueError("Each cell uses dot positions 1 through 6")
            if len(set(cell)) != len(cell):
                raise ValueError("Dot positions cannot repeat within a cell")
            symbols.append(chr(0x2800 + sum(1 << (dot - 1) for dot in cell)))
        text = "".join(symbols)
    else:
        text = data["text"]
        if not isinstance(text, str) or len(text) > 10000 or any(not 0x2800 <= ord(symbol) <= 0x283F for symbol in text):
            raise ValueError("Text must consist of up to 10,000 six-dot Braille symbols")
    cells = [[dot for dot in range(1, 7) if (ord(symbol) - 0x2800) & (1 << (dot - 1))] for symbol in text]
    return {"text": text, "cells": cells, "codePoints": [f"U+{ord(symbol):04X}" for symbol in text]}

if __name__ == "__main__":
    import json
    from pathlib import Path
    import sys
    try:
        path, = sys.argv[1:]
        result = analyze(json.loads(Path(path).read_text(encoding="utf-8")))
        print(json.dumps(result, ensure_ascii=True, allow_nan=False))
    except (OSError, ValueError, TypeError, KeyError, AttributeError, OverflowError) as error:
        print(f"Invalid input: {error}", file=sys.stderr)
        sys.exit(2)
