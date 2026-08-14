# AutoClaw 个人管理系统模板

[![License](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Release](https://img.shields.io/github/v/release/sjmsltx/autoclaw-mgmt-template)](https://github.com/sjmsltx/autoclaw-mgmt-template/releases)
[![Platform](https://img.shields.io/badge/platform-AutoClaw-orange.svg)](https://github.com/openclaw/openclaw)
[![Language](https://img.shields.io/badge/中文-EN-brightgreen.svg)](README_EN.md)

> English version: [README_EN.md](README_EN.md)

一套给 **AutoClaw**（智谱 AutoGLM 团队的桌面 AI 助手，基于 OpenClaw 内核）用户的个人自治管理体系模板。用「规 / 序 / 物」三维结构，把 AI 助手日常积累的经验教训，组织成一个可检索、可维护、可持续沉淀的体系——而不是散落在 AGENTS.md / MEMORY.md 里越来越臃肿。

## 它解决什么问题

AutoClaw 用户常见痛点：AGENTS.md 越写越长、MEMORY.md 记一堆东西找不到、每次踩坑重蹈覆辙、经验不沉淀、文件乱放。

这套体系把内容**分层、编号、索引**，让 AI 助手能：
- 干活前查「规」——什么该做、什么红线
- 接到任务查「序」——这类事分几步做
- 找东西查「物」——知识、文件在哪、怎么复用
- 每周自动更新、每月自动审计、每天自动备份

## 核心概念：规 / 序 / 物 三维

| 维度 | 子系统 | 回答什么 | 目录 |
|---|---|---|---|
| 规 | 法典体系 | 能不能做 / 红线在哪 | `法典体系/` |
| 序 | 序子系统 | 怎么做 / 分几步 | `序子系统/` |
| 物 | 知识库 + 归档 | 东西在哪 / 怎么复用 | `知识库/`、`归档/` |

三者关系：**规管边界，序管方法，物管资产**。AI 接到任务先查序（方法）→ 对照规（红线）→ 复用物（资产）。

## 目录结构

```
D:\管理系统\                    ← 你的系统根目录（可自定义）
├── 00-总则.md                  ← 何物 / 何构 / 何法 + 五原则 + 层级
├── 00-全局索引.md              ← 检索总入口（登记各子系统编号 + 索引入口）
├── 法典体系/                   ← 规
│   ├── 00-法典总目录.md
│   ├── 宪法/ 法律/ 判例库/ 技术库/
│   └── 维护日志.md
├── 序子系统/                   ← 序
│   ├── 00-序总目录.md
│   └── 开发类/ 调研类/ 文件创造类/ 管理类/
├── 知识库/                     ← 物
├── 归档/                       ← 物（历史）
├── 检索.py                     ← 全局检索脚本
└── 备份.py                     ← 自动备份脚本
```

## 快速上手（5 步）

1. **复制**：把 `templates/` 整个复制到你的目标目录（建议 `D:\管理系统\`）
2. **建总则**：改 `00-总则.md`，填你自己的体系定位
3. **立法典**：把你自己 AGENTS.md 里的规则，按「宪法 / 法律 / 判例 / 技术」四层拆进去
4. **建序**：把你反复做的工作，写成 SOP 放进 `序子系统/`
5. **跑脚本**：改 `检索.py` / `备份.py` 里的路径，建立检索和自动备份

## 维护机制

| 机制 | 频率 | 做什么 |
|---|---|---|
| 每周更新 | 每周日 | 从每日笔记提炼新教训 → 待确认区 → 你确认后入库 |
| 月度审计 | 每月 1 日 | 索引完整性、重复合并、过期清理 |
| 每日备份 | 每天 | 镜像备份到目标盘 |

> 维护机制可用 AutoClaw 的 cron 定时任务实现（见 `templates/` 里的说明）。

## 隐私说明

本模板不含任何作者的个人信息、真实路径、项目名或密钥。`examples/` 里的示例也已清洗，仅作格式示范。

## License

MIT
