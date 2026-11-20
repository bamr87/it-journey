#!/usr/bin/env python3
"""check_fresh.py — are the generated design-token files what the skin builds today?

`zer0-design check` reads a generated file's stamp back, which catches a hand
edit. It cannot tell that the skin (design/*.tokens.json, zer0.design.json)
changed and nobody rebuilt. This rebuilds the skin in a temporary directory with
the same CLI and compares every output named in zer0.design.json, byte for byte.

  python3 scripts/design/check_fresh.py /path/to/zer0-design.mjs

`make design-check` runs it after the stamp check. Exit 1 when a file is out of
date or missing. Python 3.8+ and Node 20+, standard library only.
"""
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
CONFIG = "zer0.design.json"


def main(argv):
    if len(argv) != 2:
        print(__doc__.strip().splitlines()[0], file=sys.stderr)
        print("usage: check_fresh.py /path/to/zer0-design.mjs", file=sys.stderr)
        return 2
    cli = Path(argv[1]).resolve()
    outputs = json.loads((ROOT / CONFIG).read_text(encoding="utf-8")).get("outputs", {})
    with tempfile.TemporaryDirectory() as tmp:
        shutil.copy(ROOT / CONFIG, tmp)
        shutil.copytree(ROOT / "design", Path(tmp) / "design")
        build = subprocess.run(["node", str(cli), "build"], cwd=tmp, capture_output=True, text=True)
        if build.returncode:
            print(build.stderr or build.stdout, file=sys.stderr)
            return build.returncode
        stale = []
        for rel in outputs.values():
            built, committed = Path(tmp) / rel, ROOT / rel
            if not committed.is_file() or built.read_bytes() != committed.read_bytes():
                stale.append(rel)
    for rel in outputs.values():
        print("%s %s" % ("✗" if rel in stale else "✓", rel) + ("  is out of date" if rel in stale else "  matches the skin"))
    if stale:
        print("run: make design-build")
    return 1 if stale else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
