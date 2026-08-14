# -*- coding: utf-8 -*-
"""
检索.py - 个人管理系统全局检索脚本

用法：python 检索.py <关键词1> [关键词2] ...
使用前：把 BASE 改成你的系统根目录
"""
import os, sys, json, re

BASE = r"D:\管理系统"   # TODO: 改成你的系统根目录


def load_law():
    """法典总目录 + 判例库登记表（编号 + 摘要）"""
    out = []
    files = [
        os.path.join(BASE, '法典体系', '00-法典总目录.md'),
        os.path.join(BASE, '法典体系', '判例库', 'README.md'),
        os.path.join(BASE, '法典体系', '技术库', '00-技术库总索引.md'),
    ]
    for p in files:
        if not os.path.exists(p):
            continue
        for line in open(p, encoding='utf-8'):
            t = line.strip()
            if not t.startswith('|') or '---' in t:
                continue
            cells = [c.strip() for c in t.strip('|').split('|')]
            if cells and re.match(r'(LAW|TECH)\.', cells[0]):
                out.append({'库': '法典', '编号': cells[0],
                            '摘要': cells[1] if len(cells) > 1 else '', '路径': p})
    return out


def load_know():
    """知识库索引 JSON（如用 indexer 生成过）"""
    p = os.path.join(BASE, '知识库', '知识库_索引.json')
    if not os.path.exists(p):
        return []
    data = json.load(open(p, encoding='utf-8'))
    notes = data if isinstance(data, list) else data.get('notes', [])
    out = []
    for n in notes:
        title = n.get('title', '')
        out.append({'库': '知识库', '编号': title[:20],
                    '摘要': title, '路径': n.get('path', '')})
    return out


def main():
    kws = sys.argv[1:]
    if not kws:
        print('用法：python 检索.py <关键词> [...]')
        return
    entries = load_law() + load_know()
    scored = []
    for e in entries:
        text = e['编号'] + e['摘要'] + e['路径']
        hits = [k for k in kws if k in text]
        if hits:
            scored.append((len(hits), e, hits))
    scored.sort(key=lambda x: -x[0])
    print(f'=== 检索 "{", ".join(kws)}" · 命中 {len(scored)} 条 ===')
    for n, e, hits in scored[:30]:
        print(f"[{e['库']}] {e['编号']}")
        print(f"  摘要: {e['摘要']}")
        print(f"  路径: {e['路径']}")
        print(f"  命中: {', '.join(hits)}")


if __name__ == '__main__':
    main()
