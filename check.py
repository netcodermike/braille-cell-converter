from pathlib import Path
import json
import subprocess
import sys
import tempfile

root = Path(__file__).resolve().parent
spec = json.loads((root / "check.json").read_text(encoding="utf-8"))
command = [sys.executable if item == "{python}" else item for item in spec["command"]]
result = subprocess.run([*command, "sample.json"], cwd=root, check=True, capture_output=True, text=True)
report = json.loads(result.stdout)
assert all(report[key] == value for key, value in spec["expected"].items()), report
invalid = subprocess.run([*command, "check.json"], cwd=root, capture_output=True, text=True)
assert invalid.returncode == 2 and invalid.stderr, "Malformed input was accepted"

with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "input.json"
    for case in spec["edge_cases"]:
        path.write_text(json.dumps(case["input"]), encoding=case.get("encoding", "utf-8"))
        result = subprocess.run([*command, str(path)], cwd=root, capture_output=True, text=True)
        if "error" in case:
            assert result.returncode == 2 and case["error"] in result.stderr, (case["name"], result.stderr)
        else:
            assert result.returncode == 0, (case["name"], result.stderr)
            report = json.loads(result.stdout)
            assert all(report[key] == value for key, value in case["expected"].items()), (case["name"], report)

with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "roundtrip.json"
    patterns = [[dot for dot in range(1, 9) if mask & (1 << (dot - 1))] for mask in range(256)]
    path.write_text(json.dumps({"dotCount": 8, "cells": patterns}), encoding="utf-8")
    result = subprocess.run([*command, str(path)], cwd=root, check=True, capture_output=True, text=True)
    encoded = json.loads(result.stdout)
    assert encoded["text"] == "".join(chr(0x2800 + mask) for mask in range(256))
    path.write_text(json.dumps({"dotCount": 8, "text": encoded["text"]}), encoding="utf-8")
    result = subprocess.run([*command, str(path)], cwd=root, check=True, capture_output=True, text=True)
    assert json.loads(result.stdout)["cells"] == patterns

print("Sample and edge case checks passed.")
