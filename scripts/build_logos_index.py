#!/usr/bin/env python3
"""
Generate logos.json, the index of the institution logo catalogue.

Reads every logos/<country>/<id>/institution.toml, checks it with the same
rules as scripts/validate_logos.py, and writes logos.json at the repo root:
the file the latex-forge CLI and the VS Code extension download. Never edit
logos.json by hand: change an institution.toml, then run this script.

Run from the repo root:
    python3 scripts/build_logos_index.py

Exit code 0 = logos.json written.
Exit code 1 = the catalogue has issues; nothing written.
"""

from __future__ import annotations

import sys

from validate_logos import INDEX_FILE, build_index, load_institutions, rel, render_index


def main() -> int:
    institutions, errors = load_institutions()
    if errors:
        print(f"✗ {len(errors)} issue(s) — logos.json not written:\n")
        for error in errors:
            print(f"  - {error}")
        return 1

    content = render_index(build_index(institutions))
    if INDEX_FILE.exists() and INDEX_FILE.read_text(encoding="utf-8") == content:
        print(f"✓ {rel(INDEX_FILE)} already up to date ({len(institutions)} institution(s)).")
        return 0
    INDEX_FILE.write_text(content, encoding="utf-8")
    print(f"✓ Wrote {rel(INDEX_FILE)} ({len(institutions)} institution(s)).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
