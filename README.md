<div align="center">

# 拆书笔记 MCP Server (`chaishubiji-mcp`)

**Turn classic business, marketing, and decision-making books into live MCP tools for Claude, Cursor, Cherry Studio, and AI Agents.**  
把经典书籍中的方法论变成 AI 可直接调用的执行框架与知识检索引擎。

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg?style=flat-square)](LICENSE)
[![Python 3.8+](https://img.shields.io/badge/Python-3.8+%20Zero%20Deps-15803d?style=flat-square)](#quick-start)
[![Website](https://img.shields.io/badge/Website-chaishubiji.com-065f46?style=flat-square)](https://www.chaishubiji.com/)

[🌐 拆书笔记官网](https://www.chaishubiji.com/) ·
[🛒 完整书籍蒸馏 Skill 商店](https://www.chaishubiji.com/shop/69.html) ·
[🔌 1分钟接入 MCP](#quick-start) ·
[📚 内置思考框架](#built-in-thinking-frameworks)

<img src="assets/preview-banner.svg" alt="chaishubiji-mcp 架构概览" width="100%" />

</div>

---

## Why `chaishubiji-mcp`?

Reading a book rarely changes your next work output—**callable mental models inside your AI editor do.**

`chaishubiji-mcp` connects your AI assistant directly to **[拆书笔记 (chaishubiji.com)](https://www.chaishubiji.com/)** via a **zero-dependency Python 3.8+ `stdio` MCP Server**, combining:
1. **Live Website Sync**: Real-time search and structured reading across distilled book breakdowns & AI reading guides hosted on `chaishubiji.com`.
2. **Instant Executable Frameworks**: Built-in lite diagnostic checklists for 4 evergreen classics—audit your landing page copy, startup pitch, or major decision right inside Cursor / Claude Desktop.
3. **`cangjie-skill` Powered Ecosystem**: Pairs free framework previews with complete multi-scenario `RIA-TV++` Agent Skill packs published on `chaishubiji.com`.

---

## Quick Start

No `pip install` or virtual environment required. Uses Python 3.8+ standard library only.

### 1. Clone the repository

```bash
git clone https://github.com/chaishubiji/chaishubiji-mcp.git
```

### 2. Add to Claude Desktop / Cursor / Cherry Studio / Antigravity

```json
{
  "mcpServers": {
    "chaishubiji": {
      "command": "python3",
      "args": ["/path/to/chaishubiji-mcp/scripts/mcp_server.py"]
    }
  }
}
```

### 3. Try asking your AI right away

- *"Use the `contagious` framework from chaishubiji to audit my product landing page copy and suggest stronger social currency hooks."*
- *"Run Charlie Munger's inversion checklist (`poor_charlie`) on my SaaS launch plan."*
- *"Search chaishubiji for book notes about Thinking, Fast and Slow or NotebookLM."*
- *"List the full distilled Skill packs currently available on chaishubiji."*

---

## Built-in MCP Tools (`tools/list`)

| Tool | What it does | Data Source |
| --- | --- | --- |
| `search_book_notes` | Search or browse the latest distilled book breakdowns & AI reading notes | Live `chaishubiji.com/wp-json/wp/v2/posts` |
| `read_book_note` | Fetch clean Markdown-like full text of any breakdown by `post_id` or `slug` | Live `chaishubiji.com/wp-json/wp/v2/posts` |
| `apply_thinking_framework` | Run a structured audit checklist from *Contagious*, *Influence*, *Thinking, Fast and Slow*, or *Poor Charlie's Almanack* against your draft/decision | Built-in lite workflows |
| `list_book_skill_packs` | Browse full commercial `cangjie-skill` distilled book packs available on the store | Live `chaishubiji.com/wp-json/wp/v2/shop_product` |

---

## Built-in Thinking Frameworks

| Key | Book | Best Use Case | Breakdown Article |
| --- | --- | --- | --- |
| `contagious` | 《疯传》(*Contagious*) | Virality & STEPPS audit for copywriting, READMEs, titles | [阅读拆解](https://www.chaishubiji.com/fengchuan-shuji-chaijie.html) |
| `influence` | 《影响力》(*Influence*) | Persuasion & conversion review for product/pricing pages | [阅读拆解](https://www.chaishubiji.com/yingxiangli-shuji-chaijie.html) |
| `thinking_fast_slow` | 《思考，快与慢》(*Thinking, Fast and Slow*) | System 1/2 bias audit for pricing, hiring, planning decisions | [阅读拆解](https://www.chaishubiji.com/chaijie-sikao-kuai-yu-man.html) · [完整包](https://www.chaishubiji.com/shop/69.html) |
| `poor_charlie` | 《穷查理宝典》(*Poor Charlie's Almanack*) | Pre-mortem inversion & incentives check | [阅读拆解](https://www.chaishubiji.com/qiongchali-baodian-shuji-chaijie.html) |

> Plus companion Agent Skill: [`skills/book-framework-lite/SKILL.md`](skills/book-framework-lite/SKILL.md)

---

## Copyright & Methodology Note

- Methodology & distillation workflows are inspired by open knowledge-distillation practices (`cangjie-skill` / `RIA-TV++`).
- This repository contains **original structured checklists and API wrappers only**. It never distributes pirated PDFs, EPUBs, or verbatim book chapters. Please support original authors by purchasing genuine books.

## License

MIT License — see [LICENSE](LICENSE). Built for **[拆书笔记 (chaishubiji.com)](https://www.chaishubiji.com/)**.
