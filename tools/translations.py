#!/usr/bin/env python3
"""Tentasplash translations.

  python3 tools/translations.py check         check every language file
  python3 tools/translations.py sync          add new texts everywhere, update the README table
  python3 tools/translations.py new sv Svenska   start a new language
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LANG = ROOT / "languages"
SOURCE = "de"
MARK = re.compile(r"%(?:\.\d+)?[dsf]|%%")


def no_duplicates(pairs):
    out = {}
    for key, value in pairs:
        if key in out:
            raise ValueError(f'"{key}" appears twice')
        out[key] = value
    return out


def load(code):
    return json.loads((LANG / f"{code}.json").read_text(encoding="utf-8"), object_pairs_hook=no_duplicates)


def save(code, data):
    (LANG / f"{code}.json").write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def codes():
    rest = sorted(p.stem for p in LANG.glob("*.json") if p.stem not in (SOURCE, "en"))
    return [SOURCE, "en"] + rest


def texts(data):
    return {(s, k): v for s, group in data.items() if s != "_language" for k, v in group.items()}


def check():
    source = texts(load(SOURCE))
    errors = []
    for code in codes():
        try:
            data = load(code)
            if not isinstance(data.get("_language"), str) or not data["_language"]:
                errors.append(f"{code}: the language name in _language is missing")
            own = texts(data)
        except (ValueError, AttributeError) as e:
            errors.append(f"{code}: file cannot be read: {e}")
            continue
        for s, k in source.keys() - own.keys():
            errors.append(f"{code}: {s}.{k} is missing (run: sync)")
        for s, k in own.keys() - source.keys():
            errors.append(f"{code}: {s}.{k} does not exist in {SOURCE}.json")
        for (s, k) in source.keys() & own.keys():
            a, b = source[s, k], own[s, k]
            if not isinstance(b, str):
                errors.append(f"{code}: {s}.{k} must be text in quotes")
            elif b and MARK.findall(a) != MARK.findall(b):
                errors.append(f"{code}: {s}.{k} needs the placeholders {MARK.findall(a)} in this order, found {MARK.findall(b)}")
            elif b and a.count("\n") != b.count("\n"):
                errors.append(f"{code}: {s}.{k} needs {a.count(chr(10))} line breaks (\\n)")
            elif code == SOURCE and not b:
                errors.append(f"{code}: {s}.{k} is empty")
    return sorted(errors)


def sync():
    source = load(SOURCE)
    rows = ["| Language | File | Done |", "|---|---|---|"]
    for code in codes():
        data = load(code)
        if code != SOURCE:
            old = texts(data)
            data = {"_language": data["_language"], **{
                s: {k: old.get((s, k), "") for k in group} for s, group in source.items() if s != "_language"}}
            save(code, data)
        values = list(texts(data).values())
        done = sum(1 for v in values if v)
        rows.append(f"| {data['_language']} | [{code}.json](languages/{code}.json) | {done} / {len(values)} ({done * 100 // len(values)} %) |")
    readme = ROOT / "README.md"
    text = readme.read_text(encoding="utf-8")
    head, rest = text.split("<!-- status -->", 1)
    tail = rest.split("<!-- /status -->", 1)[1]
    readme.write_text(head + "<!-- status -->\n" + "\n".join(rows) + "\n<!-- /status -->" + tail, encoding="utf-8")


def new(code, name):
    if not re.fullmatch(r"[a-z]{2,3}(-[A-Z]{2})?", code):
        sys.exit("Use a language code such as sv or pt-BR.")
    if (LANG / f"{code}.json").exists():
        sys.exit(f"languages/{code}.json already exists.")
    save(code, {"_language": name})
    sync()
    print(f"Created languages/{code}.json")


def main(args):
    if args[:1] == ["new"] and len(args) == 3:
        return new(args[1], args[2])
    if args == ["sync"]:
        return sync()
    if args == ["check"]:
        errors = check()
        print("\n".join(errors) or f"All good: {len(codes())} languages, {len(texts(load(SOURCE)))} texts.")
        sys.exit(1 if errors else 0)
    sys.exit(__doc__)


main(sys.argv[1:])
