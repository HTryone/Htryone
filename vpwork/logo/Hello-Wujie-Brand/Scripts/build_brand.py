# -*- coding: utf-8 -*-
"""
无界云（Hello Wujie）品牌资源一键生成脚本 v4
==============================================
从母版 SVG（父目录下的 Gemini11_Generated_Image_ebj6fjebj6fjebj6.svg）
生成全套品牌资源：Logo / Icon / App-Icon / Favicon / Social / Monochrome / SVG / PNG。

用法（在 Scripts 目录下执行）:
    python build_brand.py

改文字 / 字号 / 颜色 / 间距：直接改下面的「可调参数」区，然后重跑。
详细说明见同目录《维护指南.md》。
"""
import os
from PIL import Image, ImageFont
import resvg_py

# ============================================================
# 可调参数区（改这里，别改下面的绘图逻辑）
# ============================================================
MASTER_NAME = "Gemini11_Generated_Image_ebj6fjebj6fjebj6.svg"  # 母版 SVG（位于品牌包上级目录）
OUT_DIR_NAME = "Hello-Wujie-Brand"                             # 输出文件夹名

WORDMARK = "无界云"        # Logo 锁排文字
SLOGAN = "Hello 无界"      # 社交卡文案（官网口径）

INK = "#111111"            # 默认 Logo 色（浅色背景用）
BLACK = "#000000"          # 单色版纯黑
BLUE = "#2563EB"           # 品牌蓝（彩色版 / 头像底）
WHITE = "#FFFFFF"          # 深色背景上的 Logo 色
DARKBG = "#0B1220"         # 深色底（ondark / 社交卡背景）

H_FONT_SIZE = 150          # 横版字号（图形高 300，字高约占 50%）
H_GAP = 70                 # 横版图形与文字间距
S_FONT_SIZE = 140          # 竖版字号
S_GAP = 36                 # 竖版图形与文字间距（视觉间距）
SOCIAL_MARK = 0.48         # 社交卡图形高度（占卡片高比例）
SOCIAL_FONT = 0.28         # 社交卡字号（占卡片高比例）
MARK_LIFT = 0.02           # 图形视觉上移量（占图形边长比例，横版/竖版/社交卡统一用）
MARK_PAD = 0.12            # mark 母版类画布留白（占图形长边比例，越大留白越多）

# 中文字体候选（按顺序找第一个存在的；非 Windows 系统请把字体文件路径加进来）
FONT_CANDIDATES = [
    "C:/Windows/Fonts/msyhbd.ttc",        # 微软雅黑 Bold（Windows 自带）
    "C:/Windows/Fonts/simhei.ttf",        # 黑体（备选）
    "/System/Library/Fonts/PingFang.ttc", # macOS 苹方（备选）
]
FONT_FAMILY = "Microsoft YaHei"  # 写进 SVG 的 font-family

# ============================================================
# 路径解析（相对本脚本定位，整个文件夹搬走也能跑）
# ============================================================
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
BRAND_DIR = os.path.dirname(SCRIPT_DIR)                    # Hello-Wujie-Brand/
BASE = os.path.dirname(BRAND_DIR)                          # 品牌包上级目录（母版所在处）
MASTER = os.path.join(BASE, MASTER_NAME)
OUT = os.path.join(BASE, OUT_DIR_NAME)
TEM = os.path.join(SCRIPT_DIR, "_temp")

VBOX = (0, 0, 1434, 880)  # 母版 SVG 的 viewBox，换母版时同步改

# ============================================================
# 依赖与基础函数
# ============================================================
def _find_font():
    for p in FONT_CANDIDATES:
        if os.path.exists(p):
            return p
    raise FileNotFoundError(
        "找不到中文字体。请在 FONT_CANDIDATES 里加入本机中文粗体字体的完整路径。")

FONT_PATH = _find_font()
_fc = {}

def tw(s, fs):
    """测量文字渲染宽度，用于排版。"""
    if fs not in _fc:
        _fc[fs] = ImageFont.truetype(FONT_PATH, fs)
    return _fc[fs].getlength(s)

with open(MASTER, encoding="utf-8") as f:
    PATH_D = f.read().split('d="', 1)[1].split('"', 1)[0]

os.makedirs(TEM, exist_ok=True)
for d in ("App-Icon", "Favicon"):
    os.makedirs(os.path.join(OUT, d), exist_ok=True)

def write(name, content):
    p = os.path.join(TEM, name)
    with open(p, "w", encoding="utf-8") as f:
        f.write(content)
    return p

def path_in(vb, x, y, size, fill):
    """把母版图形放进 x,y,size 的框里，等比缩放居中。"""
    vx, vy, vw, vh = vb
    s = size / max(vw, vh)
    ox = x + (size - vw * s) / 2
    oy = y + (size - vh * s) / 2
    return (f'<g transform="translate({ox:.2f},{oy:.2f}) scale({s:.6f}) '
            f'translate({-vx},{-vy})"><path d="{PATH_D}" fill="{fill}"/></g>')

def render(svg_path, out_png, w=None, h=None, bg=None):
    kw = {"sans_serif_family": FONT_FAMILY}
    if w is not None: kw["width"] = int(w)
    if h is not None: kw["height"] = int(h)
    if bg is not None: kw["background"] = bg
    data = resvg_py.svg_to_bytes(svg_path=svg_path, **kw)
    if not isinstance(data, (bytes, bytearray)):
        data = bytes(data)
    with open(out_png, "wb") as f:
        f.write(data)

def ink_bbox(path_svg, w=1434, h=880):
    """渲染母版并测量图形实际占用的区域（用于自动居中和去多余留白）。"""
    tmp = os.path.join(TEM, "_bbox.png")
    render(path_svg, tmp, w, h, bg="#ffffff")
    im = Image.open(tmp).convert("L")
    bb = im.point(lambda v: 255 if v < 128 else 0).getbbox()
    os.remove(tmp)
    return bb

# ---------- 测量母版，得出三种画布 ----------
bbox = ink_bbox(write("m0.svg",
    f'<svg xmlns="http://www.w3.org/2000/svg" width="1434" height="880" viewBox="0 0 1434 880">'
    f'<path d="{PATH_D}" fill="{INK}"/></svg>'))
x0, y0, x1, y1 = bbox
gw, gh = x1 - x0, y1 - y0
print("母版图形实测区域:", bbox)

pad = max(gw, gh) * 0.06
side = max(gw, gh) * 1.25
cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
vb_icon = (cx - side / 2, cy - side / 2, side, side)   # 方形画布（图标用，留白多）
p2 = max(gw, gh) * 0.04
vb_tight = (x0 - p2, y0 - p2, gw + 2 * p2, gh + 2 * p2)  # 紧贴画布（竖版用，避免大空隙）
pad_m = max(gw, gh) * MARK_PAD
vb_mark = (x0 - pad_m, y0 - pad_m, gw + 2 * pad_m, gh + 2 * pad_m)  # 图形居中画布（原始比例输出用）
mark_w, mark_h = vb_mark[2], vb_mark[3]

# ============================================================
# SVG 构件
# ============================================================
def mark_svg(vb, w, h, fill, bgrect=None):
    vx, vy, vw, vh = vb
    # rect 必须按 viewBox 坐标系全幅覆盖，否则深底只盖住一角
    rect = f'<rect x="{vx:.2f}" y="{vy:.2f}" width="{vw:.2f}" height="{vh:.2f}" fill="{bgrect}"/>' if bgrect else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
            f'viewBox="{vx:.2f} {vy:.2f} {vw:.2f} {vh:.2f}">{rect}'
            f'<path d="{PATH_D}" fill="{fill}"/></svg>')

def lockup_horizontal(fill, fname, bgrect=None, text=None, m=300, fs=None, gap=None):
    """横版锁排：图形左 + 文字右。m=图形边长，fs=字号，gap=间距。"""
    text = text or WORDMARK
    fs = fs or H_FONT_SIZE
    gap = gap or H_GAP
    pad = 24
    w = int(pad + m + gap + tw(text, fs) + pad + 14)
    h = m + 2 * pad
    ty = h / 2 + fs * 0.36
    up = m * MARK_LIFT
    rect = f'<rect width="{w}" height="{h}" fill="{bgrect}"/>' if bgrect else ""
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
           f'{rect}{path_in(vb_icon, pad, pad - up, m, fill)}'
           f'<text x="{pad + m + gap}" y="{ty:.1f}" font-family="{FONT_FAMILY}" '
           f'font-weight="bold" font-size="{fs}" fill="{fill}">{text}</text></svg>')
    return write(fname, svg), w, h

def lockup_stacked(fill, fname, bgrect=None, text=None, m=420, fs=None, gap=None):
    """竖版锁排：图形上 + 文字下。用紧贴画布，避免图形上下大留白。"""
    text = text or WORDMARK
    fs = fs or S_FONT_SIZE
    gap = gap or S_GAP
    pad = 40
    up = m * MARK_LIFT
    w = int(max(m, tw(text, fs)) + 2 * pad)
    h = int(pad + m + gap + fs + pad)
    rect = f'<rect width="{w}" height="{h}" fill="{bgrect}"/>' if bgrect else ""
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
           f'{rect}{path_in(vb_tight, (w - m) / 2, pad - up, m, fill)}'
           f'<text x="{w / 2}" y="{pad + m + gap + fs * 0.80:.1f}" text-anchor="middle" '
           f'font-family="{FONT_FAMILY}" font-weight="bold" font-size="{fs}" fill="{fill}">{text}</text></svg>')
    return write(fname, svg), w, h

def social(fname, w, h, bg, fg, mode):
    """社交成品图。mode: lockup=图形+标语横排 / avatar=居中纯图形。"""
    if mode == "lockup":
        m = int(h * SOCIAL_MARK); fs = int(h * SOCIAL_FONT); gap = int(h * 0.08)
        limit = w * 0.9  # 内容最多占卡片宽 90%，超了就整体等比缩小（防文字溢出）
        while m + gap + tw(SLOGAN, fs) > limit:
            m *= 0.95
            fs *= 0.95
        m = int(m); fs = int(fs)
        total = m + gap + tw(SLOGAN, fs)
        cx0 = (w - total) / 2
        up = m * MARK_LIFT
        body = (path_in(vb_icon, cx0, h / 2 - m / 2 - up, m, fg) +
                f'<text x="{cx0 + m + gap:.1f}" y="{h / 2 + fs * 0.36:.1f}" font-family="{FONT_FAMILY}" '
                f'font-weight="bold" font-size="{fs}" fill="{fg}">{SLOGAN}</text>')
    else:
        m = h * 0.62
        body = path_in(vb_icon, (w - m) / 2, (h - m) / 2, m, fg)
    return write(fname, (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
                         f'viewBox="0 0 {w} {h}"><rect width="{w}" height="{h}" fill="{bg}"/>'
                         f'{body}</svg>'))

def png(svg_path, rel, w, h, bg=None):
    out = os.path.normpath(os.path.join(OUT, rel))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    render(svg_path, out, w, h, bg=bg)

def jpg(svg_path, rel, w, h, bg="#ffffff", quality=92):
    """JPG 不支持透明：渲染到临时 PNG（带背景）后转存 JPG。"""
    tmp_png = os.path.join(TEM, "_jpg_tmp.png")
    render(svg_path, tmp_png, w, h, bg=bg)
    out = os.path.normpath(os.path.join(OUT, rel))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    Image.open(tmp_png).convert("RGB").save(out, format="JPEG", quality=quality)
    os.remove(tmp_png)

def svgout(svg_path, rel):
    out = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(svg_path, encoding="utf-8") as f, open(out, "w", encoding="utf-8") as g:
        g.write(f.read())

# ============================================================
# 生成清单（想增删产物，改这里）
# ============================================================
lh_t, lw, lh_h = lockup_horizontal(INK, "l1.svg")
lh_d, _, _ = lockup_horizontal(WHITE, "l2.svg", bgrect=DARKBG)
ls_t, lsw, ls_h = lockup_stacked(INK, "l3.svg")
ls_d, lsdw, lsdh = lockup_stacked(WHITE, "l5.svg", bgrect=DARKBG)
icon = write("i1.svg", mark_svg(vb_icon, 512, 512, INK))
icon_w = write("iw.svg", mark_svg(vb_icon, 512, 512, WHITE))                  # 白形透明底（深色 UI 用）
icon_od = write("iod.svg", mark_svg(vb_icon, 512, 512, WHITE, bgrect=DARKBG))  # 自带深底（可直接预览）

# Logo/
svgout(icon, "Logo/logo-square.svg")
svgout(lh_t, "Logo/logo-horizontal.svg")
svgout(ls_t, "Logo/logo-stacked.svg")
svgout(lh_d, "Logo/logo-horizontal-ondark.svg")
svgout(write("l4.svg", mark_svg(vb_icon, 512, 512, WHITE, bgrect=DARKBG)), "Logo/logo-square-ondark.svg")
svgout(ls_d, "Logo/logo-stacked-ondark.svg")
png(icon, "Logo/logo-square.png", 1024, 1024)
png(icon, "Logo/logo-square-whitebg.png", 1024, 1024, bg="#ffffff")
png(write("l4.svg", mark_svg(vb_icon, 512, 512, WHITE, bgrect=DARKBG)), "Logo/logo-square-ondark.png", 1024, 1024)
png(lh_t, "Logo/logo-horizontal.png", 2000, int(2000 * lh_h / lw))
png(lh_t, "Logo/logo-horizontal-whitebg.png", 2000, int(2000 * lh_h / lw), bg="#ffffff")
png(lh_d, "Logo/logo-horizontal-ondark.png", 2000, int(2000 * lh_h / lw))
png(ls_t, "Logo/logo-stacked.png", 1200, int(1200 * ls_h / lsw))
png(ls_t, "Logo/logo-stacked-whitebg.png", 1200, int(1200 * ls_h / lsw), bg="#ffffff")
png(ls_d, "Logo/logo-stacked-ondark.png", 1200, int(1200 * lsdh / lsdw))

# Icon/
svgout(icon, "Icon/icon.svg")
svgout(icon_w, "Icon/icon-white.svg")       # 白形透明底，白底查看器里看着"空白"属正常
svgout(icon_od, "Icon/icon-ondark.svg")     # 自带深底，可直接预览
for s in (16, 24, 32, 48, 64, 128, 256, 512):
    png(icon, f"Icon/icon-{s}.png", s, s)
    png(icon_w, f"Icon/icon-white-{s}.png", s, s)

# App-Icon/
Image.open(os.path.join(OUT, "Icon", "icon-512.png")).save(
    os.path.join(OUT, "App-Icon", "app-icon.ico"), format="ICO",
    sizes=[(256, 256), (128, 128), (64, 64), (48, 48), (32, 32), (16, 16)])
for s in (512, 256, 192):
    png(icon, f"App-Icon/app-icon-{s}.png", s, s)
png(icon_w, "App-Icon/app-icon-white-512.png", 512, 512)
png(icon_od, "App-Icon/app-icon-ondark-512.png", 512, 512)

# Favicon/
Image.open(os.path.join(OUT, "Icon", "icon-256.png")).save(
    os.path.join(OUT, "Favicon", "favicon.ico"), format="ICO",
    sizes=[(48, 48), (32, 32), (16, 16)])
for s in (16, 32, 48):
    png(icon, f"Favicon/favicon-{s}.png", s, s)
for s in (16, 32):
    png(icon_w, f"Favicon/favicon-white-{s}.png", s, s)

# Social/
png(social("s1.svg", 1200, 630, DARKBG, WHITE, "lockup"), "Social/og-image-1200x630.png", 1200, 630)
png(social("s2.svg", 1200, 675, DARKBG, WHITE, "lockup"), "Social/twitter-card-1200x675.png", 1200, 675)
png(social("s3.svg", 1500, 500, DARKBG, WHITE, "lockup"), "Social/x-header-1500x500.png", 1500, 500)
png(social("s4.svg", 400, 400, BLUE, WHITE, "avatar"), "Social/avatar-400x400.png", 400, 400)

# Monochrome/
mb = write("mo1.svg", mark_svg(vb_mark, 1434, int(1434 * mark_h / mark_w), BLACK))
lb, _, _ = lockup_horizontal(BLACK, "mo2.svg")
mw = write("mo3.svg", mark_svg(vb_mark, 1434, int(1434 * mark_h / mark_w), WHITE, bgrect=DARKBG))
lwd, _, _ = lockup_horizontal(WHITE, "mo4.svg", bgrect=DARKBG)
svgout(mb, "Monochrome/mark-black.svg")
svgout(lb, "Monochrome/lockup-black.svg")
svgout(mw, "Monochrome/mark-white-ondark.svg")
svgout(lwd, "Monochrome/lockup-white-ondark.svg")
png(mb, "Monochrome/mark-black.png", 1024, int(1024 * mark_h / mark_w))
png(lb, "Monochrome/lockup-black.png", 1600, int(1600 * lh_h / lw))
png(mw, "Monochrome/mark-white-ondark.png", 1024, int(1024 * mark_h / mark_w))
png(lwd, "Monochrome/lockup-white-ondark.png", 1600, int(1600 * lh_h / lw))

# SVG/
svgout(write("sv1.svg", mark_svg(vb_mark, 1434, int(1434 * mark_h / mark_w), INK)), "SVG/wujie-mark.svg")
svgout(write("sv2.svg", mark_svg(vb_mark, 1434, int(1434 * mark_h / mark_w), BLUE)), "SVG/wujie-mark-color.svg")
svgout(write("sv3.svg", mark_svg(vb_icon, 512, 512, INK)), "SVG/wujie-icon-square.svg")
svgout(write("sv4.svg", mark_svg(vb_icon, 512, 512, BLUE)), "SVG/wujie-icon-square-color.svg")
svgout(lh_t, "SVG/wujie-lockup-horizontal.svg")
svgout(ls_t, "SVG/wujie-lockup-stacked.svg")
svgout(lh_d, "SVG/wujie-lockup-horizontal-ondark.svg")

# PNG/
png(icon, "PNG/logo-square-2048-whitebg.png", 2048, 2048, bg="#ffffff")
png(icon, "PNG/logo-square-2048-transparent.png", 2048, 2048)
png(write("sv1.svg", mark_svg(vb_mark, 2048, int(2048 * mark_h / mark_w), INK)),
    "PNG/mark-2048-whitebg.png", 2048, int(2048 * mark_h / mark_w), bg="#ffffff")
png(write("sv1.svg", mark_svg(vb_mark, 2048, int(2048 * mark_h / mark_w), INK)),
    "PNG/mark-2048-transparent.png", 2048, int(2048 * mark_h / mark_w))
png(lh_t, "PNG/logo-horizontal-3200-whitebg.png", 3200, int(3200 * lh_h / lw), bg="#ffffff")
png(lh_t, "PNG/logo-horizontal-3200-transparent.png", 3200, int(3200 * lh_h / lw))
png(ls_t, "PNG/logo-stacked-2400-whitebg.png", 2400, int(2400 * ls_h / lsw), bg="#ffffff")
png(ls_t, "PNG/logo-stacked-2400-transparent.png", 2400, int(2400 * ls_h / lsw))

# ---------- JPG/（不透明成品：白底为主 + 社交卡；JPG 无透明，故无白色单色版） ----------
jpg(icon, "JPG/logo-square-1024.jpg", 1024, 1024)
jpg(lh_t, "JPG/logo-horizontal-2000.jpg", 2000, int(2000 * lh_h / lw))
jpg(ls_t, "JPG/logo-stacked-1200.jpg", 1200, int(1200 * ls_h / lsw))
jpg(write("sv1.svg", mark_svg(vb_mark, 2048, int(2048 * mark_h / mark_w), INK)),
    "JPG/mark-2048.jpg", 2048, int(2048 * mark_h / mark_w))
jpg(mb, "JPG/mark-black-1024.jpg", 1024, int(1024 * mark_h / mark_w))
jpg(lb, "JPG/lockup-black-1600.jpg", 1600, int(1600 * lh_h / lw))
jpg(write("j5.svg", mark_svg(vb_icon, 1024, 1024, WHITE, bgrect=DARKBG)),
    "JPG/logo-square-ondark-1024.jpg", 1024, 1024)
jpg(write("j6.svg", mark_svg(vb_mark, 1024, int(1024 * mark_h / mark_w), WHITE, bgrect=DARKBG)),
    "JPG/mark-white-ondark-1024.jpg", 1024, int(1024 * mark_h / mark_w))
jpg(social("j1.svg", 1200, 630, DARKBG, WHITE, "lockup"), "JPG/og-image-1200x630.jpg", 1200, 630)
jpg(social("j2.svg", 1200, 675, DARKBG, WHITE, "lockup"), "JPG/twitter-card-1200x675.jpg", 1200, 675)
jpg(social("j3.svg", 1500, 500, DARKBG, WHITE, "lockup"), "JPG/x-header-1500x500.jpg", 1500, 500)
jpg(social("j4.svg", 400, 400, BLUE, WHITE, "avatar"), "JPG/avatar-400x400.jpg", 400, 400)

# ---------- Templates/ 模板文件夹：每个标志的母版，每次运行自动同步 ----------
TPL = os.path.join(OUT, "Templates")
os.makedirs(TPL, exist_ok=True)
import shutil
shutil.copy(MASTER, os.path.join(TPL, "00-原始模板-勿编辑.svg"))
svgout(write("t1.svg", mark_svg(vb_mark, 1600, int(1600 * mark_h / mark_w), INK)),
       "Templates/01-wujie-mark-optimized.svg")
svgout(write("t2.svg", mark_svg(vb_mark, 1600, int(1600 * mark_h / mark_w), BLUE)),
       "Templates/02-wujie-mark-color.svg")
svgout(write("t3.svg", mark_svg(vb_icon, 512, 512, INK)), "Templates/03-icon-square.svg")
svgout(write("t4.svg", mark_svg(vb_icon, 512, 512, BLUE)), "Templates/04-icon-square-color.svg")
svgout(lh_t, "Templates/05-lockup-horizontal.svg")
svgout(lh_d, "Templates/06-lockup-horizontal-ondark.svg")
svgout(ls_t, "Templates/07-lockup-stacked.svg")
svgout(social("t9.svg", 1200, 630, DARKBG, WHITE, "lockup"), "Templates/08-social-og-master.svg")
shutil.rmtree(TEM, ignore_errors=True)
print("全部资源已生成 →", OUT)
print("模板文件夹 →", TPL)
