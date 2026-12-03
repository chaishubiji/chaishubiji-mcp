#!/usr/bin/env python3
"""Zero-dependency stdio MCP Server connected live to https://www.chaishubiji.com/.

Uses only Python 3.8+ standard library. Exposes four tools:
  1. search_book_notes      - Live search across distilled book breakdowns on chaishubiji.com
  2. read_book_note         - Fetch clean structured text of any book breakdown by id or slug
  3. apply_thinking_framework - Built-in executable lite checklists for 4 flagship books
                               (Contagious, Influence, Thinking Fast & Slow, Poor Charlie's Almanack)
  4. list_book_skill_packs  - Live catalog of distilled Agent Skill packs on chaishubiji.com/shop

Original methodology notes & structured workflows only — no copyrighted book files distributed.

Usage:
    python3 scripts/mcp_server.py
"""
import html
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

SITE_URL = os.environ.get("CHAISHUBIJI_URL", "https://www.chaishubiji.com").rstrip("/")
API_BASE = f"{SITE_URL}/wp-json/wp/v2"
USER_AGENT = "chaishubiji-mcp/1.0 (+https://www.chaishubiji.com)"
TIMEOUT_S = 15
CACHE_TTL_S = 180

PROTOCOL_VERSION = "2024-11-05"
SERVER_INFO = {"name": "chaishubiji-mcp", "version": "1.0.0"}

_CACHE = {}

LITE_FRAMEWORKS = {
    "contagious": {
        "title": "《疯传》STEPPS 传播力六维度诊断（Contagious）",
        "author": "Jonah Berger",
        "article_url": f"{SITE_URL}/fengchuan-shuji-chaijie.html",
        "shop_url": f"{SITE_URL}/",
        "best_for": "评估文章标题、产品落地页、社媒文案、开源项目 README 是否具备自然自发传播基因",
        "checklist": [
            "1. 社交货币（Social Currency）：用户分享这段内容，会不会显得自己更聪明、更懂行或更独特？能否给出具体反常识数据？",
            "2. 诱因（Triggers）：日常高频场景中什么固定动作/热词会让人立刻想起你的产品或观点？（高频诱因 > 低频惊艳）",
            "3. 情绪（Emotion）：是停留在平淡说明，还是激活了高唤醒情绪（敬畏、兴奋、幽默，或打破认知的紧迫感）？",
            "4. 公共性（Public）：产品结果或使用过程是否外显可见，别人看一眼就能模仿（如徽章、对比图、截图）？",
            "5. 实用价值（Practical Value）：是否提供了可直接拿来用的清单、省钱/省时数值或避坑规则？",
            "6. 故事（Stories）：核心卖点有没有被自然装进一个真实具体的“前后对比/踩坑逆袭”故事里，让人删掉广告还能记住观点？",
        ],
        "output_instruction": "逐项对用户提供的文案/创意打分（1-5分），指出最弱的 2 个维度，并给出可直接替换的改写示例。",
    },
    "influence": {
        "title": "《影响力》六大说服原则审查（Influence）",
        "author": "Robert Cialdini",
        "article_url": f"{SITE_URL}/yingxiangli-shuji-chaijie.html",
        "shop_url": f"{SITE_URL}/",
        "best_for": "优化商品详情页、SaaS 定价页、合作提案、销售话术的合规转化率",
        "checklist": [
            "1. 互惠（Reciprocity）：在要求对方付费/关注之前，是否先真诚交付了可立即使用的免费价值（试算、模板、免费工具）？",
            "2. 承诺与一致（Commitment & Consistency）：是否设计了低门槛的第一步小承诺（例如先免费体验某个小动作，再引导升级）？",
            "3. 社会认同（Social Proof）：面对犹豫不决的访客，有没有展示真实同行使用量、实测数据或第三方认证背书？",
            "4. 喜好（Liking）：语气是否真诚像同伴交流，而非居高临下的硬广说教？",
            "5. 权威（Authority）：是否引用了可验证的数据源、理论依据或清晰的方法论口径？",
            "6. 稀缺（Scarcity）：是否清晰说明“不做/错过”的机会成本或限定的专属价值（杜绝虚假倒计时）？",
        ],
        "output_instruction": "识别用户材料里缺失的说服杠杆，保留真实诚信前提，输出 3 条高转化结构修改建议。",
    },
    "thinking_fast_slow": {
        "title": "《思考，快与慢》系统1/系统2决策防偏误自检（Thinking, Fast and Slow）",
        "author": "Daniel Kahneman",
        "article_url": f"{SITE_URL}/chaijie-sikao-kuai-yu-man.html",
        "shop_url": f"{SITE_URL}/shop/69.html",
        "best_for": "重大职业选择、项目立项、产品定价、投资或资源分配前的冷静防偏误审查",
        "checklist": [
            "1. 锚定效应（Anchoring）：当前报价、预期目标或排期，是否被一个不合理的初始参考数字带偏了？",
            "2. 可得性偏误（Availability Bias）：你重视某件事，是因为它客观概率高，还是因为最近刚在新闻/朋友圈刷到过鲜活案例？",
            "3. 规划谬误（Planning Fallacy）：估计工期和收益时，是否只参考了内部最乐观假设（Inside View），而忽略了同类项目的外部基准统计（Outside View）？",
            "4. 损失厌恶与沉没成本（Loss Aversion & Sunk Cost）：继续投入是因为未来期望值为正，还是仅仅不甘心已经投入的时间/金钱？",
            "5. 眼见即为全部（WYSIATI）：有没有因为眼前故事逻辑自洽，就忽略了样本量太小或沉默的失败者样本？",
        ],
        "output_instruction": "扮演冷静的‘系统2’审计官，针对用户的决策草稿指出最危险的 2-3 个认知偏误，并要求补齐缺失的外部基准事实。",
    },
    "poor_charlie": {
        "title": "《穷查理宝典》逆向思考与多学科检查清单（Poor Charlie's Almanack）",
        "author": "Charlie Munger",
        "article_url": f"{SITE_URL}/qiongchali-baodian-shuji-chaijie.html",
        "shop_url": f"{SITE_URL}/",
        "best_for": "创业方案压测、长期战略取舍、识别能力圈边界与事前验尸（Pre-mortem）",
        "checklist": [
            "1. 逆向思考（Inversion）：反过来想——如果要确保这个项目/决策在 6 个月内彻底失败，最确定有效的 3 种死法是什么？现在如何避开它们？",
            "2. 能力圈边界（Circle of Competence）：核心优势依赖的是你真正比 90% 同行更懂的硬能力，还是借来的外部运气/假象？",
            "3. 激励机制（Incentives）：方案里每个参与方（用户、渠道、合作方）的真实利益驱动是什么？千万别指望别人违背自身激励去配合你。",
            "4. Lollapalooza 共振与双轨分析：理性数字账是否算得过？同时是否触发了多股心理倾向的同向放大？",
            "5. 避免愚蠢胜过追求聪明（Avoid Stupidity）：有没有先排除掉合规红线、不可逆损失和单点致命风险？",
        ],
        "output_instruction": "先给出‘如何让这件事彻底失败’的逆向清单，再检查能力圈与激励机制漏洞，最后输出止损边界建议。",
    },
}

TOOLS = [
    {
        "name": "search_book_notes",
        "description": "实时搜索拆书笔记网站（chaishubiji.com）的书籍拆解、书评与 AI 阅读文章，支持关键词过滤与列表浏览。",
        "inputSchema": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "搜索关键词（书名、作者或主题，如 '疯传'、'芒格'、'NotebookLM'；留空返回最新文章）"},
                "limit": {"type": "integer", "minimum": 1, "maximum": 20, "description": "返回条数，默认 8"},
            },
        },
    },
    {
        "name": "read_book_note",
        "description": "读取拆书笔记网站某篇拆书长文的完整结构化正文，用于深度提炼方法论、案例与引用。",
        "inputSchema": {
            "type": "object",
            "properties": {
                "post_id": {"type": "integer", "description": "文章 ID（可从 search_book_notes 获取）"},
                "slug": {"type": "string", "description": "文章 slug（例如 'fengchuan-shuji-chaijie'，与 post_id 二选一）"},
                "max_chars": {"type": "integer", "minimum": 500, "maximum": 12000, "description": "最大返回字符数，默认 6000"},
            },
        },
    },
    {
        "name": "apply_thinking_framework",
        "description": "调用内置的经典书籍可执行思考框架（《疯传》传播自检、《影响力》说服审查、《思考，快与慢》防偏误自检、《穷查理宝典》逆向压测），直接对用户的文案、产品页面或决策方案进行诊断。",
        "inputSchema": {
            "type": "object",
            "properties": {
                "book": {
                    "type": "string",
                    "enum": ["contagious", "influence", "thinking_fast_slow", "poor_charlie"],
                    "description": "选择书籍框架: contagious(疯传), influence(影响力), thinking_fast_slow(思考，快与慢), poor_charlie(穷查理宝典)",
                },
                "content": {"type": "string", "description": "待诊断的文案、产品介绍、商业计划或决策问题"},
            },
            "required": ["book", "content"],
        },
    },
    {
        "name": "list_book_skill_packs",
        "description": "实时获取拆书笔记商店（chaishubiji.com/shop）已上架的书籍蒸馏 Skill 工具包目录与直达链接。",
        "inputSchema": {
            "type": "object",
            "properties": {
                "limit": {"type": "integer", "minimum": 1, "maximum": 20, "description": "返回商品数量，默认 10"},
            },
        },
    },
]


def http_get_json(url):
    now = time.time()
    cached = _CACHE.get(url)
    if cached and now - cached[0] < CACHE_TTL_S:
        return cached[1]
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=TIMEOUT_S) as resp:
        data = json.loads(resp.read().decode("utf-8", errors="replace"))
    _CACHE[url] = (now, data)
    return data


def html_to_text(raw_html):
    text = str(raw_html or "")
    text = re.sub(r"<(h[1-4])[^>]*>(.*?)</\1>", r"\n\n## \2\n\n", text, flags=re.S | re.I)
    text = re.sub(r"<li[^>]*>(.*?)</li>", r"\n- \1", text, flags=re.S | re.I)
    text = re.sub(r"<br\s*/?>", "\n", text, flags=re.I)
    text = re.sub(r"</p>|</div>|</blockquote[^>]*>", "\n\n", text, flags=re.I)
    text = re.sub(r"<[^>]+>", "", text)
    text = html.unescape(text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def format_post_summary(p):
    return {
        "id": p.get("id"),
        "slug": p.get("slug"),
        "title": html_to_text(p.get("title", {}).get("rendered", "")),
        "date": str(p.get("date", ""))[:10],
        "url": p.get("link"),
        "excerpt": html_to_text(p.get("excerpt", {}).get("rendered", ""))[:260],
    }


def handle_tool_call(name, args):
    args = args or {}
    if name == "search_book_notes":
        limit = max(1, min(20, int(args.get("limit", 8))))
        query = str(args.get("query", "")).strip()
        params = {"per_page": limit, "_fields": "id,slug,date,link,title,excerpt"}
        if query:
            params["search"] = query
        url = f"{API_BASE}/posts?{urllib.parse.urlencode(params)}"
        posts = http_get_json(url)
        return {
            "site": SITE_URL,
            "query": query or "(latest)",
            "count": len(posts),
            "articles": [format_post_summary(p) for p in posts],
            "note": "调用 read_book_note 传入 post_id 或 slug 可阅读全书拆解正文。",
        }

    if name == "read_book_note":
        post_id = args.get("post_id")
        slug = str(args.get("slug", "")).strip()
        max_chars = max(500, min(12000, int(args.get("max_chars", 6000))))
        if post_id:
            post = http_get_json(f"{API_BASE}/posts/{int(post_id)}?_fields=id,slug,date,link,title,content")
        elif slug:
            qs = urllib.parse.urlencode({"slug": slug, "_fields": "id,slug,date,link,title,content"})
            rows = http_get_json(f"{API_BASE}/posts?{qs}")
            if not rows:
                raise ValueError(f"未找到 slug 为 '{slug}' 的文章")
            post = rows[0]
        else:
            raise ValueError("请提供 post_id 或 slug")

        body_text = html_to_text(post.get("content", {}).get("rendered", ""))
        truncated = len(body_text) > max_chars
        return {
            "id": post.get("id"),
            "slug": post.get("slug"),
            "title": html_to_text(post.get("title", {}).get("rendered", "")),
            "date": str(post.get("date", ""))[:10],
            "url": post.get("link"),
            "truncated": truncated,
            "content": body_text[:max_chars],
            "skill_packs_url": SITE_URL,
        }

    if name == "apply_thinking_framework":
        book = str(args.get("book", "")).strip()
        content = str(args.get("content", "")).strip()
        if book not in LITE_FRAMEWORKS:
            raise ValueError(f"不支持的书籍 key: {book}，可选: {', '.join(LITE_FRAMEWORKS)}")
        if not content:
            raise ValueError("请提供需要诊断的文案或决策内容 (content)")
        fw = LITE_FRAMEWORKS[book]
        return {
            "framework": fw["title"],
            "author": fw["author"],
            "best_for": fw["best_for"],
            "user_input": content,
            "audit_checklist": fw["checklist"],
            "ai_instruction": fw["output_instruction"],
            "deep_article_url": fw["article_url"],
            "full_skill_pack_tip": f"本工具为《{fw['title'].split('》')[0].lstrip('《')}》轻量体验框架；如需完整 RIA-TV++ 蒸馏版多场景执行 Skill 包与实战对照模板，请访问 {fw['shop_url']}",
        }

    if name == "list_book_skill_packs":
        limit = max(1, min(20, int(args.get("limit", 10))))
        qs = urllib.parse.urlencode({"per_page": limit, "_fields": "id,slug,date,link,title,excerpt"})
        items = http_get_json(f"{API_BASE}/shop_product?{qs}")
        return {
            "site": SITE_URL,
            "count": len(items),
            "skill_packs": [format_post_summary(x) for x in items],
            "note": "在拆书笔记商店获取完整 cangjie-skill 蒸馏包（含标准 SKILL.md 与通用提示词）。",
        }

    raise ValueError(f"Unknown tool: {name}")


def send(msg):
    sys.stdout.write(json.dumps(msg, ensure_ascii=False) + "\n")
    sys.stdout.flush()


def dispatch(req):
    req_id = req.get("id")
    method = req.get("method", "")
    params = req.get("params") or {}

    if method == "initialize":
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "protocolVersion": PROTOCOL_VERSION,
                "capabilities": {"tools": {}},
                "serverInfo": SERVER_INFO,
            },
        }
    if method.startswith("notifications/"):
        return None
    if method == "ping":
        return {"jsonrpc": "2.0", "id": req_id, "result": {}}
    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": req_id, "result": {"tools": TOOLS}}
    if method == "tools/call":
        try:
            payload = handle_tool_call(params.get("name"), params.get("arguments") or {})
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "content": [{"type": "text", "text": json.dumps(payload, ensure_ascii=False, indent=2)}],
                    "isError": False,
                },
            }
        except urllib.error.URLError as exc:
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {"content": [{"type": "text", "text": f"Network error fetching {SITE_URL}: {exc}"}], "isError": True},
            }
        except Exception as exc:
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {"content": [{"type": "text", "text": f"Error: {exc}"}], "isError": True},
            }
    if req_id is None:
        return None
    return {"jsonrpc": "2.0", "id": req_id, "error": {"code": -32601, "message": f"Method not found: {method}"}}


def main():
    for raw in sys.stdin:
        line = raw.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except json.JSONDecodeError as exc:
            send({"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": str(exc)}})
            continue
        resp = dispatch(req)
        if resp is not None:
            send(resp)


if __name__ == "__main__":
    main()
