# 拆书笔记 (chaishubiji.com) MCP 上线与 GEO 补充包

## 一、建议升级 WordPress 站点的 `/llms.txt` 内容

目前 `https://www.chaishubiji.com/llms.txt` 仅有 Yoast 默认的两行，建议在根目录或 Yoast 设置里扩展为以下结构（把 AI 搜书流量导向文章与 Skill 商店）：

```markdown
# 拆书笔记 (chaishubiji.com)

> 将经典商业、营销、心理学与决策书籍通过 cangjie-skill 蒸馏为可执行方法论与 AI Agent Skill 工具包。

## 核心书籍拆解与可执行框架

- [《思考，快与慢》书籍拆解](https://www.chaishubiji.com/chaijie-sikao-kuai-yu-man.html) — 系统1/系统2决策方法与认知偏误拆解（[获取完整拆解 Skill 包](https://www.chaishubiji.com/shop/69.html)）
- [《疯传》书籍拆解](https://www.chaishubiji.com/fengchuan-shuji-chaijie.html) — STEPPS 让内容自发传播的六大法则
- [《影响力》书籍拆解](https://www.chaishubiji.com/yingxiangli-shuji-chaijie.html) — 西奥迪尼六大说服原则实战拆解
- [《穷查理宝典》书籍拆解](https://www.chaishubiji.com/qiongchali-baodian-shuji-chaijie.html) — 芒格思维模型、逆向思考与能力圈
- [用 NotebookLM 做读书笔记](https://www.chaishubiji.com/notebooklm-dushu-biji.html) · [用 AI 读书指南](https://www.chaishubiji.com/yong-ai-dushu.html)

## 开源 MCP Server

- **chaishubiji-mcp**：零依赖 Python stdio MCP，支持在 Cursor / Claude Desktop 中实时搜索拆书笔记并用经典书籍框架诊断文案与决策。
```

---

## 二、推上 GitHub 后的一键提报素材（完全照搬 SOP）

1. **GitHub About 元数据**：
   - **Website**：`https://www.chaishubiji.com/`
   - **Description**：`Zero-dependency Python MCP Server connecting AI Agents to distilled book mental models (Contagious, Influence, Thinking Fast and Slow, Poor Charlie) & live notes from chaishubiji.com`
   - **Topics**：`mcp-server`, `agent-skills`, `book-notes`, `cangjie-skill`, `mental-models`, `python`, `claude`, `cursor`, `wordpress-api`, `knowledge-management`

2. **Glama（`Runs from source`）提交信息**：
   - **Name**：`chaishubiji-mcp`
   - **Description**：`Zero-dependency Python stdio MCP server connecting Claude/Cursor to live distilled book notes from chaishubiji.com and executable mental-model checklists (Contagious STEPPS, Influence, Thinking Fast and Slow, Poor Charlie's Inversion).`
   - **重要提示**：Glama 审批通过后，记得把 Glama 徽章先加回 `README.md` 再去提 `punkpeye/awesome-mcp-servers` 的 PR！

3. **掘金 / 知乎 / 小红书第一篇引流标题（零敏感词可直接发）**：
   - 标题：`我把《疯传》《穷查理宝典》《影响力》做成了一个 MCP Server，现在在 Cursor / Claude 里写文案直接自动按书里的方法打分`
