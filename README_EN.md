# AutoClaw Personal Management System Template

[![License](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Release](https://img.shields.io/github/v/release/sjmsltx/autoclaw-mgmt-template)](https://github.com/sjmsltx/autoclaw-mgmt-template/releases)
[![Platform](https://img.shields.io/badge/platform-AutoClaw-orange.svg)](https://github.com/openclaw/openclaw)
[![Language](https://img.shields.io/badge/EN-中文-brightgreen.svg)](README.md)

> 中文版：[README.md](README.md)

A personal self-governance system template for **AutoClaw** users (the desktop AI assistant by Zhipu AutoGLM, built on the OpenClaw kernel). It organizes the rules, workflows, and knowledge your AI assistant accumulates into a searchable, maintainable, continuously-growing system — instead of letting them pile up in AGENTS.md / MEMORY.md.

## What problem it solves

Common pain points for AutoClaw users: AGENTS.md grows too long, MEMORY.md becomes a pile of hard-to-find notes, the same mistakes keep happening, experience never gets captured, files get scattered.

This system **layers, numbers, and indexes** everything so your AI assistant can:
- Check **rules** before acting — what's allowed, what's a red line
- Check **workflows** when given a task — how many steps, what each step does
- Check **assets** when looking for something — where knowledge/files live, how to reuse them
- Auto-update weekly, auto-audit monthly, auto-backup daily

## Core concepts: three dimensions

| Dimension | Subsystem | Answers | Directory |
|---|---|---|---|
| Rules (规) | Codex system | What's allowed / red lines | `法典体系/` |
| Workflows (序) | SOP system | How to do it / how many steps | `序子系统/` |
| Assets (物) | Knowledge base + archive | Where things are / how to reuse | `知识库/`, `归档/` |

Relationship: **rules set boundaries, workflows define methods, assets hold resources**. When given a task, the AI checks workflows (method) → cross-references rules (boundaries) → reuses assets (resources).

## Directory structure

```
D:\management-system\            ← your system root (customizable)
├── 00-总则.md                   ← what/how/why + five principles + hierarchy
├── 00-全局索引.md               ← global search entry
├── 法典体系/                    ← rules
│   ├── 00-法典总目录.md
│   ├── 宪法/ 法律/ 判例库/ 技术库/
│   └── 维护日志.md
├── 序子系统/                    ← workflows
│   ├── 00-序总目录.md
│   └── 开发类/ 调研类/ 文件创造类/ 管理类/
├── 知识库/                      ← assets
├── 归档/                        ← assets (history)
├── 检索.py                      ← global search script
└── 备份.py                      ← auto-backup script
```

## Quick start (5 steps)

1. **Copy**: copy the entire `templates/` directory to your target location (e.g. `D:\management-system\`)
2. **Build the charter**: edit `00-总则.md`, fill in your own system positioning
3. **Legislate**: split your AGENTS.md rules into the four layers (constitution / law / precedent / tech)
4. **Build workflows**: turn your recurring work into SOPs under `序子系统/`
5. **Run scripts**: edit the paths in `检索.py` / `备份.py`, set up search and auto-backup

## Maintenance

| Mechanism | Frequency | What it does |
|---|---|---|
| Weekly update | Every Sunday | Extract new lessons from daily notes → pending area → confirm → ingest |
| Monthly audit | 1st of each month | Index integrity, dedup, expiry cleanup |
| Daily backup | Every day | Mirror backup to target drive |

> Maintenance can be automated with AutoClaw's cron jobs (see notes in `templates/`).

## Privacy

This template contains no author personal info, real paths, project names, or keys. Examples under `examples/` are already sanitized, for format demonstration only.

## License

MIT
