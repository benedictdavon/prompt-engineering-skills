"""Offline checks for the two installable skill bundles."""
import json
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

import yaml

ROOT = Path(__file__).resolve().parent
SKILLS = ("llm-reliability", "prompt-engineering")


def require(ok, where):
    if not ok:
        raise ValueError(str(where))


def check_skill(name):
    folder = ROOT / "skills" / name
    entry = folder / "SKILL.md"
    text = entry.read_text(encoding="utf8")
    head, meta, body = text.split("---", 2)
    info = yaml.safe_load(meta)
    require(not head and info["name"] == name and body.strip(), entry)
    description = info["description"]
    require(isinstance(description, str) and 0 < len(description) <= 1024, entry)
    require(len(text.splitlines()) < 500, entry)
    references = set((folder / "references").glob("*.md"))
    require(references, folder)
    reachable = set()
    pending = [entry]
    while pending:
        file = pending.pop()
        if file in reachable:
            continue
        reachable.add(file)
        for url in re.findall(r"\]\(([^)\s]+)\)", file.read_text(encoding="utf8")):
            link = urlsplit(url)
            if link.scheme or not link.path:
                continue
            target = (file.parent / unquote(link.path)).resolve()
            require(target.is_relative_to(folder) and target.is_file(), (file, url))
            if target.suffix == ".md":
                pending.append(target)
    require(references <= reachable, references - reachable)
    for filename, key, expected in (("evals", "evals", "expected_output"),
                                     ("trigger-queries", "tests", "expected_behavior")):
        src = folder / "evals" / (filename + ".json")
        payload = json.loads(src.read_text(encoding="utf8"))
        rows = payload[key]
        require(payload["skill_name"] == name and rows, src)
        require(len({row["id"] for row in rows}) == len(rows), src)
        if key == "tests":
            require({row["should_trigger"] for row in rows} == {False, True}, src)
        for row in rows:
            require(isinstance(row["should_trigger"], bool), src)
            for field in ("id", "prompt", expected):
                require(isinstance(row[field], str) and row[field].strip(), src)
            if key == "evals":
                require(isinstance(row["must_not"], list) and row["must_not"], src)
        print(name, filename, len(rows))


def main():
    for name in SKILLS:
        check_skill(name)
    for file in ("LICENSE", "README.md"):
        require((ROOT / file).stat().st_size, file)
    notes = list((ROOT / "docs/research").glob("*.md"))
    require(len(notes) >= 8 and all(p.stat().st_size for p in notes), "research notes")
    index = (ROOT / "docs/research/07_research_foundations.md").read_text(encoding="utf8")
    known = set(re.findall(r"(?m)^`\[(S\d{3})\]`", index))
    require(known, "empty source index")
    for file in notes:
        cited = set(re.findall(r"\[(S\d{3})\]", file.read_text(encoding="utf8")))
        require(cited <= known, (file, cited - known))
    print("Static validation passed. No model or CLI discovery ran.")


if __name__ == "__main__":
    main()
