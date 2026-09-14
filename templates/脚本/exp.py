#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""exp.py —— 精简版管理系统工具（经验库 + 规则，无确认闸门）

设计原则：**动作即入库、动作即留痕**。技术经验不需要审批，只有规则级改动才走待确认区。

用法：
  python 脚本/exp.py add "<标题>" --tags 环境,Python --content @草稿.md [--source "2026-01-01/某项目"]
      技术经验直接入库（分配 EXP 编号 + 更新索引 + 记维护日志）
  python 脚本/exp.py rule "<标题>" --cat C|L --content @草稿.md
      规则级改动 → 只落 待确认/ 草稿（D-编号），等人确认
  python 脚本/exp.py promote D-0001
      确认草稿 → 分配 RULE 编号、写入 规则/、更新索引、记日志
  python 脚本/exp.py search <关键词> [--tags 渲染,GIS]
  python 脚本/exp.py stats
  python 脚本/exp.py log <操作> <编号> --note "<备注>"

依赖：仅标准库。Windows 控制台建议先 `chcp 65001`（或直接看输出文件）。
"""
import os, re, sys, json, argparse, datetime

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXP = os.path.join(BASE, "经验库")
RULES = os.path.join(BASE, "规则")
PENDING = os.path.join(BASE, "待确认")
IDX = os.path.join(BASE, "00-索引.md")
EXPIDX = os.path.join(EXP, "00-经验库索引.md")
LOG = os.path.join(BASE, "维护日志.md")
TAGS_HINT = "环境,打包,GUI,渲染,GIS,Agent,安全,编码,Git,测试,性能,文档,流程,学术"


def now(fmt="%Y-%m-%d %H:%M"):
    return datetime.datetime.now().strftime(fmt)


def log(op, code, note="", by="用户"):
    if not os.path.exists(LOG):
        with open(LOG, "w", encoding="utf-8") as f:
            f.write("# 维护日志\n\n> 格式：时间 | 操作 | 编号 | 确认人 | 备注\n\n"
                    "| 时间 | 操作 | 编号 | 确认人 | 备注 |\n|---|---|---|---|---|\n")
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(f"| {now()} | {op} | {code} | {by} | {note} |\n")


def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def write(p, s):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(s)


def safe(s):
    s = s.replace("：", "-").replace("｜", "-").replace("？", "-").replace("＊", "-")
    return re.sub(r'[\\/:*?"<>|]', "_", s).strip()


def content_of(v):
    return read(v[1:]) if v.startswith("@") else v


def nums_in(d, prefix):
    if not os.path.isdir(d):
        return []
    out = []
    for f in os.listdir(d):
        m = re.match(re.escape(prefix) + r"(\d+)", f)
        if m and f.endswith(".md"):
            out.append(int(m.group(1)))
    return out


def next_code(d, prefix, width):
    n = nums_in(d, prefix)
    return f"{prefix}{max(n) + 1 if n else 1:0{width}d}"


def idx_insert(path, row, section=None):
    """把一行插到索引表末尾（表格自动延长）"""
    s = read(path)
    lines = s.split("\n")
    last = None
    for i, ln in enumerate(lines):
        if ln.strip().startswith("|"):
            last = i
    if last is None:
        lines.append(row)
    else:
        lines.insert(last + 1, row)
    write(path, "\n".join(lines))


def cmd_add(a):
    tags = [t.strip() for t in (a.tags or "").split(",") if t.strip()]
    body = content_of(a.content).strip()
    code = next_code(EXP, "EXP.", 4)
    title = safe(a.title)
    fn = f"{code}-{title}.md"
    meta = f"- 标签：{', '.join(tags) if tags else '（待补）'} ｜ 来源：{a.source or '—'} ｜ 入库：{now('%Y-%m-%d')}"
    write(os.path.join(EXP, fn), f"# {code}：{a.title}\n\n{meta}\n\n{body}\n")
    summ = (body.split("\n")[0] or a.title)[:60].lstrip("-* ")
    idx_insert(EXPIDX, f"| {code} | {summ} | {','.join(tags)} |")
    log("新增", code, f"经验入库：{a.title}｜标签 {','.join(tags) or '—'}｜{a.source or '—'}")
    print(f"OK 已入库 {code} -> 经验库/{fn}")
    if not tags:
        print(f"提示：建议补标签（常用：{TAGS_HINT}）")


def cmd_rule(a):
    body = content_of(a.content).strip()
    n = max([int(m.group(1)) for m in
             (re.match(r"D-(\d+)", f) for f in os.listdir(PENDING) if f.endswith(".md")) if m] or [0]) + 1
    code = f"D-{n:04d}"
    cat = "红线" if a.cat.upper() == "C" else "规章"
    write(os.path.join(PENDING, f"{code}-{safe(a.title)}.md"),
          f"# {code}：{a.title}\n\n- 目标：规则-{cat}（RULE.{a.cat.upper()}）｜日期：{now('%Y-%m-%d')}｜状态：待确认\n\n{body}\n")
    log("草稿", code, f"规则级改动待确认：{a.title}（{cat}）")
    print(f"OK 规则草稿已建 {code} -> 待确认/（确认：exp.py promote {code}）")


def cmd_promote(a):
    code = a.code.upper()
    if not code.startswith("D-"):
        code = "D-" + code
    hit = [f for f in os.listdir(PENDING) if f.upper().startswith(code)]
    if not hit:
        sys.exit(f"待确认区没有 {code}")
    md = read(os.path.join(PENDING, hit[0]))
    m = re.search(r"目标：规则-(红线|规章)（RULE\.([CL])）", md)
    if not m:
        sys.exit("草稿头部缺「目标：规则-…（RULE.X）」标注，无法转正")
    letter = m.group(2)
    new = next_code(RULES, f"RULE.{letter}.", 3)
    title = re.sub(r"^#\s*\S+[：:]\s*", "", md.split("\n")[0]).strip()
    body = re.sub(r"^#.*\n\n(- 目标：.*\n)\n?", "", md, count=1)
    fn = f"{new}-{safe(title)}.md"
    write(os.path.join(RULES, fn), f"# {new}：{title}\n\n- 入库：{now('%Y-%m-%d')}｜来源草稿：{code}\n\n{body.strip()}\n")
    os.remove(os.path.join(PENDING, hit[0]))
    idx_insert(IDX, f"| {new} | {title} | `规则/{fn}` |")
    log("确认", new, f"规则入库：{title}（由 {code} 转正）")
    print(f"OK {code} -> {new} 已入库 规则/{fn}")


def cmd_search(a):
    kw = a.keyword.lower()
    tagf = [t.strip().lower() for t in (a.tags or "").split(",") if t.strip()]
    hits = []
    for p in (EXPIDX, IDX, os.path.join(RULES, ""), os.path.join(PENDING, "")):
        if os.path.isdir(p):
            for f in sorted(os.listdir(p)):
                if f.endswith(".md") and f != "README.md":
                    for ln in read(os.path.join(p, f)).split("\n"):
                        if ln.strip().startswith("|") and kw in ln.lower():
                            if tagf and not all(t in ln.lower() for t in tagf):
                                continue
                            hits.append((f, ln.strip()))
        elif os.path.exists(p):
            for ln in read(p).split("\n"):
                if ln.strip().startswith("|") and kw in ln.lower():
                    hits.append((os.path.basename(p), ln.strip()))
    if not hits:
        print(f"未命中：{a.keyword}（可换关键词，或看 经验库/00-经验库索引.md 全表）")
        return
    print(f"命中 {len(hits)} 条：")
    for f, ln in hits:
        print("  " + ln)


def cmd_stats(a):
    def cnt(d, pre):
        return len([f for f in os.listdir(d) if f.startswith(pre)]) if os.path.isdir(d) else 0
    print("=== 库规模 ===")
    print(f"  经验库  {cnt(EXP, 'EXP.')} 条")
    print(f"  规则    {len([f for f in os.listdir(RULES) if f.startswith('RULE.')]) if os.path.isdir(RULES) else 0} 条")
    print(f"  流程SOP {len([os.path.join(dp, f) for dp, dn, fn in os.walk(os.path.join(BASE, '序子系统')) for f in fn if f.startswith('SEQ.')]) if os.path.isdir(os.path.join(BASE, '序子系统')) else 0} 条")
    print(f"  待确认  {len([f for f in os.listdir(PENDING) if f.startswith('D-')]) if os.path.isdir(PENDING) else 0} 条")
    tags = {}
    if os.path.exists(EXPIDX):
        for ln in read(EXPIDX).split("\n"):
            if ln.strip().startswith("| EXP."):
                cells = [c.strip() for c in ln.strip("|").split("|")]
                for t in (cells[-1].split(",") if cells else []):
                    t = t.strip()
                    if t:
                        tags[t] = tags.get(t, 0) + 1
    print("=== 标签分布 ===")
    for t, n in sorted(tags.items(), key=lambda x: -x[1]):
        print(f"  {t}: {n}")
    if not tags:
        print("  （暂无标签，建议用 --tags 标注）")
    week = datetime.datetime.now() - datetime.timedelta(days=7)
    new = 0
    for d, pre in ((EXP, "EXP."), (RULES, "RULE.")):
        if os.path.isdir(d):
            for f in os.listdir(d):
                if f.startswith(pre) and datetime.datetime.fromtimestamp(
                        os.path.getmtime(os.path.join(d, f))) > week:
                    new += 1
    print(f"=== 近 7 天新增：{new} 条 ===")


def cmd_log(a):
    log(a.op, a.code, a.note or "")
    print("OK 已记维护日志")


def main():
    ap = argparse.ArgumentParser(description="精简版管理系统工具（经验库 + 规则）", formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd")
    p = sub.add_parser("add"); p.add_argument("title"); p.add_argument("--tags"); p.add_argument("--content", required=True); p.add_argument("--source")
    p = sub.add_parser("rule"); p.add_argument("title"); p.add_argument("--cat", default="L"); p.add_argument("--content", required=True)
    p = sub.add_parser("promote"); p.add_argument("code")
    p = sub.add_parser("search"); p.add_argument("keyword"); p.add_argument("--tags")
    sub.add_parser("stats")
    p = sub.add_parser("log"); p.add_argument("op"); p.add_argument("code"); p.add_argument("--note")
    a = ap.parse_args()
    {"add": cmd_add, "rule": cmd_rule, "promote": cmd_promote,
     "search": cmd_search, "stats": cmd_stats, "log": cmd_log}.get(a.cmd, lambda x: ap.print_help())(a)


if __name__ == "__main__":
    main()
