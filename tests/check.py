"""离线检查公开教学包。运行 python -B tests/check.py。"""
import json
import re
from pathlib import Path
from zipfile import ZipFile

root = Path(__file__).resolve().parents[1]
files = {"SKILL.md", "README.md", "LICENSE", "agents/openai.yaml",
         "platforms/universal.txt", "tests/check.py", "tests/scenarios.md"}
for folder, names in {
    "references": "teaching assessment memory examination quality",
    "templates": "student progress mistakes",
    "knowledge": "primary junior senior dependencies",
    "platforms": "chatgpt claude codex deepseek"
}.items():
    files.update(f"{folder}/{s}.md" for s in names.split())


def check():
    actual = {p.relative_to(root).as_posix() for p in root.rglob("*")
              if (p.is_file() or p.is_symlink()) and ".git" not in p.relative_to(root).parts}
    download = "downloads/mini-teacher-v3.0.0.zip"
    if download in actual:
        actual.remove(download)
        assert (root / download).resolve().is_relative_to(root)
        with ZipFile(root / download) as z:
            packaged = {f"mini-teacher/{n}": (root / n).read_bytes() for n in files
                        if n != "README.md" and not n.startswith("tests/")}
            assert len(z.namelist()) == len(packaged) and set(z.namelist()) == packaged.keys()
            assert all(z.read(k) == data for k, data in packaged.items())
    assert actual == files, actual ^ files
    cards = []
    for name in sorted(files):
        path = root / name
        assert not path.is_symlink() and path.resolve().is_relative_to(root), name
        data = path.read_text(encoding="utf-8")
        assert data.strip() and "\0" not in data, name
        assert not re.search(r"[A-Za-z]:[\\/](?!/)|\b1[3-9]\d{9}\b|gh[pousr]_[A-Za-z0-9]{20,}", data), name
        if name.endswith(".md"):
            for link in re.findall(r"\]\(([^)]+)\)", data):
                if not link.startswith("https://"):
                    target = (path.parent / link).resolve().relative_to(root).as_posix()
                    assert target in files, (name, link)
        for row in data.splitlines():
            if row.startswith('{"v":'):
                card = json.loads(row)
                assert card["v"] == 2 and card["items"] == []
                assert card["base"] is card["date"] is card["minutes"] is None
                cards.append(card)
    assert len(cards) == 2 and cards[0] == cards[1]
    edges, links = {}, {}
    for stage, prefix, count in [("primary","P",141),("junior","J",266),("senior","H",227)]:
        rows = (root / "knowledge" / (stage+".md")).read_text(encoding="utf-8").splitlines()
        before = len(edges)
        for row in rows:
            if not re.match(r"^\| [A-Z]", row):
                continue
            key, unit, title, required, related = map(str.strip, row.strip("|").split("|"))
            assert re.fullmatch(prefix+r"[A-Z]\d+\.\d+", key) and unit and title
            assert key not in edges, key
            edges[key] = set() if required == "—" else set(required.split(", "))
            links[key] = set() if related == "—" else set(related.split(", "))
        assert len(edges) - before == count
    assert set().union(*links.values()) <= edges.keys()
    seen = set()
    while len(seen) < len(edges):
        ready = {key for key in edges if edges[key] <= seen} - seen
        assert ready, "前置关系有缺失或循环"
        seen |= ready
    print(f"OK: {len(files)} files, {len(edges)} topics, {sum(map(len, edges.values()))} prerequisites")


if __name__ == "__main__":
    check()
