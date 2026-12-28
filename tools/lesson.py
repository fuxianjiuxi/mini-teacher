"""只读查课。python -B -X utf8 tools/lesson.py 圆的面积"""
import json
import re
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]
stages = {"primary": "小学", "junior": "初中", "senior": "高中"}
heading = re.compile(r"^##(#?) ([A-Z]+\d+\.\d+) (.+)$", re.M)


def read(name):
    return (root / name).read_text(encoding="utf-8")


def catalog():
    data, sources = {}, {}
    circle = {}
    for line in read("questions/circle.md").splitlines():
        if line.startswith("| C0"):
            parts = line.strip("| ").split(" | ")
            circle.setdefault(parts[2], (parts[3], parts[6]))
    for stage, label in stages.items():
        for line in read(f"knowledge/{stage}.md").splitlines():
            if line.startswith("## "):
                subject = line[3:].strip()
            if not re.match(r"^\| [A-Z]", line):
                continue
            code, unit, title, before, related = map(str.strip, line.strip("|").split("|"))
            assert code not in data, code
            data[code] = dict(stage=label, subject=subject, unit=unit, title=title,
                              before=[] if before == "—" else before.split(", "),
                              related=[] if related == "—" else related.split(", "), after=[],
                              status="仅索引")
    for code, row in data.items():
        for prev in row["before"]:
            data[prev]["after"].append(code)
    for path in sorted((root / "knowledge").glob("*/*.md")):
        name = path.relative_to(root).as_posix()
        text = read(name)
        matches = list(heading.finditer(text))
        assert matches, name
        preface = text[:matches[0].start()].strip()
        preface, _, details = preface.partition("### 逐项核对")
        verified = {}
        for k, note in re.findall(r"^- ([PJH][A-Z]\d+\.\d+)　(.+)$", details, re.M):
            assert k not in verified and k in data and "https://" in note, (name, k)
            verified[k] = note
        preface = preface.strip()
        if "### 依据与边界" in text:
            preface += "\n\n" + text.split("### 依据与边界", 1)[1].strip()
        if path.stem == "circle":
            preface = read("curriculum/sources.md").split("## 其他科目")[0]
        sources[name] = preface
        for i, match in enumerate(matches):
            extra, code, title = match.groups()
            row = data[code]
            assert row["title"] == title.strip(), (code, title, row["title"])
            end = matches[i + 1].start() if i+1 < len(matches) else len(text)
            block = text[match.end():end].split("### 依据与边界")[0].strip()
            if extra or code in circle:
                assert "card" not in row, code
                fields = [line[1:-1].split("|", 1) for line in block.splitlines()
                          if line.startswith("|") and line.endswith("|")][2:]
                row["card"] = {key.strip(): val.strip() for key, val in fields}
                row["detail"] = name
                row["status"] = row["card"]["核验状态"].split(" · ")[0]
                if extra:
                    continue
                row["question"], row["answer"] = circle[code]
            else:
                assert "question" not in row, code
                q, a = block.split("\n\n", 1)
                row["question"] = re.sub(r"^\*\*[^*]+\*\*\s*", "", q)
                row["answer"] = a.strip()
                if code in verified:
                    assert "card" not in row, code
                    row["evidence"] = verified.pop(code)
                    row["status"] = "已核对来源"
                elif "card" not in row:
                    row["status"] = "待核验"
            row["file"] = name
        assert not verified, (name, "未匹配的核验记录", list(verified))
    return data, sources


def render(code, data):
    item = data[code]
    lines = [f'{code} {item["stage"]}{item["subject"]} · {item["title"]} · {item["status"]}',
             item["question"], item["answer"]]
    if "evidence" in item:
        lines.append("本题依据与解析　" + item["evidence"])
    for key, value in item.get("card", {}).items():
        lines.append(f"{key}　{value}")
    for field, label in [("before", "建议前置"), ("after", "后续"), ("related", "可选联系")]:
        if item[field]:
            lines.append(label+"　"+"、".join(k+" "+data[k]["title"] for k in item[field]))
    files = [item["file"]]
    if "detail" in item:
        if item["detail"] == item["file"]:
            files.extend(["curriculum/sources.md", "questions/circle.md", "visualization/circle.html"])
        else:
            files.append(item["detail"])
    lines.append("备课资料　"+"、".join(files))
    return "\n".join(lines)


def library(data, sources):
    def encode(value):
        return json.dumps(value, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    return (read("tools/library.html").replace("/*CATALOG*/", encode([data, sources]))
            .replace("/*CIRCLE*/", encode(read("visualization/circle.html")))
            .replace("/*PRACTICE*/", read("tools/practice.js")))


if __name__ == "__main__":
    db, refs = catalog()
    query = " ".join(sys.argv[1:]).strip()
    if query == "--html":
        print(library(db, refs))
    elif query.upper() in db:
        print(render(query.upper(), db))
    elif query:
        results = [k for k, v in db.items() if query == v["title"]] or [
            k for k, v in db.items() if query.upper() in k or
            query in v["stage"]+v["subject"]+v["unit"]+v["title"]]
        if len(results) == 1:
            print(render(results[0], db))
        elif results:
            for k in results:
                print(k, db[k]["stage"], db[k]["subject"], db[k]["title"])
        else:
            print("没有匹配的学习点。按题面讲解，保留编号为空。")
    else:
        print("请输入学习点编号或关键词，如 PM8.9 或 圆的面积。")
