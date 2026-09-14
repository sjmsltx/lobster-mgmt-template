#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""collect.py —— 每日候选收集（精简版管理体系的关键机制）

解决的问题：**AI 写日记时想不起还有管理制度**。
做法：把「收集」从「靠记得」改成「脚本每天跑」——扫描当天日记，自动补一张 `## 待入库` 候选表。
脚本纯机械、零模型调用、幂等（同一天重复跑不会写第二次）。

用法：
  python 脚本/collect.py                      # 收集今天的日记
  python 脚本/collect.py --notes D:\notes     # 指定笔记目录
  python 脚本/collect.py --list               # 列出所有笔记里待处理的候选（周末批量确认用）
  python 脚本/collect.py --dry-run            # 只看会写什么，不落盘
  python 脚本/collect.py --days 2             # 今天没有笔记时，回看几天

约定：`## 待入库` 是唯一区块名，条文 / 模板 / 脚本三处必须一致（改名会让收集静默失效）。
配置：同目录下可放 config.json —— {"notes_dir": "D:\\notes", "rules_zone": "D:\\管理系统"}

退出码：0 = 已收集或已存在；2 = 找不到日记（cron 可据此提醒）
"""
import os, re, sys, json, argparse, datetime

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SECTION = "## 待入库"
# 必须是「独立成行的标题」才算已有区块——用 `in` 判断会被正文里提到「## 待入库」的句子误判成已有
SECTION_RE = re.compile(r"^##\s*待入库\s*$", re.M)
KEYWORDS = ["教训", "经验", "坑", "根因", "结论", "复用", "修复", "关键", "注意",
            "陷阱", "silently", "绕过", "绕开", "别再", "下次", "避免", "重要", "要命"]
RULE_HINTS = ["以后", "一律", "必须", "禁止", "规矩", "原则", "红线", "规则", "规范", "不准", "切忌"]


def cfg():
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "config.json")
    if os.path.exists(p):
        try:
            # 用 utf-8-sig：Windows 工具（PowerShell Out-File 等）写出的 JSON 常带 BOM，
            # 用 utf-8 读会残留 \ufeff 导致 json 解析失败且被 except 静静吞掉
            return json.load(open(p, encoding="utf-8-sig"))
        except Exception as e:
            print(f"WARN config.json 解析失败（{e}），改用默认笔记目录")
    return {}


def pick_note(notes_dir, days):
    today = datetime.date.today()
    for i in range(0, days + 1):
        d = today - datetime.timedelta(days=i)
        p = os.path.join(notes_dir, d.strftime("%Y-%m-%d.md"))
        if os.path.exists(p):
            return p, i
    return None, None


def candidates(text):
    """抽取候选：带关键词的列表项 / 表格行，按最近的小标题分组"""
    out, head, seen = [], "（未分节）", set()
    for ln in text.split("\n"):
        if re.match(r"^#{2,4}\s", ln):
            head = ln.strip("# ").strip()[:24]
            continue
        if re.match(r"^##\s*待入库", ln):
            break
        s = ln.strip()
        if not s or s.startswith("|") and re.match(r"^\|[\s\-:|]+\|$", s):
            continue
        is_item = bool(re.match(r"^([-*+]\s+|\d+\.\s+|\|\s*\S)", s))
        if not is_item:
            continue
        if not (any(k in s for k in KEYWORDS) or any(k in s for k in RULE_HINTS)):
            continue
        clean = re.sub(r"^([-*+]\s+|\d+\.\s+)", "", s).strip(" |")
        clean = re.sub(r"\*\*|`", "", clean)
        if len(clean) < 8:
            continue
        key = clean[:20]
        if key in seen:
            continue
        seen.add(key)
        kind = "规则" if any(k in clean for k in RULE_HINTS) else "经验"
        out.append((clean[:70], kind, head))
        if len(out) >= 12:
            break
    return out


def build_block(rows, note_name):
    head = [SECTION,
            f"> 由 collect.py 于 {datetime.datetime.now().strftime('%Y-%m-%d %H:%M')} 自动收集（**只收集，不入库**）。",
            "> 确认时对助手说「批量确认」；不想入库的删掉本表对应行即可。",
            "",
            "| 候选条目 | 类型 | 来源 |",
            "|---|---|---|"]
    body = [f"| {r[0]} | {r[1]} | {r[2]} |" for r in rows]
    return "\n".join(head + body) + "\n"


def main():
    c = cfg()
    ap = argparse.ArgumentParser()
    ap.add_argument("--notes", default=c.get("notes_dir") or os.path.join(BASE, "memory"))
    ap.add_argument("--days", type=int, default=2)
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    nd = a.notes

    if a.list:
        if not os.path.isdir(nd):
            sys.exit(f"笔记目录不存在：{nd}")
        found = 0
        for f in sorted(os.listdir(nd), reverse=True):
            if not f.endswith(".md"):
                continue
            s = open(os.path.join(nd, f), encoding="utf-8-sig").read()
            if SECTION_RE.search(s):
                after = s.split(SECTION)[1] if SECTION in s else ""
                rows = len([l for l in after.split("\n") if l.strip().startswith("|") and "候选条目" not in l and "---" not in l])
                print(f"  {f}：待入库候选约 {rows} 行")
                found += 1
        print(f"共 {found} 篇笔记带 {SECTION} 区块（周末批量确认时看这些）")
        return

    if not os.path.isdir(nd):
        sys.exit(f"笔记目录不存在：{nd}（用 --notes 指定，或建 config.json）")
    note, back = pick_note(nd, a.days)
    if not note:
        print(f"NO_NOTE 最近 {a.days} 天没有日记（目录：{nd}）")
        sys.exit(2)
    text = open(note, encoding="utf-8-sig").read()
    name = os.path.basename(note)
    if SECTION_RE.search(text):
        print(f"SKIP {name} 已有 {SECTION} 区块，无需重复收集")
        return
    rows = candidates(text)
    if not rows:
        print(f"SKIP {name} 未发现候选经验（关键词命中 0 条）")
        return
    block = build_block(rows, name)
    if a.dry_run:
        print(f"DRY-RUN 将向 {name} 追加：\n{block}")
        return
    with open(note, "a", encoding="utf-8") as f:
        f.write("\n" + block)
    tip = f"（注意：该笔记是 {back} 天前的，今天还没写日记）" if back else ""
    print(f"OK {name} 已追加 {SECTION} 候选 {len(rows)} 条{tip}")
    for r in rows:
        print(f"   - [{r[1]}] {r[0]}")


if __name__ == "__main__":
    main()
