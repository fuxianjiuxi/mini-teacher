"""离线检查公开教学包。运行 python -B tests/check.py。"""
import json
import re
import sys
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / "tools"))
import lesson

files = {"SKILL.md", "README.md", "LICENSE", "agents/openai.yaml",
         "platforms/universal.txt", "tests/check.py", "tests/scenarios.md",
         "tools/lesson.py", "tools/library.html", "tools/practice.js", "visualization/circle.html",
         "curriculum/sources.md", "questions/circle.md"}
for folder, names in {
    "references": "teaching assessment memory examination quality",
    "templates": "student progress mistakes",
    "knowledge": "primary junior senior dependencies",
    "knowledge/mathematics": "primary junior senior circle bridge",
    "knowledge/science": "ps jp jq jb hp hq hb",
    "knowledge/humanities": "chinese english history geography civics",
    "knowledge/technology": "labs",
    "platforms": "chatgpt claude codex deepseek"
}.items():
    files.update(f"{folder}/{s}.md" for s in names.split())


def packages():
    pages = {f"mini-teacher/{n}": (root / n).read_bytes() for n in files
             if n == "tools/practice.js" or (n != "README.md" and not n.startswith(("tests/", "tools/")))}
    return {"mini-teacher-v5.1.0.zip": pages,
            "mini-library-v5.1.0.zip": {"mini-library.html": lesson.library(*lesson.catalog()).encode(),
                                       "LICENSE": (root / "LICENSE").read_bytes()}}


def check_lessons(edges):
    db, refs = lesson.catalog()
    assert db.keys() == edges.keys()
    labels = ("知识编号 所属学科 教材版本及章节 课程标准要求 学习目标 前置知识 核心概念 通俗解释 "
              "原理与推导 公式与定理 成立条件 生活实例 图形与可视化 基础例题 进阶例题 综合应用 "
              "常见误区 错因分析 解题技巧 举一反三 后续知识 掌握标准 资料来源 核验状态").split()
    for k, item in db.items():
        assert item["question"].strip() and item["answer"].strip() and "## " not in item["answer"], k
        assert "https://" in refs[item["file"]], k
        prefix = "- " + k.split(".")[0] + "　"
        scope = [line for line in refs[item["file"]].splitlines() if line.startswith(prefix)]
        assert len(scope) == 1 and "https://" in scope[0], (k, "缺课标查阅范围")
        assert set(item["before"]) == edges[k] and all(k in db[b]["after"] for b in edges[k])
        if "card" in item:
            card = item["card"]
            assert list(card) == labels and all(card.values()) and card["知识编号"] == k, k
            assert item["status"] == "已核对来源", k
            needed = set(re.findall(r"[PJH][A-Z]\d+\.\d+", card["前置知识"]))
            reachable = set(edges[k])
            pending = list(reachable)
            while pending:
                more = edges[pending.pop()] - reachable
                reachable.update(more)
                pending.extend(more)
            assert needed <= reachable, (k, "备课卡前置缺失", needed - reachable)
        else:
            assert item["status"] == "已核对来源", k
            note = item["evidence"]
            assert re.search(r"\]\(https://[^)]+\)", note) and note not in refs[item["file"]], k
            assert note not in item["question"] and note in lesson.render(k, db), k
    # 单题模式只展示题干，不能依赖学科前言中的常量。
    for code, unit in (("JP2.2", "N/kg"), ("JP2.4", "N/kg"), ("HP1.4", "m/s²"), ("HP2.1", "m/s²")):
        assert f"g＝10 {unit}" in db[code]["question"], code
    assert sum("card" in row for row in db.values()) == 12
    fixed = [row.strip("| ").split(" | ") for row in lesson.read("questions/circle.md").splitlines()
             if row.startswith("| C0")]
    answers = [f"{14//2} cm", f"{2*6}π dm", f"{(10//2)**2}π cm²", f"(4π + {2*4}) cm",
               f"{(5+2)**2-5**2}π m²", f"({12**2} − {4*(12//4)**2}π) cm²",
               f"{Fraction(6**2-4**2,4**2-2**2)} 倍"]
    assert len(fixed) == len(answers)
    for i, (row, answer) in enumerate(zip(fixed, answers), 1):
        assert len(row) == 10 and all(row) and row[:2] == [f"C0{i}", f"D{i}"]
        assert row[2] in db and row[6].startswith(answer+"，"), row
        if i <= 3:
            assert (db[row[2]]["question"], db[row[2]]["answer"]) == (row[3], row[6])
    # 对照题、换题须有可展开的检查依据，课前不能把核对内容混入题干。
    for k, item in db.items():
        answer = item['answer']
        if 'humanities/' in item['file']:
            assert re.fullmatch(r'\*\*听完再讲\*\*　[^\n]+\n\n\*\*换一题\*\*　[^\n]+\n\n\*\*核对\*\*　[^\n]+', answer), k
        assert '**核对**' not in item['question'], k
        if "card" not in item:
            assert "**核对**" in answer, k
        for prompt in re.finditer(r'\*\*(辨错|换题|换一题|再辨分布)\*\*', answer):
            assert '**核对**' in answer[prompt.end():], k
    labs = re.findall(r"lab\('([A-Z]+\d+\.\d+)'", lesson.read("visualization/circle.html"))
    assert len(set(labs)) == len(labs) == 18 and set(labs) <= db.keys()
    assert all(labs.count(code) == 1 for code in ("JM5.4", "JP4.2", "JQ2.2", "JB3.3"))
    assert "license: MIT" in lesson.read("SKILL.md").split("---", 2)[1].splitlines()
    # 单元范围按已学编号圈选，不能把 PM8 整组或其他学段的同名内容当成“圆”。
    subjects = {(v["stage"], v["subject"]) for v in db.values()}
    assert len(subjects) == 26 and len({(v["stage"], v["subject"], v["unit"]) for v in db.values()}) == 95
    assert all("**" not in v["question"] for v in db.values())
    exam = lesson.read("references/examination.md")
    universal = lesson.read("platforms/universal.txt")
    for _, subject in subjects:
        assert subject in exam and subject in universal, subject
    for word in ("随堂小测", "单元小测", "单元正式考试", "月度综合考试", "期中", "期末",
                 "40%", "30%", "20%", "10%", "交卷", "复测", "提示", "未学"):
        assert word in universal and word in exam, word
    for name in ("SKILL.md", "references/examination.md", "platforms/universal.txt"):
        text = lesson.read(name)
        assert all(x in text for x in ("学完", "先复习", "下次", "暂停", "交卷")), name
    html = lesson.library(db, refs)
    assert "/*CATALOG*/" not in html and "/*CIRCLE*/" not in html and html.count("</script>") == 1


def check_exam():
    # 有 Node 时运行网页自身的组卷和评分代码。无浏览器、网络和学生记录依赖。
    import shutil
    import subprocess
    node = shutil.which("node")
    if not node:
        print("跳过资料馆脚本测试，未找到 Node.js")
        return
    db, refs = lesson.catalog()
    source = lesson.library(db, refs)
    parts = [source[source.index(a):source.index(b)] for a, b in [
        ("function practice(k,variant)", "const labIDs="), ("const book=", "async function copyTo("),
        ("const modes=", "const selection="), ("const circlePaper=", "function newInput(")]]
    script = "const [db,refs]=" + json.dumps([db, refs], ensure_ascii=False) + ";\n" + "\n".join(parts) + r"""
const assert=require('node:assert/strict');
assert.equal(Object.keys(games).length,16);
for(const [k,g] of Object.entries(games))assert.ok(db[k] && g.length>=4 && g.slice(2).every(x=>x[0]&&x[1]));
const school=book.flatMap(a=>a.slice(1));
assert.equal(new Set(school).size,12);
assert.ok(book.length===8&&school.every(k=>db[k].stage==='小学' && db[k].subject==='数学' && practice(k,0)));
const seen=new Set(),types=tiers.flatMap(([t,...a])=>a.map(()=>t));
assert.equal(types.length,23);
for(const k of Object.keys(db)){
 const prompts=new Set();
 const covered=!!practice(k,0);
 for(const [v,type] of types.entries()){
  const prompt=variantRequest(k,v);
  assert.ok(prompt.includes(k+' '+db[k].title)&&prompt.includes(type)&&!prompt.includes(db[k].answer));prompts.add(prompt);
  assert.ok(!db[k].evidence||!prompt.includes(db[k].evidence),k);
  const p=practice(k,v);
  if(!covered){assert.equal(p,null);continue}
  assert.ok(p.q&&p.solution&&p.type===type&&!seen.has(p.q));
  assert.deepEqual(p,practice(k,v));seen.add(p.q);
 }
 assert.equal(prompts.size,23);
}
assert.equal(seen.size,920);
const extra=Object.keys(db).filter(k=>practice(k,0));
assert.equal(extra.length,40);
assert.equal(new Set(extra.map(k=>db[k].stage+db[k].subject)).size,26);
for(const v of [NaN,-1,23,1.5,'1'])assert.equal(practice('PM6.2',v),null);
assert.equal(practice('__proto__',0),null);
for(const net of [150,180])for(const weeks of [1,4,16]){
 const plan=studyPlan('PM8.9',weeks,net,new Map([['JM5.4',1],['PM5.5',3]]));
 assert.equal(plan.length,weeks);assert.ok(plan[0].old.includes('JM5.4')&&plan[0].focus.includes('PM8.9'));
 for(const p of plan){
  assert.equal(p.minutes.reduce((a,b)=>a+b),net);assert.equal(p.minutes.length,p.blocks.length);
  assert.equal(net+10*(p.blocks.length-1),net===150?180:220)
 }
}
console.log('OK: 16 activities, 8 units, 920 offline variants, 646 x 23 AI exercise requests');
assert.equal(modes.length,5);
assert.deepEqual(circleKeys,['PM8.7','PM8.8','PM8.9']);
for(const k of Object.keys(db)){
 assert.ok(firstAnswer(k) && !firstAnswer(k).includes('**核对**'),k);
 for(let m=0;m<5;m++){
  const t=examRequest([k],m);
  assert.ok(!db[k].evidence||!t.includes(db[k].evidence),k);
  assert.ok(t.includes(k+' '+db[k].title) && t.includes(modes[m][0]) && !t.includes(db[k].answer),k)
 }
}
assert.ok(!examRequest(circleKeys,1).includes('PM9.4'));
assert.deepEqual(circlePaper.map(p=>p.a),[16/2,314*6/100,314*100/100,(314*8+1600)/100,314*(25-16)/100]);
assert.deepEqual(circlePaper.map(p=>p.answer),[13,28.26,113.04,25.7,62.8]);
assert.equal(numeric(' １８。８４ '),18.84);
assert.equal(numeric(''),null);
assert.equal(paperAnswer('  ',false,true),'');
assert.equal(paperAnswer(' 0 ',false,true),0);
assert.equal(paperAnswer('abc',false,true),undefined);
assert.equal(paperAnswer('abc',true,true),null);
assert.equal(paperAnswer('模拟作答',false,false),'模拟作答');
const tasks=circlePaper.map((q,i)=>({...q,k:circleKeys[[0,1,2,1,2][i]]}));
const retry=(todo)=>examRequest(['PM8.8'],1,practiceTargets(tasks,todo,['',18,'',25.12,'']));
assert.notEqual(retry([1]),retry([3]));
assert.ok(retry([1,3]).includes('整圆的周长') && retry([1,3]).includes('半圆的完整边界'));
assert.ok(!retry([1,3]).includes('25.12') && !retry([1,3]).includes('41.12'));
for(let n=0;n<1024;n++){
 let x=n,earned=0,total=0,missed=[];
 const answers=[4,4,6,4,2].map((points,i)=>{
  const choice=x%4;x=Math.floor(x/4);
  if(choice===2)return null;
  total+=points;
  if(choice===1||choice===3){missed.push(i);return choice===1?0:''}
  earned+=points;return circlePaper[i].a
 });
 assert.deepEqual(gradeCircle(answers),{earned,total,missed})
}
console.log('OK: 646 x 5 exam requests, 1024 grading cases');
"""
    subprocess.run([node, "-"], input=script.encode(), check=True)


def check():
    actual = {p.relative_to(root).as_posix() for p in root.rglob("*")
              if (p.is_file() or p.is_symlink()) and ".git" not in p.relative_to(root).parts}
    archived = {
        "downloads/mini-library-v5.0.0.zip": "8fd7f203d1c0a04695b7113b356ff11736f8634362df36a3645d27f87dcb23c7",
        "downloads/mini-teacher-v5.0.0.zip": "cb0d31d5359cb5f3d903eceb00812c7fd8ad8beb77fe33690ec45897731b5e3b",
        "downloads/mini-library-v4.3.1.zip": "689c72c82b411929042e2167ded64d0c24ab70770ef08ad103aff51a5c241168",
        "downloads/mini-teacher-v4.3.1.zip": "c75aaa1ae3ae55e056293a47c261d6789168c19951a423eceef2da6b8fc24a80",
        "downloads/mini-library-v4.3.0.zip": "4f5343dd41f02be5c8e2e162c2f956728c89c6dc9acb66b691739ac71e238dc1",
        "downloads/mini-teacher-v4.3.0.zip": "d60dd28d6ceaa98ea42d32387993330ffe4b6a619d84a0c279c341dde8f3061c",
        "downloads/mini-library-v4.2.1.zip": "e64e7bb81d2b0ed8e8577d8dd4e6f58264aef5851f97cdaef9ddb05d3c167aef",
        "downloads/mini-teacher-v4.2.1.zip": "54f3b24e84f8561a09ffc0b8e40dc292610ad8010c6ccaecd8de4727958e652c",
        "downloads/mini-library-v4.2.0.zip": "6940d2cb6e100cb379181d20b9c54065b332bb9abcb3109b0b3cd95639b0ea73",
        "downloads/mini-teacher-v4.2.0.zip": "ea405a30212a4348a57e1da7b940efa199c2363e26fb8d3ce794cc6c13991a7f",
        "downloads/mini-library-v4.0.2.zip": "73aad6d3cc7466e2df08afab3e503260d1ced386fc866452238c84df0c843f96",
        "downloads/mini-teacher-v4.0.2.zip": "7f2a797a5f435f5cfd6a6de4a2af64d53f7f5cc7a759b2dea6dfa0074bee0b31",
        "downloads/mini-library-v4.0.0.zip": "5254e28d74df17f9c86907343e64f0f8f2f5509860627c599982c46ddc429af3",
        "downloads/mini-teacher-v3.0.0.zip": "6d4831fcfc2caac4ae89966a64e19776f2650cf5dab684e4a1993dbeefd11d5c",
        "downloads/mini-teacher-v4.0.0.zip": "861a5fb82e6b45e379cad80a463c067b081d879821faf626fab3137f0cd707e7",
    }
    for download, digest in archived.items():
        if download not in actual:
            continue
        actual.remove(download)
        assert (root / download).resolve().is_relative_to(root)
        assert sha256((root / download).read_bytes()).hexdigest() == digest
    downloads = set()
    for name, packaged in packages().items():
        download = "downloads/" + name
        if download not in actual:
            continue
        actual.remove(download)
        assert (root / download).resolve().is_relative_to(root)
        downloads.add(download)
        with ZipFile(root / download) as z:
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
                    assert target in files or target in downloads, (name, link)
        for row in data.splitlines():
            if row.startswith('{"v":'):
                card = json.loads(row)
                assert card["v"] == 2 and card["items"] == []
                assert card["base"] is card["date"] is card["minutes"] is None
                cards.append(card)
    assert len(cards) == 2 and cards[0] == cards[1]
    edges, links = {}, {}
    for stage, prefix, count in [("primary","P",145),("junior","J",270),("senior","H",231)]:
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
    check_lessons(edges)
    check_exam()
    print(f"OK: {len(files)} files, {len(edges)} lessons, {sum(map(len, edges.values()))} prerequisites, "
          f"{sum(map(len, links.values()))} links, 12 cards, 7 fixed questions")


if __name__ == "__main__":
    check()
