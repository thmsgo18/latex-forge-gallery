#!/usr/bin/env python3
"""
Validate the institution logo catalogue (logos/) and its index (logos.json).

Every institution lives in logos/<country>/<id>/ with an institution.toml
describing it, its logo files and its components (UFR, faculties, IUT...).
This script checks, for every institution:
  - folder layout: two-letter country folder, folder name == id
  - required fields, known keys only, https URLs, well-formed ids
  - logo entries: allowed variant, one default, files that exist inside the
    folder, real PDF/PNG/JPEG content matching the extension, size limit
  - components: unique ids, known types, same logo rules
  - no file left in the folder without being referenced
  - no alias shared by two institutions (it would make searches ambiguous)
and finally that logos.json matches what scripts/build_logos_index.py
would generate.

Run from the repo root:
    python3 scripts/validate_logos.py

Exit code 0 = all checks passed.
Exit code 1 = one or more issues found.
"""

from __future__ import annotations

import hashlib
import json
import re
import sys
import tomllib
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).parent.parent
LOGOS_DIR = ROOT / "logos"
INDEX_FILE = ROOT / "logos.json"
INDEX_VERSION = 1

# Files kept in logos/ that are not institutions.
LOGOS_DIR_DOCS = {"README.md", "NOTICE.md"}

ID_PATTERN = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
COUNTRY_PATTERN = re.compile(r"^[a-z]{2}$")
DATE_PATTERN = re.compile(r"^\d{4}-\d{2}-\d{2}$")

VARIANTS = ("color", "black", "white")
INSTITUTION_TYPES = {"university", "school", "institute", "other"}
COMPONENT_TYPES = {
    "ufr", "faculty", "institute", "iut", "school", "department", "laboratory", "other",
}

MAX_LOGO_BYTES = 1024 * 1024

# Magic bytes of the formats every LaTeX engine can include directly.
SIGNATURES = {
    ".pdf": (b"%PDF",),
    ".png": (b"\x89PNG\r\n\x1a\n",),
    ".jpg": (b"\xff\xd8\xff",),
    ".jpeg": (b"\xff\xd8\xff",),
}

INSTITUTION_KEYS = {
    "id", "name", "short_name", "aliases", "type", "country", "city", "region",
    "website", "source", "retrieved", "logos", "components",
}
REQUIRED_INSTITUTION_KEYS = {"id", "name", "type", "country", "city", "website", "source", "logos"}
COMPONENT_KEYS = {"id", "name", "type", "aliases", "logos"}
REQUIRED_COMPONENT_KEYS = {"id", "name", "type"}
LOGO_KEYS = {"file", "variant", "default"}


@dataclass
class Institution:
    """A parsed institution.toml, with the folder it lives in."""

    folder: Path
    data: dict
    files: set[Path] = field(default_factory=set)  # logo files it references


def normalize(text: str) -> str:
    """Lowercase, accents stripped, punctuation collapsed (same rule as the CLI)."""
    decomposed = unicodedata.normalize("NFKD", text)
    no_accents = "".join(ch for ch in decomposed if not unicodedata.combining(ch))
    return " ".join(re.sub(r"[^a-z0-9]+", " ", no_accents.lower()).split())


def rel(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


# ---------------------------------------------------------------------------
# Checks
# ---------------------------------------------------------------------------

def check_logos(owner: str, raw, folder: Path, errors: list[str], *, required: bool) -> set[Path]:
    """Check a `logos` array; return the files it references."""
    referenced: set[Path] = set()
    if raw is None:
        raw = []
    if not isinstance(raw, list):
        errors.append(f"{owner}: 'logos' must be an array of [[logos]] tables")
        return referenced
    if required and not raw:
        errors.append(f"{owner}: at least one logo is required")
    if not raw:
        return referenced

    seen_variants: set[str] = set()
    defaults = 0
    for i, logo in enumerate(raw, 1):
        where = f"{owner}, logo #{i}"
        if not isinstance(logo, dict):
            errors.append(f"{where}: must be a table")
            continue
        unknown = set(logo) - LOGO_KEYS
        if unknown:
            errors.append(f"{where}: unknown key(s) {sorted(unknown)}")

        variant = logo.get("variant")
        if variant not in VARIANTS:
            errors.append(f"{where}: variant must be one of {list(VARIANTS)}, got {variant!r}")
        elif variant in seen_variants:
            errors.append(f"{where}: two logos with variant {variant!r}")
        else:
            seen_variants.add(variant)
        if logo.get("default", False) is True:
            defaults += 1
        elif "default" in logo and not isinstance(logo["default"], bool):
            errors.append(f"{where}: 'default' must be true or false")

        name = logo.get("file")
        if not isinstance(name, str) or not name:
            errors.append(f"{where}: 'file' is required")
            continue
        posix = PurePosixPath(name)
        if posix.is_absolute() or ".." in posix.parts or "\\" in name:
            errors.append(f"{where}: 'file' must be a path inside the institution folder")
            continue
        path = folder / posix
        suffix = path.suffix.lower()
        if suffix not in SIGNATURES:
            errors.append(
                f"{where}: {name} — format must be PDF, PNG or JPG "
                "(convert SVG to PDF, e.g. `rsvg-convert -f pdf`)"
            )
            continue
        if suffix != path.suffix:
            errors.append(f"{where}: {name} — use a lowercase extension")
        if not path.is_file():
            errors.append(f"{where}: file not found: {rel(path)}")
            continue
        size = path.stat().st_size
        if size > MAX_LOGO_BYTES:
            errors.append(f"{where}: {name} is {size // 1024} KiB (max {MAX_LOGO_BYTES // 1024} KiB)")
        with open(path, "rb") as fh:
            head = fh.read(16)
        if not any(head.startswith(sig) for sig in SIGNATURES[suffix]):
            errors.append(f"{where}: {name} is not really a {suffix[1:].upper()} file")
        referenced.add(path.resolve())

    if defaults != 1:
        errors.append(f"{owner}: exactly one logo must have `default = true` (found {defaults})")
    return referenced


def check_aliases(owner: str, raw, errors: list[str]) -> None:
    if raw is not None and (not isinstance(raw, list) or not all(isinstance(a, str) and a for a in raw)):
        errors.append(f"{owner}: 'aliases' must be an array of non-empty strings")


def check_institution(toml_path: Path, errors: list[str]) -> Institution | None:
    folder = toml_path.parent
    country = folder.parent.name
    owner = rel(toml_path)

    if not COUNTRY_PATTERN.match(country):
        errors.append(f"{owner}: must be under logos/<two-letter country code>/")
    try:
        data = tomllib.loads(toml_path.read_text(encoding="utf-8"))
    except (OSError, tomllib.TOMLDecodeError) as exc:
        errors.append(f"{owner}: invalid TOML: {exc}")
        return None

    unknown = set(data) - INSTITUTION_KEYS
    if unknown:
        errors.append(f"{owner}: unknown key(s) {sorted(unknown)}")
    missing = REQUIRED_INSTITUTION_KEYS - set(data)
    if missing:
        errors.append(f"{owner}: missing key(s) {sorted(missing)}")

    for key in INSTITUTION_KEYS - {"aliases", "logos", "components"}:
        if key in data and (not isinstance(data[key], str) or not data[key].strip()):
            errors.append(f"{owner}: '{key}' must be a non-empty string")

    inst_id = data.get("id")
    if isinstance(inst_id, str):
        if not ID_PATTERN.match(inst_id):
            errors.append(f"{owner}: id {inst_id!r} must be lowercase words joined by dashes")
        if inst_id != folder.name:
            errors.append(f"{owner}: id {inst_id!r} must equal the folder name {folder.name!r}")
    if isinstance(data.get("country"), str) and data["country"] != country:
        errors.append(f"{owner}: country {data['country']!r} must equal the folder {country!r}")
    if isinstance(data.get("type"), str) and data["type"] not in INSTITUTION_TYPES:
        errors.append(f"{owner}: type must be one of {sorted(INSTITUTION_TYPES)}")
    for key in ("website", "source"):
        if isinstance(data.get(key), str) and not data[key].startswith("https://"):
            errors.append(f"{owner}: '{key}' must be an https:// URL")
    if isinstance(data.get("retrieved"), str) and not DATE_PATTERN.match(data["retrieved"]):
        errors.append(f"{owner}: 'retrieved' must be a YYYY-MM-DD date")
    check_aliases(owner, data.get("aliases"), errors)

    inst = Institution(folder=folder, data=data)
    inst.files |= check_logos(owner, data.get("logos"), folder, errors, required=True)

    components = data.get("components", [])
    if not isinstance(components, list):
        errors.append(f"{owner}: 'components' must be an array of [[components]] tables")
        components = []
    seen_ids: set[str] = set()
    for i, comp in enumerate(components, 1):
        where = f"{owner}, component #{i}"
        if not isinstance(comp, dict):
            errors.append(f"{where}: must be a table")
            continue
        comp_id = comp.get("id")
        if isinstance(comp_id, str):
            where = f"{owner}, component {comp_id!r}"
        unknown = set(comp) - COMPONENT_KEYS
        if unknown:
            errors.append(f"{where}: unknown key(s) {sorted(unknown)}")
        missing = REQUIRED_COMPONENT_KEYS - set(comp)
        if missing:
            errors.append(f"{where}: missing key(s) {sorted(missing)}")
        for key in ("id", "name", "type"):
            if key in comp and (not isinstance(comp[key], str) or not comp[key].strip()):
                errors.append(f"{where}: '{key}' must be a non-empty string")
        if isinstance(comp_id, str):
            if not ID_PATTERN.match(comp_id):
                errors.append(f"{where}: id must be lowercase words joined by dashes")
            if comp_id in seen_ids:
                errors.append(f"{where}: duplicate component id")
            seen_ids.add(comp_id)
        if isinstance(comp.get("type"), str) and comp["type"] not in COMPONENT_TYPES:
            errors.append(f"{where}: type must be one of {sorted(COMPONENT_TYPES)}")
        check_aliases(where, comp.get("aliases"), errors)
        inst.files |= check_logos(where, comp.get("logos"), folder, errors, required=False)

    # Every file in the folder must be a referenced logo (or the toml itself).
    for path in sorted(folder.rglob("*")):
        if path.is_dir() or path == toml_path or path.name == ".DS_Store":
            continue
        if path.resolve() not in inst.files:
            errors.append(f"{rel(path)}: not referenced by {owner} — remove it or add it to [[logos]]")
    return inst


def load_institutions() -> tuple[list[Institution], list[str]]:
    """Parse and check every institution of the catalogue."""
    errors: list[str] = []
    institutions: list[Institution] = []
    if not LOGOS_DIR.is_dir():
        return institutions, [f"{rel(LOGOS_DIR)}/ not found"]

    for path in sorted(LOGOS_DIR.iterdir()):
        if path.is_file() and path.name not in LOGOS_DIR_DOCS and path.name != ".DS_Store":
            errors.append(f"{rel(path)}: unexpected file (institutions go in logos/<country>/<id>/)")
    for country in sorted(p for p in LOGOS_DIR.iterdir() if p.is_dir()):
        for entry in sorted(country.iterdir()):
            if entry.name == ".DS_Store":
                continue
            if not entry.is_dir():
                errors.append(f"{rel(entry)}: unexpected file (expected an institution folder)")
                continue
            toml_path = entry / "institution.toml"
            if not toml_path.is_file():
                errors.append(f"{rel(entry)}/: missing institution.toml")
                continue
            inst = check_institution(toml_path, errors)
            if inst is not None:
                institutions.append(inst)

    # An alias, name or short name must point at a single institution.
    owners: dict[str, str] = {}
    for inst in institutions:
        data = inst.data
        keys = [data.get("name"), data.get("short_name"), *(data.get("aliases") or [])]
        for key in {normalize(k) for k in keys if isinstance(k, str) and k}:
            other = owners.setdefault(key, data.get("id", "?"))
            if other != data.get("id", "?"):
                errors.append(
                    f"{rel(inst.folder)}: name/alias {key!r} is also used by {other!r}"
                )
    return institutions, errors


# ---------------------------------------------------------------------------
# Index
# ---------------------------------------------------------------------------

def _logo_entries(raw, folder: Path) -> list[dict]:
    entries = []
    for logo in raw or []:
        path = folder / logo["file"]
        entries.append({
            "variant": logo["variant"],
            "default": bool(logo.get("default", False)),
            "path": rel(path),
            "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        })
    return entries


def build_index(institutions: list[Institution]) -> dict:
    """The logos.json content for already-validated institutions."""
    result = []
    for inst in sorted(institutions, key=lambda i: (i.data["country"], i.data["id"])):
        data = inst.data
        entry = {
            "id": data["id"],
            "name": data["name"],
            "short_name": data.get("short_name", ""),
            "aliases": data.get("aliases", []),
            "type": data["type"],
            "country": data["country"],
            "city": data["city"],
            "region": data.get("region", ""),
            "website": data["website"],
            "source": data["source"],
            "logos": _logo_entries(data.get("logos"), inst.folder),
            "components": [
                {
                    "id": comp["id"],
                    "name": comp["name"],
                    "type": comp["type"],
                    "aliases": comp.get("aliases", []),
                    "logos": _logo_entries(comp.get("logos"), inst.folder),
                }
                for comp in data.get("components", [])
            ],
        }
        result.append(entry)
    return {"version": INDEX_VERSION, "institutions": result}


def render_index(index: dict) -> str:
    return json.dumps(index, indent=2, ensure_ascii=False) + "\n"


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main() -> int:
    institutions, errors = load_institutions()

    if not errors:
        expected = render_index(build_index(institutions))
        current = INDEX_FILE.read_text(encoding="utf-8") if INDEX_FILE.exists() else ""
        if current != expected:
            errors.append(
                "logos.json is out of date — run: python3 scripts/build_logos_index.py"
            )

    if errors:
        print(f"✗ {len(errors)} issue(s) in the logo catalogue:\n")
        for error in errors:
            print(f"  - {error}")
        return 1

    components = sum(len(i.data.get("components", [])) for i in institutions)
    print(f"✓ Logo catalogue OK: {len(institutions)} institution(s), {components} component(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
