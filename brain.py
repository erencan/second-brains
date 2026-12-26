#!/usr/bin/env python3
"""Install a second brain, then keep it alive. Python 3.9+, no dependencies.

  python3 brain.py list
  python3 brain.py install darwin ~/notes
  python3 brain.py doctor ~/notes
  python3 brain.py doctor ~/notes --card health.svg

`doctor` only reads your notes. The card holds numbers, never note titles.
"""
import argparse
import datetime as dt
import json
import os
import re
import sys
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent
BRAINS = ROOT / "brains"
RULE_FILES = ("BRAIN.md", "AGENTS.md", "CLAUDE.md")
SPECIAL = {"brain", "agents", "claude", "gemini", "readme", "index", "log"}
WEIGHTS = {"inbox": 25, "orphans": 20, "broken": 15, "stale": 15, "sources": 15, "conflicts": 10}
LABELS = {
    "inbox": "Inbox processed",
    "orphans": "Notes connected",
    "broken": "Links that work",
    "stale": "Reviewed in time",
    "sources": "Sources named",
    "conflicts": "Conflicts settled",
}
DEFAULTS = {"brain": "custom", "inbox": ["inbox"], "inbox_days": 7, "review_days": 180,
            "raw": [], "sourced": [], "links": "notes"}


def front_matter(text):
    """Read the flat `key: value` and `key: [a, b]` subset of YAML that brains use."""
    match = re.match(r"\ufeff?---\r?\n(.*?)\r?\n---[ \t]*(?:\r?\n|$)", text, re.S)
    if not match:
        return {}, text
    data = {}
    for line in match.group(1).splitlines():
        pair = re.match(r"([\w-]+):\s*(.*?)\s*$", line)
        if not pair:
            continue
        key, value = pair.groups()
        value = re.sub(r"\s+#.*$", "", value)
        if value.startswith("[") and value.endswith("]") and not value.startswith("[["):
            data[key] = [v.strip().strip("\"'") for v in value[1:-1].split(",") if v.strip()]
        else:
            data[key] = value.strip("\"'")
    return data, text[match.end():]


def config_from(text):
    meta, _ = front_matter(text)
    config = dict(DEFAULTS)
    for key in DEFAULTS:
        if key in meta:
            config[key] = meta[key]
    for key in ("inbox", "raw", "sourced"):
        if isinstance(config[key], str):
            config[key] = [config[key]] if config[key] else []
    for key in ("inbox_days", "review_days"):
        try:
            config[key] = int(config[key])
        except ValueError:
            raise SystemExit(f"{key} in the brain file must be a whole number, got {config[key]!r}")
    if config["links"] not in ("notes", "index", "off"):
        raise SystemExit("links in the brain file must be notes, index or off")
    return config


def load_config(folder, brain):
    if brain:
        return config_from(brain_file(brain).read_text(encoding="utf-8"))
    for name in RULE_FILES:
        path = folder / name
        if path.is_file():
            text = path.read_text(encoding="utf-8", errors="replace")
            if "brain" in front_matter(text)[0]:
                return config_from(text)
    return dict(DEFAULTS)


def parse_date(value):
    match = re.search(r"\d{4}-\d{2}-\d{2}", str(value or ""))
    if not match:
        return None
    try:
        return dt.date.fromisoformat(match.group())
    except ValueError:
        return None


def links_in(text):
    text = re.sub(r"```.*?```|~~~.*?~~~|`[^`\n]*`", "", text, flags=re.S)
    for target in re.findall(r"(?<!!)\[\[([^\]|#]+)", text):
        yield target.strip()
    for target in re.findall(r"(?<!!)\[[^\]]*\]\(<?([^)>\s]+)>?[^)]*\)", text):
        if not re.match(r"[a-z][a-z0-9+.-]*:|#", target, re.I):
            target = target.split("#")[0].replace("%20", " ")
            if target.lower().endswith(".md"):
                yield target


def in_any(rel, folders):
    return any(rel == f or rel.startswith(f.rstrip("/") + "/") for f in folders)


def scan(folder, raw):
    notes, saved = {}, {}
    for base, dirs, files in os.walk(folder):
        dirs[:] = sorted(d for d in dirs if not d.startswith(".") and d != "node_modules")
        for name in sorted(files):
            path = Path(base) / name
            rel = path.relative_to(folder).as_posix()
            if in_any(rel, raw):
                if not name.startswith("."):
                    saved[rel] = parse_date(name) or dt.date.fromtimestamp(path.stat().st_mtime)
            elif name.lower().endswith(".md") and not path.is_symlink():
                text = path.read_text(encoding="utf-8", errors="replace")
                meta, _ = front_matter(text)
                modified = dt.date.fromtimestamp(path.stat().st_mtime)
                created = parse_date(meta.get("date")) or parse_date(name) or modified
                notes[rel] = {
                    "meta": meta,
                    "links": list(links_in(text)),
                    "created": created,
                    "touched": parse_date(meta.get("reviewed")) or created,
                    "special": path.stem.lower() in SPECIAL,
                }
    return notes, saved


def resolver(notes):
    by_path = {rel.lower(): rel for rel in notes}
    by_stem = {}
    for rel in notes:
        by_stem.setdefault(Path(rel).stem.lower(), rel)

    def resolve(source, target):
        wanted = target.lower()
        if not wanted.endswith(".md"):
            wanted += ".md"
        nearby = os.path.normpath(os.path.join(os.path.dirname(source), wanted)).replace("\\", "/").lower()
        return by_path.get(nearby) or by_path.get(wanted) or (
            None if "/" in wanted else by_stem.get(Path(wanted).stem))
    return resolve


def examine(folder, config, today):
    everything, saved = scan(folder, config["raw"])
    notes = {rel: n for rel, n in everything.items() if not n["special"]}
    waiting = {rel for rel in notes if in_any(rel, config["inbox"])}
    filed = {rel for rel in notes if rel not in waiting}
    resolve = resolver(everything)

    used = " ".join(str(n["meta"].get("source", "")) for n in notes.values())
    unread = {rel: day for rel, day in saved.items() if rel not in used}

    broken, total_links, connected = [], 0, set()
    for rel, note in everything.items():
        if Path(rel).name in RULE_FILES:
            continue
        for target in note["links"]:
            total_links += 1
            found = resolve(rel, target)
            if not found:
                broken.append(f"{rel} -> {target}")
            elif found != rel and (config["links"] == "index" or not (
                    note["special"] or everything[found]["special"])):
                connected.update((rel, found))

    sourced = [rel for rel in sorted(filed) if in_any(rel, config["sourced"])]
    flagged = [rel for rel in sorted(notes) if notes[rel]["meta"].get("conflicts-with")]
    problems = {
        "inbox": [r for r in sorted(waiting)
                  if (today - notes[r]["created"]).days > config["inbox_days"]] +
                 [r for r in sorted(unread) if (today - unread[r]).days > config["inbox_days"]],
        "orphans": sorted(filed - connected) if config["links"] != "off" else [],
        "broken": broken,
        "stale": [r for r in sorted(filed)
                  if (today - notes[r]["touched"]).days > config["review_days"]],
        "sources": [r for r in sourced if str(notes[r]["meta"].get("source") or "unknown").lower() == "unknown"],
        "conflicts": flagged,
    }
    out_of = {
        "inbox": len(notes) + len(saved),
        "orphans": len(filed) if config["links"] != "off" and len(filed) > 1 else 0,
        "broken": total_links,
        "stale": len(filed),
        "sources": len(sourced),
        "conflicts": len(notes),
    }
    checks, points, possible = {}, 0.0, 0
    for key, weight in WEIGHTS.items():
        if not out_of[key]:
            checks[key] = {"health": None, "count": 0, "items": []}
            continue
        health = 1 - len(problems[key]) / out_of[key]
        checks[key] = {"health": round(health * 100), "count": len(problems[key]), "items": problems[key]}
        points += weight * health
        possible += weight
    # Round down so that 100 always means nothing is wrong.
    score = int(points / possible * 100 + 1e-9) if notes or saved else None
    return {"brain": str(config["brain"]), "notes": len(notes), "score": score, "checks": checks}


def report(result, limit=5):
    if result["score"] is None:
        return "No notes yet. Write one, then run this again."
    lines = [f"{result['brain']}: {result['score']}/100 across {result['notes']} notes", ""]
    for key, check in result["checks"].items():
        value = "not used" if check["health"] is None else f"{check['health']}%"
        lines.append(f"  {LABELS[key]:<18} {value:>8}")
        lines += [f"      {item}" for item in check["items"][:limit]]
        if check["count"] > limit:
            lines.append(f"      and {check['count'] - limit} more")
    return "\n".join(lines)


def card(result):
    score = result["score"]
    ring = 2 * 3.14159265 * 78
    rows = []
    for i, (key, check) in enumerate(result["checks"].items()):
        y = 92 + i * 38
        health = check["health"]
        value = "not used" if health is None else f"{health}%"
        rows.append(
            f'<text x="290" y="{y}" class="s">{LABELS[key]}</text>'
            f'<text x="680" y="{y}" class="s" text-anchor="end">{value}</text>'
            f'<rect x="460" y="{y - 10}" width="130" height="8" rx="4" fill="#d5ddd3"/>'
            f'<rect x="460" y="{y - 10}" width="{(health or 0) * 1.3:.0f}" height="8" rx="4" fill="#1f3a2d"/>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 340" role="img" aria-label="Second brain health: {score} out of 100">
<style>text{{font-family:Georgia,'Times New Roman',serif;fill:#1f3a2d}}.s{{font-size:18px}}</style>
<rect width="720" height="340" rx="14" fill="#eef2ec"/>
<circle cx="145" cy="160" r="78" fill="none" stroke="#d5ddd3" stroke-width="14"/>
<circle cx="145" cy="160" r="78" fill="none" stroke="#d9402b" stroke-width="14" stroke-dasharray="{ring * score / 100:.1f} {ring:.1f}" transform="rotate(-90 145 160)"/>
<text x="145" y="177" text-anchor="middle" font-size="50">{score}</text>
<text x="145" y="284" text-anchor="middle" font-size="20">{escape(result["brain"][:22])}</text>
<text x="145" y="308" text-anchor="middle" font-size="15">{result["notes"]} notes</text>
<text x="290" y="48" font-size="22">Second brain health</text>
{"".join(rows)}
</svg>
'''


def names():
    return sorted(p.parent.name for p in BRAINS.glob("*/BRAIN.md"))


def brain_file(name):
    if name not in names():
        raise SystemExit(f"No brain called {name!r}. Choose from: {', '.join(names())}")
    return BRAINS / name / "BRAIN.md"


def install(name, folder):
    source = brain_file(name)
    target = folder / "BRAIN.md"
    if target.exists():
        raise SystemExit(f"{target} already exists. Move it away first; nothing was changed.")
    folder.mkdir(parents=True, exist_ok=True)
    target.write_text(source.read_text(encoding="utf-8"), encoding="utf-8")
    done, skipped = ["BRAIN.md"], []
    for pointer, text in (("AGENTS.md", "Read BRAIN.md in this folder and follow it for every note.\n"),
                          ("CLAUDE.md", "@BRAIN.md\n")):
        if (folder / pointer).exists():
            skipped.append(pointer)
        else:
            (folder / pointer).write_text(text, encoding="utf-8")
            done.append(pointer)
    print(f"Installed {name} in {folder}: {', '.join(done)}")
    for pointer in skipped:
        print(f"Kept your {pointer}. Add this line to it: Read BRAIN.md and follow it for every note.")
    print('Open your agent there and say: "Set up my second brain."')


def main(argv=None):
    parser = argparse.ArgumentParser(description="Install a second brain, then keep it alive.")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("list", help="show every brain")
    p = sub.add_parser("install", help="put a brain in a folder of notes")
    p.add_argument("brain")
    p.add_argument("folder", type=Path)
    p = sub.add_parser("doctor", help="check a folder of notes (read-only)")
    p.add_argument("folder", type=Path)
    p.add_argument("--brain", help="use this brain's rules instead of the folder's own")
    p.add_argument("--card", type=Path, metavar="FILE.svg", help="save a shareable score card")
    p.add_argument("--json", action="store_true")
    p.add_argument("--today", type=dt.date.fromisoformat, default=dt.date.today(), help=argparse.SUPPRESS)
    args = parser.parse_args(argv)

    if args.command == "list":
        for name in names():
            print(f"{name:<16} {front_matter(brain_file(name).read_text(encoding='utf-8'))[0].get('about', '')}")
        return
    folder = args.folder.expanduser()
    if args.command == "install":
        install(args.brain, folder)
        return
    if not folder.is_dir():
        raise SystemExit(f"{folder} is not a folder")
    result = examine(folder, load_config(folder, args.brain), args.today)
    print(json.dumps(result, indent=2, ensure_ascii=False) if args.json else report(result))
    if args.card:
        if result["score"] is None:
            raise SystemExit("No notes yet, so no card was saved.")
        if args.card.suffix.lower() != ".svg":
            raise SystemExit("--card needs a file name ending in .svg")
        args.card.write_text(card(result), encoding="utf-8")
        print(f"Card saved to {args.card}", file=sys.stderr)


if __name__ == "__main__":
    main()
