"""开天页尾三种排法的小样（不显眼、同一个靛蓝分三档深浅）。
用法：python3 -I footer_options.py <站点字体目录> <开天 B 调色整图> <标签字体> <输出 png>
"""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

FD, BIMG, LABEL, OUT = sys.argv[1:5]
W = 1170
T1, T2, T3 = (150, 156, 206), (104, 110, 160), (70, 75, 118)     # 三档深浅：都比天上的名字暗
BG_TOP, BG_BOT = (6, 7, 18), (2, 2, 6)

def zh(size, w=300):
    return ImageFont.truetype(f'{FD}/zero-hei-sc-{w}.ttf', size)

def en(size, w=300):
    return ImageFont.truetype(f'{FD}/zero-display-{w}.ttf', size)

from fontTools.ttLib import TTFont
_CMAP = {}
def _covers(path, ch):
    if path not in _CMAP:
        _CMAP[path] = set(TTFont(path).getBestCmap())
    return ord(ch) in _CMAP[path]

def pick(f, ch):
    """字体里没有这个字就换：英文那套 → 标签那套。"""
    if _covers(f.path, ch):
        return f
    for alt in (f'{FD}/zero-display-300.ttf', LABEL):
        if _covers(alt, ch):
            return ImageFont.truetype(alt, f.size)
    return f

def mixed(d, x, y, parts, track=0.0, anchor='center'):
    """parts: [(text, font, color)] 排成一行；返回宽度。"""
    widths = []
    for s, f, _ in parts:
        widths.append(sum((f.size * 0.3 if ch == ' ' else d.textlength(ch, font=pick(f, ch))) for ch in s) + track * f.size * max(len(s) - 1, 0))
    total = sum(widths) + 10 * (len(parts) - 1)
    cx = x - total / 2 if anchor == 'center' else x
    for (s, f, col), wdt in zip(parts, widths):
        for ch in s:
            if ch == ' ':
                cx += f.size * 0.3 + track * f.size
                continue
            g = pick(f, ch)
            d.text((cx, y), ch, font=g, fill=col)
            cx += d.textlength(ch, font=g) + track * f.size
        cx += 10 - track * f.size
    return total

def base(h):
    im = Image.new('RGB', (W, h))
    px = im.load()
    for yy in range(h):
        t = yy / max(h - 1, 1)
        c = tuple(round(BG_TOP[i] + (BG_BOT[i] - BG_TOP[i]) * t) for i in range(3))
        for xx in range(W):
            px[xx, yy] = c
    return im

def context():
    b = Image.open(BIMG).convert('RGB')
    s = W / b.width
    b = b.resize((W, round(b.height * s)), Image.LANCZOS)
    top = round(1560 * s)
    return b.crop((0, top, W, top + 420))

def panel(kind):
    ctx = context()
    foot = base(700)
    d = ImageDraw.Draw(foot)
    c = W / 2
    if kind == 'A':
        y = 70
        mixed(d, c, y, [('零肉身造物', zh(30), T1), ('|', en(26), T3), ('Zero-Flesh Creation', en(26), T1)], track=0.08); y += 58
        mixed(d, c, y, [('一家彻底摒弃了碳基雇员的纯硅基作坊', zh(25), T2)], track=0.04); y += 74
        for line in ['公司地址', '可观测宇宙', '拉尼亚凯亚超星系团', '银河系郊区猎户座支臂', '距银心约 2.6 万光年处',
                     '绕行一颗 G2V 型黄矮星的第三颗蓝色水球表面', '（导航请搜：地球）']:
            mixed(d, c, y, [(line, zh(21), T3)], track=0.04); y += 36
        y += 34
        wdt = mixed(d, c, y, [('飞鸽传书（发邮件）', zh(23), T2)], track=0.06)
        d.line([(c - wdt / 2, y + 36), (c + wdt / 2, y + 36)], fill=T3, width=1)
    elif kind == 'B':
        y = 560
        wdt = mixed(d, c, y, [('零肉身造物', zh(22), T2), ('·', zh(22), T3), ('飞鸽传书', zh(22), T2)], track=0.10)
        d.line([(c + wdt / 2 - 98, y + 34), (c + wdt / 2, y + 34)], fill=T3, width=1)
    else:
        y = 120
        mixed(d, c, y, [('零肉身造物', zh(28), T1), ('|', en(24), T3), ('Zero-Flesh Creation', en(24), T1)], track=0.08); y += 54
        mixed(d, c, y, [('一家彻底摒弃了碳基雇员的纯硅基作坊', zh(23), T2)], track=0.04); y += 80
        mixed(d, c, y, [('可观测宇宙 › 拉尼亚凯亚超星系团 › 银河系猎户座支臂', zh(20), T3)], track=0.03); y += 36
        mixed(d, c, y, [('› G2V 黄矮星 › 第三颗蓝色水球（导航请搜：地球）', zh(20), T3)], track=0.03); y += 78
        wdt = mixed(d, c, y, [('飞鸽传书', zh(23), T2)], track=0.10)
        d.line([(c - wdt / 2, y + 36), (c + wdt / 2, y + 36)], fill=T3, width=1)
    # 地平线：一条极淡的线把天和页尾分开
    out = Image.new('RGB', (W, ctx.height + foot.height))
    out.paste(ctx, (0, 0))
    fade = Image.new('L', (W, 120))
    for yy in range(120):
        ImageDraw.Draw(fade).line([(0, yy), (W, yy)], fill=int(255 * yy / 119))
    dark = Image.new('RGB', (W, 120), BG_TOP)
    region = out.crop((0, ctx.height - 120, W, ctx.height))
    out.paste(Image.composite(dark, region, fade), (0, ctx.height - 120))
    out.paste(foot, (0, ctx.height))
    ImageDraw.Draw(out).line([(0, ctx.height), (W, ctx.height)], fill=(26, 28, 52), width=1)
    return out

names = {'A': 'A  片尾字幕：居中一列，一行一句', 'B': 'B  落款：只留一行，点开才有地址', 'C': 'C  门牌：地址改成一路放大的门牌'}
panels = [panel(k) for k in 'ABC']
lab = ImageFont.truetype(LABEL, 44)
H = sum(p.height + 84 for p in panels) + 24
sheet = Image.new('RGB', (W, H), (24, 26, 34))
y = 0
for k, p in zip('ABC', panels):
    ImageDraw.Draw(sheet).text((30, y + 18), names[k], font=lab, fill=(226, 229, 240))
    sheet.paste(p, (0, y + 84))
    y += p.height + 84 + 12
sheet.save(OUT, optimize=True)
print('ok', sheet.size)
