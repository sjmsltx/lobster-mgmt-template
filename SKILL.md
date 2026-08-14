---
name: autoclaw-mgmt-system
description: 在 AutoClaw（智谱 AutoGLM 的桌面 AI 助手）里搭建个人自治管理体系（规/序/物三维 + 检索 + 备份 + 定时维护）的完整模板与搭建指南
---

# AutoClaw 个人管理系统模板

给 **AutoClaw**（智谱 AutoGLM 团队的桌面 AI 助手，基于 OpenClaw 内核）用户的一套**个人自治管理体系**模板：用「规则 + 流程 + 知识」三个维度，把散落在 AGENTS.md / MEMORY.md 里的经验教训，组织成一个可检索、可维护、可积累的体系。

## 一句话说明

- **规（能不能做）** = 法典体系：宪法（红线）+ 法律（领域规章）+ 判例（行为教训）+ 技术库（技术经验）
- **序（怎么做）** = 序子系统：SOP 流程库，回答「某类工作分几步、每步做什么」
- **物（东西在哪）** = 知识库：按学科分类的知识沉淀 + 归档

## 怎么用

1. 把 `templates/` 整个目录复制到你的系统盘（如 `D:\管理系统\`）
2. 按 `README.md` 的「快速上手」逐步替换成你自己的内容
3. 跑 `templates/脚本/检索.py` 建立检索，`备份.py` 建立自动备份

> English version: see [README_EN.md](README_EN.md)

详见根目录 [README.md](README.md)。
