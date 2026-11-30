# -*- coding: utf-8 -*-
"""
Infor LN AI 智能体架构 专题 · 小红书 / 微信小绿书 图文生成器
单一脚本一次产出两站 PNG，1080x1440 (3:4)，品牌红 #E4002B + 白底
口径：库名 infor-ecosystem-open-resources，不出现 InforIndex
小红书：8 张，不放二维码；微信小绿书：9 张，末页双入口二维码直达专题页
"""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import qrcode

ROOT = Path(__file__).parent
W, H = 1080, 1440
FOOT = H - 92
SAFE = W - 64

RED = "#E4002B"
DEEP = "#B80023"
DARK = "#1A1A1A"
GRAY = "#666666"
LIGHT = "#F5F6F8"
PALE = "#FFF1F2"
LINE = "#E3E5E8"
GOLD = "#FFD54F"
WHITE = "#FFFFFF"
BRAND = "infor-ecosystem-open-resources"

URL_CN = "https://infor-ecosystem-open-resources.cuiwenyuan.cn/resources/ln-ai-agents-mcp/"
URL_GH = "https://cuiwenyuan.github.io/infor-ecosystem-open-resources/resources/ln-ai-agents-mcp/"

# 两站配置
PLATFORMS = {
    "xiaohongshu": {
        "out": ROOT / "xiaohongshu-draft" / "2026-11-12-ln-ai-agents",
        "total": 8, "label": "Infor LN · AI 架构解读",
        "foot": "开源 · 免费 · 无广告", "qr": False,
    },
    "wechat": {
        "out": ROOT / "wechat-draft" / "2026-11-12-ln-ai-agents",
        "total": 9, "label": "Infor LN AI 架构",
        "foot": "开源免费 · 持续更新", "qr": True,
    },
}


def font(size, bold=False):
    name = "msyhbd.ttc" if bold else "msyh.ttc"
    return ImageFont.truetype(f"C:/Windows/Fonts/{name}", size)


f_h1 = font(74, True)
f_h2 = font(52, True)
f_h3 = font(40, True)
f_body = font(34)
f_small = font(27)
f_tiny = font(24)
f_num = font(96, True)
f_num2 = font(82, True)


def wrap(s, fnt, maxw, draw):
    lines, cur = [], ""
    for ch in s:
        if draw.textlength(cur + ch, font=fnt) <= maxw:
            cur += ch
        else:
            if " " in cur and ch != " ":
                i = cur.rfind(" ")
                lines.append(cur[:i])
                cur = cur[i + 1:] + ch
            else:
                lines.append(cur)
                cur = ch
    if cur:
        lines.append(cur)
    return lines


def text(draw, xy, s, fnt, fill=DARK, maxw=None, spacing=1.36):
    x, y = xy
    lh = int(fnt.size * spacing)
    for para in s.split("\n"):
        lines = wrap(para, fnt, maxw, draw) if maxw else [para]
        for ln in lines:
            draw.text((x, y), ln, fill=fill, font=fnt)
            y += lh
    return y


def center(draw, y, s, fnt, fill=DARK):
    draw.text(((W - draw.textlength(s, font=fnt)) / 2, y), s, fill=fill, font=fnt)


def newpage(bg=WHITE):
    img = Image.new("RGB", (W, H), bg)
    return img, ImageDraw.Draw(img)


def header(draw, cfg, idx, title, subtitle=None, accent=RED):
    draw.rectangle([0, 0, W, 14], fill=accent)
    draw.rounded_rectangle([64, 60, 90, 86], radius=7, fill=accent)
    text(draw, (104, 56), cfg["label"], font(27, True), GRAY)
    pg = f"{idx:02d}/{cfg['total']:02d}"
    draw.text((W - 64 - draw.textlength(pg, font=font(28, True)), 56),
              pg, fill=GRAY, font=font(28, True))
    y = 124
    y = text(draw, (64, y), title, f_h2, DARK, W - 128)
    if subtitle:
        y = text(draw, (64, y + 14), subtitle, f_body, GRAY, W - 128)
    draw.line([64, FOOT, W - 64, FOOT], fill=LINE, width=2)
    draw.text((64, H - 74), BRAND, fill=GRAY, font=f_tiny)
    right = cfg["foot"]
    draw.text((W - 64 - draw.textlength(right, font=f_tiny), H - 74),
              right, fill=GRAY, font=f_tiny)
    return y + 36


def pill(draw, x, y, s, fg=RED, bg=WHITE, fnt=None, padx=17, pady=7):
    fnt = fnt or font(24, True)
    w = draw.textlength(s, font=fnt)
    draw.rounded_rectangle([x, y, x + w + padx * 2, y + fnt.size + pady * 2],
                           radius=(fnt.size + pady * 2) // 2, fill=bg)
    draw.text((x + padx, y + pady - 2), s, fill=fg, font=fnt)
    return y + fnt.size + pady * 2


def card(draw, box, title, body, accent=RED, fill=LIGHT):
    draw.rounded_rectangle(box, radius=24, fill=fill)
    x1, y1, x2, y2 = box
    draw.rounded_rectangle([x1 + 28, y1 + 32, x1 + 36, y1 + 80], radius=4, fill=accent)
    text(draw, (x1 + 56, y1 + 26), title, f_h3, DARK, x2 - x1 - 90)
    text(draw, (x1 + 56, y1 + 100), body, f_body, GRAY, x2 - x1 - 90)


def check(draw, x, y, size=36, color=RED):
    draw.ellipse([x, y, x + size, y + size], fill=color)
    draw.line([(x + 9, y + 18), (x + 15, y + 25), (x + 27, y + 11)],
              fill=WHITE, width=4, joint="curve")


def arrow_down(draw, x, y1, y2, color=RED, width=5):
    draw.line([(x, y1), (x, y2 - 14)], fill=color, width=width)
    draw.polygon([(x - 11, y2 - 14), (x + 11, y2 - 14), (x, y2)], fill=color)


def draw_textlen(d, s, fnt):
    return d.textlength(s, font=fnt)


# ============================ 01 封面 ============================
def slide_cover(cfg):
    img = Image.new("RGB", (W, H), DEEP)
    d = ImageDraw.Draw(img)
    for x in range(W):
        t = x / W
        d.line([(x, 0), (x, H)], fill=(int(0xA8 + 0x3C * t), 0, int(0x1B + 0x10 * t)))
    d.ellipse([W - 340, H - 460, W + 150, H + 30], outline=WHITE, width=2)
    d.ellipse([W - 240, -180, W + 210, 270], outline=WHITE, width=2)

    d.rounded_rectangle([64, 68, 470, 114], radius=23, fill=WHITE)
    d.text((88, 75), "INFOR LN · AI 架构解读", fill=DEEP, font=font(25, True))

    y = 182
    y = text(d, (64, y), "Infor LN 的 AI", f_h1, WHITE, W - 128)
    y = text(d, (64, y - 6), "到底强在哪？", f_h1, GOLD, W - 128)
    y = text(d, (64, y + 34), "不吹不黑，把 MCP 与 12 个领域智能体拆明白",
             font(34), "#FFE3E6", W - 128, 1.5)

    by = y + 44
    blocks = [("6,000+", "OData API 经 MCP 暴露"), ("12", "领域智能体（由 100+ 收敛）")]
    bw = (W - 128 - 32) // 2
    for i, (n, label) in enumerate(blocks):
        bx = 64 + i * (bw + 32)
        d.rounded_rectangle([bx, by, bx + bw, by + 214], radius=24,
                            outline=WHITE, width=2)
        d.text((bx + 30, by + 26), n, fill=GOLD, font=f_num)
        text(d, (bx + 30, by + 148), label, font(28, True), WHITE, bw - 44)
    d.line([64, H - 190, W - 64, H - 190], fill=WHITE, width=2)
    text(d, (64, H - 162), "不造更多小 agent，而是把底层能力标准化、上层收敛",
         font(30, True), WHITE, W - 128)
    text(d, (64, H - 106), BRAND, font(30), "#FFC9D0", W - 128)
    img.save(cfg["out"] / "01-cover.png")


# ============================ 02 背景全景 ============================
def slide_bg(cfg):
    img, d = newpage()
    y = header(d, cfg, 2, "先看懂这个 AI 全家桶",
               "Velocity Suite 把 Infor 的 AI 收编到统一平台")
    cards = [
        ("Agentic Orchestrator", "监督者主导（supervisor-led），跑在 AWS Bedrock，跨流程编排多个任务智能体"),
        ("Industry AI Agents", "面向行业的角色化智能体，基于行业流程与领域语言模型，而非通用横向模型"),
        ("Infor IQ 语义层", "给所有智能体一致的「业务理解」，开箱即用 350+ 预置用例"),
        ("MCP + A2A", "开放协议接入：MCP 让 agent 用工具，A2A 让 agent 跟同行协作"),
    ]
    cw = (W - 128 - 24) // 2
    ch = 300
    for i, (t, b) in enumerate(cards):
        cx = 64 + (i % 2) * (cw + 24)
        cy = y + 14 + (i // 2) * (ch + 18)
        d.rounded_rectangle([cx, cy, cx + cw, cy + ch], radius=24, fill=LIGHT)
        d.rounded_rectangle([cx + 26, cy + 28, cx + 34, cy + 76], radius=4, fill=RED)
        tw = cw - 76
        yt = text(d, (cx + 54, cy + 22), t, f_h3, DARK, tw)
        text(d, (cx + 54, yt + 12), b, font(27), GRAY, tw)
    ny = y + 14 + 2 * (ch + 18) + 6
    d.rounded_rectangle([64, ny, W - 64, ny + 92], radius=22, fill=PALE)
    text(d, (96, ny + 24), "与 Infor OS 搭配；完整组件清单与架构图见专题页",
         font(28, True), DEEP, W - 192)
    img.save(cfg["out"] / "02-bg.png")


# ============================ 03 数字① ============================
def slide_num1(cfg):
    img, d = newpage()
    y = header(d, cfg, 3, "数字①：6,000+ API 被 MCP 标准化",
               "AI 世界的 USB-C，让 agent 不用为每套系统写集成")
    cx, cy = W // 2, y + 24
    box_w = 460
    d.rounded_rectangle([cx - box_w // 2, cy, cx + box_w // 2, cy + 96], radius=46, fill=DEEP)
    mcp, tail = "MCP", "= AI 世界的 USB-C"
    fm, ft = font(44, True), font(28, True)
    wm, wt = d.textlength(mcp, font=fm), d.textlength(tail, font=ft)
    gap = 18
    total = wm + gap + wt
    sx = cx - total / 2
    d.text((sx, cy + 26), mcp, fill=WHITE, font=fm)
    d.text((sx + wm + gap, cy + 30), tail, fill=GOLD, font=ft)
    sub = "统一、结构化、可审计地调用工具与数据，不再逐系统定制集成"
    fs = font(26)
    d.text(((W - d.textlength(sub, font=fs)) / 2, cy + 120), sub, fill=GRAY, font=fs)
    ry = cy + 172
    rows = [
        ("读", "LN OData REST", "状态类读取的自然后端：生产 / 采购 / 仓储状态"),
        ("写", "ION BOD", "多数写路径的标准（OAGIS XML），由 Infor 逻辑落地"),
        ("治理", "单一受治理接口", "取代「每个 agent 各做一套集成」的重复劳动"),
    ]
    rh = 134
    for i, (tag, t, b) in enumerate(rows):
        yy = ry + i * (rh + 16)
        d.rounded_rectangle([64, yy, W - 64, yy + rh], radius=22, fill=LIGHT)
        d.ellipse([96, yy + 30, 160, yy + 94], fill=RED)
        d.text((96 + (64 - d.textlength(tag, font=font(30, True))) / 2, yy + 44),
               tag, fill=WHITE, font=font(30, True))
        text(d, (186, yy + 24), t, f_h3, DARK, W - 260)
        text(d, (186, yy + 82), b, font(28), GRAY, W - 260)
    ny = ry + 3 * (rh + 16) + 8
    d.rounded_rectangle([64, ny, W - 64, ny + 92], radius=22, fill=PALE)
    text(d, (96, ny + 24), "Infor 称 MCP 把 AI 项目里 30-40% 的集成预算打下来",
         font(28, True), DEEP, W - 192)
    img.save(cfg["out"] / "03-num1.png")


# ============================ 04 数字② 12 域 ============================
def slide_num2(cfg):
    img, d = newpage()
    y = header(d, cfg, 4, "数字②：100+ 单体 -> 12 个领域",
               "一堆小 agent 太难运维，按业务域归并")
    domains = [
        ("制造", "Manufacturing"), ("供应链", "Supply Chain"), ("客户", "CRM"),
        ("采购", "Procurement"), ("物流", "Logistics"), ("服务", "Service"),
        ("财务", "Financials"), ("销售订单", "Sales Order"), ("工程", "Engineering"),
        ("质量检验", "Quality Insp."), ("项目", "Project"), ("主数据", "Master Data"),
    ]
    gx, gw = 64, W - 128
    gap = 18
    cols = 4
    cw = (gw - gap * (cols - 1)) // cols
    ch = 152
    gy = y + 12
    for i, (cn, en) in enumerate(domains):
        r, c = divmod(i, cols)
        bx = gx + c * (cw + gap)
        by = gy + r * (ch + gap)
        d.rounded_rectangle([bx, by, bx + cw, by + ch], radius=20, fill=LIGHT)
        d.rounded_rectangle([bx, by, bx + 8, by + ch], radius=4, fill=RED)
        d.text((bx + 22, by + 24), f"{i + 1:02d}", fill=RED, font=font(22, True))
        text(d, (bx + 20, by + 58), cn, font(32, True), DARK, cw - 34)
        d.text((bx + 20, by + 102), en, fill=GRAY, font=font(19))
    ny = gy + 3 * (ch + gap) + 4
    first = "区分两个「100+」：库整体 100+ 角色 agent；LN 这一线收敛为 12 个 domain agents"
    second = "前者是「库规模」，后者是「LN 侧的架构归并」"
    f1, f2 = font(25, True), font(23)
    maxw_box = W - 200
    lh1 = int(f1.size * 1.36)
    lh2 = int(f2.size * 1.36)
    l1 = wrap(first, f1, maxw_box, d)
    n1 = max(1, len(l1))
    t1y = ny + 18
    t2y = t1y + n1 * lh1 + 8
    box_h = (t2y + lh2 + 18) - ny
    if ny + box_h > FOOT - 10:
        box_h = FOOT - 10 - ny
    d.rounded_rectangle([64, ny, W - 64, ny + box_h], radius=22, fill=PALE)
    for j, ln in enumerate(l1):
        d.text((96, t1y + j * lh1), ln, fill=DEEP, font=f1)
    d.text((96, t2y), second, fill="#9A0020", font=f2)
    img.save(cfg["out"] / "04-num2.png")


# ============================ 05 MCP vs A2A ============================
def slide_mcp_a2a(cfg):
    img, d = newpage()
    y = header(d, cfg, 5, "MCP 和 A2A，别搞混了",
               "一个垂直（用工具），一个水平（跟同行协作）")
    boxes = [
        ("Microsoft Copilot · ServiceNow", "第三方助手 / 终端用户入口", "#34A853"),
        ("Infor GenAI Assistant", "智能体中枢，跨流程编排", RED),
        ("Infor LN · 6,000+ OData API", "经 MCP 暴露的业务能力", "#1A73E8"),
    ]
    bw = W - 128
    bx = 64
    by = y + 10
    bh = 128
    for i, (t, sub, col) in enumerate(boxes):
        yy = by + i * (bh + 40)
        d.rounded_rectangle([bx, yy, bx + bw, yy + bh], radius=22, fill=WHITE,
                            outline=col, width=3)
        text(d, (bx + 30, yy + 24), t, font(34, True), col, bw - 60)
        d.text((bx + 30, yy + 80), sub, fill=GRAY, font=font(27))
        if i < 2:
            arrow_down(d, W // 2, yy + bh, yy + bh + 40, col)
        tag = "A2A" if i == 0 else "MCP"
        d.text((W // 2 + 24, yy + bh + 8), tag, fill=col, font=font(24, True))
    cy = by + 3 * (bh + 40) + 6
    c2w = (bw - 24) // 2
    comp = [
        ("MCP", "垂直轴：agent 调用工具 / 数据", "典型：LN MCP server 把 OData API 暴露给本 agent"),
        ("A2A", "水平轴：agent 对接 agent（peers）", "典型：Infor GenAI Assistant 把任务委托给 Copilot / ServiceNow"),
    ]
    ch2 = 210
    for i, (t, sub, b) in enumerate(comp):
        cx = 64 + i * (c2w + 24)
        d.rounded_rectangle([cx, cy, cx + c2w, cy + ch2], radius=22, fill=LIGHT)
        d.rounded_rectangle([cx + 26, cy + 26, cx + 34, cy + 74], radius=4, fill=RED)
        text(d, (cx + 54, cy + 20), t, f_h3, DARK, c2w - 80)
        yb = text(d, (cx + 26, cy + 92), sub, font(26, True), DARK, c2w - 52)
        text(d, (cx + 26, yb + 6), b, font(24), GRAY, c2w - 52)
    ny = cy + ch2 + 14
    d.rounded_rectangle([64, ny, W - 64, ny + 88], radius=20, fill=PALE)
    text(d, (96, ny + 24), "一个跨组织采购流程可能同时用到两者：A2A 委托，MCP 调数据",
         font(26, True), DEEP, W - 192)
    img.save(cfg["out"] / "05-mcp-a2a.png")


# ============================ 08 技术深潜 + 中立 ============================
# ============================ 06 治理 ============================
def slide_governance(cfg):
    img, d = newpage()
    y = header(d, cfg, 6, "能干活，但谁说了算？",
               "访问权仍在 ERP 手里，人在环")
    items = [
        ("既有 API 权限继续生效", "access control stays with the ERP：agent 能触达什么由 LN 既有权限决定"),
        ("Supervisor Agent", "敏感操作执行前要求用户确认，并在多步工具调用间保持上下文"),
        ("Inline Thoughts", "实时展示智能体推理路径，提升可解释性"),
        ("AWS Bedrock Guardrails", "内容治理与区域化推理（满足数据驻留要求）"),
        ("人机协同", "官方原话「Planners stay in control」：agent 给建议，人复核，再执行"),
    ]
    iy = y + 4
    for i, (t, b) in enumerate(items):
        yy = iy + i * 184
        d.rounded_rectangle([64, yy, W - 64, yy + 164], radius=22, fill=LIGHT)
        check(d, 92, yy + 38, 40)
        text(d, (160, yy + 30), t, f_h3, DARK, W - 240)
        text(d, (160, yy + 92), b, font(27), GRAY, W - 240)
    ny = iy + 5 * 184 + 4
    d.rounded_rectangle([64, ny, W - 64, ny + 88], radius=20, fill=PALE)
    text(d, (96, ny + 24), "以汽车缺料检查为例：agent 给建议，人复核，再执行并重新校验",
         font(26, True), DEEP, W - 192)
    img.save(cfg["out"] / "06-governance.png")


# ============================ 07 端到端例子 ============================
def slide_example(cfg):
    img, d = newpage()
    y = header(d, cfg, 7, "一个例子看懂全流程",
               "汽车「缺料检查」智能体：诊断 到 执行")
    steps = [
        ("诊断", "比对未来物料需求 vs 预期库存，识别缺口"),
        ("建议", "调拨附近仓库 / 更新到期前采购单（PO）"),
        ("复核", "计划员 review 建议——人掌控，非 agent 自作主张"),
        ("执行", "计划员请求后，agent 修改 PO 日期等业务对象"),
        ("重跑", "重新运行检查，校验结果回传，给出复核后结论"),
    ]
    iy = y + 6
    for i, (t, b) in enumerate(steps):
        yy = iy + i * 150
        d.rounded_rectangle([64, yy, W - 64, yy + 134], radius=22, fill=LIGHT)
        d.ellipse([92, yy + 38, 160, yy + 106], fill=RED)
        d.text((92 + (68 - d.textlength(str(i + 1), font=font(38, True))) / 2, yy + 50),
               str(i + 1), fill=WHITE, font=font(38, True))
        text(d, (182, yy + 26), t, f_h3, DARK, W - 260)
        text(d, (182, yy + 84), b, font(27), GRAY, W - 260)
        if i < 4:
            arrow_down(d, 126, yy + 134, yy + 150, RED, 4)
    ny = iy + 5 * 150 + 6
    d.rounded_rectangle([64, ny, W - 64, ny + 96], radius=20, fill=PALE)
    text(d, (96, ny + 26), "正是 Supply Chain / Procurement / Quality 三域协同的缩影，而非孤立小工具",
         font(26, True), DEEP, W - 192)
    img.save(cfg["out"] / "07-example.png")



def slide_deepdive(cfg):
    img, d = newpage()
    y = header(d, cfg, 8, "说点实在的（落地前必看）",
               "不是「12 个 agent 已 GA 且全可用」")
    items = [
        ("读 / 写分治", "读走 LN OData REST，写走 ION BOD（OAGIS XML）；多数写路径需要一个 BOD 由 Infor 逻辑落地"),
        ("现实口径", "Infor 自有 MCP servers 自 2026.04 起 limited availability，官方公告并未点名覆盖 LN / M3"),
        ("格局一句话", "Infor 走「你的 agent 跟我们的 agent 对话」的开放路线，对标 SAP 日益受控的 AI 架构"),
    ]
    iy = y + 8
    ih = 168
    for i, (t, b) in enumerate(items):
        yy = iy + i * (ih + 14)
        d.rounded_rectangle([64, yy, W - 64, yy + ih], radius=22, fill=LIGHT)
        d.rounded_rectangle([92, yy + 28, 100, yy + 76], radius=4, fill=RED)
        text(d, (120, yy + 22), t, f_h3, DARK, W - 200)
        text(d, (120, yy + 86), b, font(26), GRAY, W - 200)
    ry = iy + 3 * (ih + 14) + 10
    d.rounded_rectangle([64, ry, W - 64, ry + 172], radius=22, fill="#FFF8E1",
                        outline="#F2C200", width=2)
    tx, ty = 108, ry + 38
    d.polygon([(tx, ty + 34), (tx + 17, ty), (tx + 34, ty + 34)], fill="#F2C200")
    d.text((tx + 11, ty + 15), "!", fill="#8A6D00", font=font(20, True))
    d.text((tx + 50, ry + 24), "口径提醒", fill="#8A6D00", font=font(28, True))
    text(d, (tx + 50, ry + 72), "2026.10 公告未提供可衡量客户成效，也缺逐产品 availability 矩阵。",
         font(25), "#8A6D00", W - 200)
    text(d, (tx + 50, ry + 118), "启用前请向厂商确认：版本 / 地区 / 许可档位 / 实际可用状态。",
         font(25), "#8A6D00", W - 200)
    ny = ry + 172 + 14
    d.rounded_rectangle([64, ny, W - 64, ny + 84], radius=20, fill=PALE)
    text(d, (96, ny + 24), "专题页附 11 条来源链接，可逐项核对（含 ERP Today / Infor 官博 / Pexon）",
         font(25, True), DEEP, W - 192)
    img.save(cfg["out"] / "08-deepdive.png")


# ============================ 09 双入口二维码（仅微信小绿书） ============================
def make_qr(url, target):
    """按整数 box_size 精确绘制，不 resize，保证模块网格对齐可被扫描。"""
    BORDER = 3
    q0 = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_H, border=BORDER)
    q0.add_data(url)
    q0.make(fit=True)
    n = q0.modules_count              # 不含 border 的模块数
    total = n + 2 * BORDER            # 含 border 的总绘制模块数
    box = max(2, target // total)     # 整数像素/模块，网格精确、无缩放
    q = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_H,
                      border=BORDER, box_size=box)
    q.add_data(url)
    q.make(fit=True)
    img = q.make_image(fill_color=DARK, back_color="white")
    return img.convert("RGB")
def slide_qr(cfg):
    img, d = newpage()
    y = header(d, cfg, 9, "两个入口，内容同一份",
               "国内镜像站打开更快；GitHub Pages 是原始发布源，两边一致")
    CW, CH, QS = 460, 612, 360
    cards = [
        (64, "国内镜像站 · 推荐", ["infor-ecosystem-open-resources", ".cuiwenyuan.cn"], RED, PALE),
        (64 + CW + 32, "GitHub Pages", ["cuiwenyuan.github.io", "infor-ecosystem-open-resources"], "#8A8F98", LIGHT),
    ]
    top = y + 4
    for k, (cx, label, host_lines, col, bg) in enumerate(cards):
        d.rounded_rectangle([cx, top, cx + CW, top + CH], radius=26, fill=bg)
        d.rounded_rectangle([cx, top, cx + CW, top + CH], radius=26, outline=col, width=3)
        lf = font(24, True)
        lw = draw_textlen(d, label, lf)
        d.rounded_rectangle([cx + (CW - lw) / 2 - 20, top + 20, cx + (CW + lw) / 2 + 20, top + 20 + 46],
                            radius=23, fill=col)
        d.text((cx + (CW - lw) / 2, top + 29), label, fill=WHITE, font=lf)
        qr = make_qr(URL_CN if k == 0 else URL_GH, QS)
        qw, qh = qr.size
        img.paste(qr, (cx + (CW - qw) // 2, top + 90))
        ly = top + 472
        for ln in host_lines:
            ly = text(d, (cx + 30, ly), ln, font(22, True), DARK if k == 0 else "#4A4F57", CW - 60, 1.24)
        text(d, (cx + 30, ly + 4), "→ /resources/ln-ai-agents-mcp/", font(21), GRAY, CW - 60)

    d.rounded_rectangle([64, top + CH + 20, W - 64, top + CH + 110], radius=22, fill=PALE)
    hint = "微信长按对应二维码 · 都直达「Infor LN AI 智能体架构」专题页"
    d.text(((W - draw_textlen(d, hint, font(29, True))) / 2, top + CH + 46),
           hint, fill=DEEP, font=font(29, True))
    fy = top + CH + 168
    text(d, (64, fy), "国内镜像站：自托管字体、页面零境外前端请求，实测约 0.1 秒",
         font(23), "#666666", W - 128, 1.3)
    text(d, (64, fy + 48), "GitHub Pages：原始发布源，国内访问 0.9~7 秒，偶有超时",
         font(23), "#999999", W - 128, 1.3)
    img.save(cfg["out"] / "09-qrcode.png")


# ============================ 主流程 ============================
def build(platform):
    cfg = PLATFORMS[platform]
    cfg["out"].mkdir(parents=True, exist_ok=True)
    slide_cover(cfg)
    slide_bg(cfg)
    slide_num1(cfg)
    slide_num2(cfg)
    slide_mcp_a2a(cfg)
    slide_governance(cfg)
    slide_example(cfg)
    slide_deepdive(cfg)
    if cfg["qr"]:
        slide_qr(cfg)
        make_qr(URL_CN, 660).save(cfg["out"] / "qrcode-cn.png")
        make_qr(URL_GH, 660).save(cfg["out"] / "qrcode-github-pages.png")
    print(f"[{platform}] saved {len(list(cfg['out'].glob('0*.png')))} images -> {cfg['out']}")


if __name__ == "__main__":
    build("xiaohongshu")
    build("wechat")
