# AutoClaw 个人管理系统模板

[![License](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Release](https://img.shields.io/github/v/release/sjmsltx/autoclaw-mgmt-template)](https://github.com/sjmsltx/autoclaw-mgmt-template/releases)
[![Branch](https://img.shields.io/badge/分支-main%2Ffull%20完整版%20·%20lean%20精简版-informational.svg)](#两个分支怎么选)
[![Language](https://img.shields.io/badge/中文-EN-brightgreen.svg)](README_EN.md)

> English version: [README_EN.md](README_EN.md)

一套给 **AutoClaw**（智谱 AutoGLM 团队的桌面 AI 助手，基于 OpenClaw 内核）用户的个人管理体系模板：把 AI 助手日常积累的经验教训组织成**可检索、可自动收集**的东西，而不是散落在 AGENTS.md / MEMORY.md 里越写越臃肿。

## 两个分支怎么选

| 分支 | 形态 | 适合谁 |
|---|---|---|
| `main` / `full` | **完整版**：规 / 序 / 物三维，法典体系四层（宪法 / 法律 / 判例 / 技术），入库走「待确认 → 确认 → 入库」闸门，每周人工提炼、每月审计、每日备份 | 多人协作、对变更合规有要求的场景 |
| **`lean`（推荐个人使用）** | **精简版**：规则（走闸门）+ 经验库（tags 归类，先入库后抽查）+ 序子系统；**每天脚本自动收集候选**，去掉备份与硬分类 | 单人单机，只想要「经验能被下次用上」 |

```bash
git clone https://github.com/sjmsltx/autoclaw-mgmt-template.git
git checkout lean      # 个人使用推荐
git checkout full      # 需要完整体系时
```

## 精简版解决什么问题

完整版的机制没错，但**对单人用户来说，维护成本超过了它拦下的风险**：闸门让条目积压、硬分类会腐化（出现空分类、错放）、每周提炼依赖「人/模型记得去看」。

更要命的是一个隐蔽问题：**AI 写每日日记时，根本想不起来还有这套制度**——于是沉淀链路在最上游就断了。

精简版针对这一点做了三处改动：

| 改动 | 做法 |
|---|---|
| 闸门只留规则级 | 技术经验 `exp.py add` 直接入库 + 记日志，质量靠事后抽查；只有红线 / 规章 / 流程走待确认 |
| 分类改标签 | 经验全部落在 `经验库/`，用 `tags` 归类，不再决定「放哪个文件夹」 |
| **收集自动化** | `collect.py` 每天扫日记，自动补 `## 待入库` 候选表 —— 不依赖任何人记得 |

## 结构

```
管理系统/
├── 00-总则.md              ← 设计取舍 + 三条原则 + 层级
├── 00-索引.md              ← 唯一检索入口
├── 规则/                   ← RULE.C / RULE.L（改前必须确认）
├── 经验库/                 ← EXP.0001+（tags 归类，先入库后抽查）
├── 待确认/                 ← 只收规则级草稿（D-编号）
├── 序子系统/               ← SEQ.*：某类工作分几步做
├── 笔记模板.md             ← 日记模板（固定 `## 待入库` 区块）
├── 维护日志.md
└── 脚本/
    ├── exp.py              ← add / rule / promote / search / stats / log
    └── collect.py          ← 每日候选收集（幂等）
```

## 快速上手（5 步）

1. **复制**：把 `templates/` 整个复制到目标目录（如 `D:\管理系统\`）
2. **改总则**：`00-总则.md` 换成你自己的定位（结构不用动）
3. **搬规则**：把你 AGENTS.md 里的红线 / 规章拆进 `规则/`（`RULE.C` 红线、`RULE.L` 规章）
4. **接收集**：把 `collect.py` 指向你的日记目录（`--notes` 或同目录 `config.json`）
5. **挂定时**：每天下班后跑一次收集（见下），周末说一句「批量确认」

## 每日收集怎么挂

**AutoClaw 内**：新建一个 cron 任务，让助手每天固定时间运行收集脚本并汇报一句；结果会出现在 App 的「定时」面板。

```bash
# 手工 / 系统计划任务
python D:\管理系统\脚本\collect.py --notes D:\管理系统\笔记
```

```jsonc
// 也可以在同目录放 config.json
{ "notes_dir": "D:\\管理系统\\笔记" }
```

**为什么这样设计**：契约只有一个 —— 日记里那个 `## 待入库` 区块名。脚本靠它判断「今天收过没有」，所以它必须出现在条文、模板、脚本三处且完全一致。

## 维护节奏（精简版）

| 时机 | 做什么 | 谁做 |
|---|---|---|
| 每天（自动） | `collect.py` 把候选捞进日记 | 脚本 |
| 周末（一句话） | 「批量确认」→ 助手跑 `exp.py add` 把候选转进经验库 | 助手 |
| 每月（可选） | `exp.py stats` 看规模与标签分布，顺手抽查重复/低质条目 | 助手 |
| 规则改动 | 走 `exp.py rule` → 确认后 `promote` | 人确认 |

> 不再有「每日备份」（代码/知识库已有版本控制）与「每周必提炼」（改成每天自动收集 + 周末批量确认）。

## 隐私说明

本模板不含任何作者的个人信息、真实路径、项目名或密钥；`经验库/EXP.0001` 等示例为通用技术示例。

## License

MIT
