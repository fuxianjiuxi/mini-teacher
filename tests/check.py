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
    return {"mini-teacher-v6.3.0.zip": pages,
            "mini-library-v6.3.0.zip": {"mini-library.html": lesson.library(*lesson.catalog()).encode(),
                                       "LICENSE": (root / "LICENSE").read_bytes()}}


queries = {
    "半斤苹果的三分之二是几斤": ["PM5.5"],
    "为什么除以一个分数要乘它的倒数": ["PM5.6"],
    "两个数的比怎么化成最简单的整数比": ["PM6.1"],
    "奖金按二比三分怎么分": ["PM6.2"],
    "40个人有8个人戴眼镜，戴眼镜的占百分之几": ["PM6.3"],
    "先涨价再打九折要怎么算": ["PM6.4"],
    "连续奇数加起来为什么是平方数": ["PM7.7"],
    "已经知道直径怎么找半径": ["PM8.7"],
    "自行车轮子滚一圈能走多远": ["PM8.8"],
    "要铺满一个圆形花坛需要多少草皮": ["PM8.9"],
    "北偏西三十度的反方向怎么写": ["PM9.5"],
    "饼图里每块对应的人数怎么算": ["PM10.4"],
    "长方形长5厘米宽3厘米，求周长和面积": ["PM8.5"],
    "分母不一样的分数怎么相加": ["PM5.4"],
    "英语过去式怎么变": ["PE3.4"],
    "怎么把主动句改成被动句": ["JE2.7"],
    "2x加3等于11怎么解": ["JM3.1"],
    "电压不变，电阻增加一倍，电流怎么变": ["JP4.4"],
    "化学方程式左右原子个数不一样怎么办": ["JQ2.2"],
    "初中植物怎么靠阳光制造养料": ["JB2.5"],
    "地图上等高线越密山坡越陡吗": ["JG1.4"],
    "怎么找出句子里的语病": ["JC1.4"],
    "集合的并集怎么求": ["HM1.1"],
    "高中文言文怎么断句": ["HC2.2"],
    "三角形的面积怎么求": [], "第三页倒数第二行是什么意思": [],
    "先涨两成再打八折会回到原价吗": ["PM6.4"],
    "两个班参加的人一样多，参加率就一样吗": ["PM6.3"],
    "圆桌围一圈花边要多长": ["PM8.8"],
    "圆形桌布有多大": ["PM8.9"],
    "外角125度，另一个角是55度吗": ["JM5.4"],
    "并联电路断掉一条支路，另一盏灯还亮吗": ["JP4.2"],
    "圆桌要买多少材料？": ["PM8.8", "PM8.9"],
    "ＰＭ８．９": ["PM8.9"],
    "教我初中光合作用": ["JB2.5"],
    "高中光合作用": ["HB1.5"],
    "英语故事": ["PE4.1", "JE4.1", "HE3.1"],
    "为什么图书角一次只能借一本书": ["PD1.3"],
    "小车按指令重复执行四次": ["PT1.3"],
    "温室灯什么时候亮": ["JT1.3"],
    "如何给古文加标点": ["HC2.2"],
    "我的画给别人展览就转让著作权了吗": ["HD2.3"],
    "为什么南北半球季节相反": ["HG1.2"],
    "古代科举怎么选人": ["HH2.2"],
    "摩尔浓度应该怎么算": ["HQ1.4"],
    "什么是等位基因": ["HB2.1"],
    "PM999.999": [], "今天要带雨伞吗": [],
}


def check_lessons(edges):
    db, refs = lesson.catalog()
    assert db.keys() == edges.keys()
    assert len(lesson.aliases) == len(db) and set(lesson.aliases) == set(db)
    assert lesson.confirm_query in lesson.read("tools/library.html")
    for question, expected in queries.items():
        assert lesson.search(question, db) == expected, question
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
    assert len(set(labs)) == len(labs) == 19 and set(labs) <= db.keys()
    assert all(labs.count(code) == 1 for code in ("PM6.4", "JM5.4", "JP4.2", "JQ2.2", "JB3.3"))
    assert "license: MIT" in lesson.read("SKILL.md").split("---", 2)[1].splitlines()
    # 单元范围按已学编号圈选，不能把 PM8 整组或其他学段的同名内容当成“圆”。
    subjects = {(v["stage"], v["subject"]) for v in db.values()}
    assert {(v["stage"], v["subject"]) for v in db.values() if "clues" in v} == subjects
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
        ("function searchLessons(", "function filter(pick)"), ("const englishStories=", "const enSynth="),
        ("const clips=new Map()", "const drafts=new Map()"),
        ("const modes=", "const selection="), ("const circlePaper=", "function newInput("), ("function readPaper(", "function clearResume(")]]
    script = "const [db,refs,queries]=" + json.dumps([db, refs, queries], ensure_ascii=False) + ";\n" + "\n".join(parts) + r"""
const assert=require('node:assert/strict');
const ids=Object.keys(db);
assert.equal(Object.keys(englishStories).length,6);
assert.equal(englishMode({heard:true}),'听后作答');
for(const s of [{},{heard:true,read:true},{heard:true,translated:true},{heard:true,tried:true}])assert.ok(englishMode(s).includes('不计听力分'));
const card=['mini-exam/1',false,0,1,1,[['PM6.2','5',false,true]]];
assert.ok(readPaper(JSON.stringify(card)));
for(const invalid of [null,{},[...card,1],['mini-exam/1',false,23,1,1,card[5]],
 [...card.slice(0,5),[...card[5],...card[5]]],[...card.slice(0,5),[['__proto__','',true,false]]],
 [...card.slice(0,5),[['PM6.2','',true,0]]]])assert.ok(!readPaper(JSON.stringify(invalid)));
for(const [q,expected] of Object.entries(queries))assert.deepEqual(searchLessons(q),expected,q);
assert.deepEqual(searchLessons('圆桌要买多少材料？',['PM8.9']),['PM8.9']);
clips.set('PM6.4',{type:'教材原文',text:'摘录甲'});
clips.set('PM6.3',{type:'AI 摘要',text:'摘要乙'});
assert.ok(attachText(['PM6.4'],true).includes('摘录甲')&&!attachText(['PM6.4'],true).includes('摘要乙'));
assert.equal(attachText(['PM6.3','PM6.4'],true),'');
assert.equal(attachText(['PM8.9'],true),'');
assert.ok(!examRequest(['PM6.4'],1).includes('摘录甲'));
for(const [k,v] of Object.entries(db)){
 assert.deepEqual(searchLessons(k.toLowerCase()),[k]);
 for(let i=0;i<coaching.length;i++){
  if(v.evidence){
   const link=sourceOnly(k);
   assert.ok(link.includes('](https://')&&link.endsWith(')')&&!link.includes(') · '),k)
  }
  const t=followUp({k,q:v.question},i);
  assert.ok(t?.q && t.check && t.q!==v.question && !t.q.includes('**核对**'),k);
 }
}
const task=practice('PM6.4',0);
assert.notEqual(followUp({k:'PM6.4',q:task.q},0).q,task.q);
assert.equal(Object.keys(games).length,16);
for(const [k,g] of Object.entries(games))assert.ok(db[k] && g.length>=4 && g.slice(2).every(x=>x[0]&&x[1]));
const school=book.flatMap(a=>a.slice(1));
assert.equal(new Set(school).size,12);
for(const k of school){
 const p={k,q:db[k].question}, used=new Set();
 assert.equal(steps[k].length,3);
 const pathways=new Set([1,2,3,4].map(i=>followUp(p,i).q));
 assert.ok(pathways.size>=3,k);
 for(const i of [1,2,3,4]){
  const a=followUp(p,i,used);assert.ok(a&&!used.has(a.q)&&!extraTopic(k,a.q),k);used.add(a.q);
  const b=followUp(p,i,used);assert.ok(b&&!used.has(b.q)&&!extraTopic(k,b.q),k);used.add(b.q)
 }
}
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
assert.equal(seen.size,1150);
const extra=Object.keys(db).filter(k=>practice(k,0));
assert.equal(extra.length,50);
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
console.log('OK: 16 activities, 8 units, 1150 offline variants, 646 x 23 AI exercise requests');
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
const focus=practiceTargets(tasks,[3],['',18,'',25.12,''],[0,0,0,2])[0];
assert.ok(focus.includes('概念或前置')&&!focus.includes('25.12'));
console.log('OK: query parity, scoped textbook excerpts, 646 x 5 targeted follow-ups');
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
        "downloads/mini-library-v6.2.0.zip": "aaff2395262d4fa5d4ef6e5080bc1bc15876f174f3c7c592694f5e275334b6d1",
        "downloads/mini-teacher-v6.2.0.zip": "db0de5fb04dafa436328441581ee4d44407864f331157dc76f8fd596c645407d",
        "downloads/mini-library-v6.1.0.zip": "cdba1805d7acdcb1cfda7ca6d690a07c746036e0a162a1786cf6a389822b9195",
        "downloads/mini-teacher-v6.1.0.zip": "1f60b64a23a9c95fdd6b486fa659fdfb73f8fd447cd854b20341efef67d37963",
        "downloads/mini-library-v6.0.1.zip": "dae69a905350162523790a9dea26282666ab1686655f3027607c637c3fd9d3ab",
        "downloads/mini-teacher-v6.0.1.zip": "ed8ccf0a834d480a1742625e7f5a6c9247cf8dcfd416eeb42ec44da69155a296",
        "downloads/mini-library-v6.0.0.zip": "8ff46257983191e4d546be3890fb9d2da24fea8a2f846aae2d62cba8fc67b950",
        "downloads/mini-teacher-v6.0.0.zip": "90123d0e3b40beac3df7580887c31d03122381f4da02e8607b595e26e7f8ee63",
        "downloads/mini-library-v5.1.0.zip": "49e69746c41af85d67829743f278bf6dd026861721640766098b7ce757e868a6",
        "downloads/mini-teacher-v5.1.0.zip": "00bf3e3379050478350c9518f5bd3c91d08f46d417a6f4749b99adb2778b12dd",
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
