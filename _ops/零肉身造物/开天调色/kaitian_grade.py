"""开天那一页三个压暗方案的示意（拿 Song 的截图直接调色，只看光和颜色的方向）。
用法：python3 -I kaitian_grade.py <截图> <标签字体> <输出 png>
"""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

SRC, FONT, OUT = sys.argv[1:4]
im = Image.open(SRC).convert('RGB')
W, H = im.size
TOP = 190          # 状态栏以下才是网页
HORIZON = 2100     # 地平线那条细线
REFLECT = 2440     # 再往下是倒影
a = np.asarray(im, dtype=np.float32) / 255.0

def lum(x):
    return x[..., 0] * 0.2126 + x[..., 1] * 0.7152 + x[..., 2] * 0.0722

def set_lum(x, newL):
    L = lum(x)[..., None]
    return np.clip(x * (newL[..., None] / np.maximum(L, 1e-4)), 0, 1)

def saturate(x, s):
    L = lum(x)[..., None]
    s = np.asarray(s, dtype=np.float32)
    if s.ndim == 2:
        s = s[..., None]
    return np.clip(L + (x - L) * s, 0, 1)

def smooth(e0, e1, v):
    t = np.clip((v - e0) / (e1 - e0), 0, 1)
    return t * t * (3 - 2 * t)

ys = np.arange(H, dtype=np.float32)[:, None]
xs = np.arange(W, dtype=np.float32)[None, :]

L0 = lum(a)
PROTECT = smooth(0.50, 0.80, L0)          # 亮的字、星、造物的芯：压暗时护着

def bottom(x, ink):
    """地平线往上一截开始渐暗（字护着）；地平线以下只留页脚的字当片尾字幕，倒影整块去掉。"""
    k = 1 - 0.82 * smooth(HORIZON - 520, HORIZON - 40, ys)
    k = k + (1 - k) * PROTECT * 0.85
    out = x * k[..., None]
    textL = np.clip((L0 - 0.40) / 0.45, 0, 1) ** 1.2
    credits = np.array(ink, dtype=np.float32)[None, None, :] * textL[..., None] * 0.85
    below = (ys >= HORIZON) & (ys < REFLECT)
    out = np.where(below[..., None], credits, out)
    out = np.where((ys >= REFLECT)[..., None], 0.0, out)
    out[:TOP] = a[:TOP]
    return np.clip(out, 0, 1)

def grade_a(x):
    """A 留五色、压一半光：中间调压下去，最亮的星、字、造物留着；颜色降饱和。"""
    L = lum(x)
    y = set_lum(x, L ** 2.2)
    y = saturate(y, 0.6)
    vign = 1 - 0.35 * smooth(0.35, 0.95, np.hypot((xs - W / 2) / (W / 2), (ys - H * 0.45) / (H * 0.55)))
    y = y * vign[..., None]
    return bottom(y, (0.86, 0.84, 0.92))

def grade_b(x):
    """B 一色到底 + 一点金：整片天收成靛蓝一个色、深浅分层；只有太阳留金色。"""
    L = lum(x) ** 1.7
    stops = np.array([[0.00, 0.012, 0.016, 0.045],
                      [0.30, 0.070, 0.085, 0.230],
                      [0.65, 0.360, 0.380, 0.680],
                      [1.00, 0.930, 0.935, 1.000]], dtype=np.float32)
    mono = np.zeros_like(x)
    for c in range(3):
        mono[..., c] = np.interp(L, stops[:, 0], stops[:, c + 1])
    mx = x.max(axis=2); mn = x.min(axis=2)
    S = (mx - mn) / np.maximum(mx, 1e-4)
    r, g, b = x[..., 0], x[..., 1], x[..., 2]
    hue = (np.degrees(np.arctan2(np.sqrt(3) * (g - b), 2 * r - g - b)) + 360) % 360
    gold = smooth(0.18, 0.35, S) * smooth(0.40, 0.60, mx) * (1 - smooth(8, 22, np.abs(hue - 50)))
    from PIL import ImageFilter
    gm = Image.fromarray((gold * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(28))
    gold = np.clip(np.asarray(gm, dtype=np.float32) / 255.0 * 1.8, 0, 1)
    warm = np.stack([L ** 0.9 * 1.0, L ** 0.95 * 0.80, L * 0.42], axis=2)
    y = mono * (1 - gold[..., None]) + np.clip(warm, 0, 1) * gold[..., None]
    return bottom(y, (0.72, 0.74, 0.96))

def grade_c(x):
    """C 只亮一束光：天几乎是黑白的，光照到的地方才有颜色；跟开场门后那束光对上。"""
    L = lum(x)
    y = set_lum(x, L ** 2.0)
    d = np.hypot((xs - W * 0.42) / (W * 0.70), (ys - H * 0.36) / (H * 0.30))
    light = 1 - smooth(0.25, 1.05, d)                    # 1 在光里，0 在外面
    y = saturate(y, 0.08 + 0.92 * light)[..., :]
    f = 0.28 + 0.72 * light
    f = f + (1 - f) * PROTECT * 0.8           # 字照样亮着
    y = y * f[..., None]
    warm = np.array([1.0, 0.86, 0.66], dtype=np.float32) * 0.05 * (light ** 2)[..., None]
    y = np.clip(y + warm, 0, 1)
    return bottom(y, (0.96, 0.88, 0.74))

panels = [('现在', a), ('A  留五色，压一半光', grade_a(a)), ('B  一色到底 + 一点金', grade_b(a)), ('C  只亮一束光', grade_c(a))]
pw = W // 2
ph = int(H * pw / W)
sheet = Image.new('RGB', (pw * 2 + 12, ph * 2 + 12 + 2 * 70), (24, 26, 34))
f = ImageFont.truetype(FONT, 40)
for i, (name, arr) in enumerate(panels):
    p = Image.fromarray((np.clip(arr, 0, 1) * 255).astype(np.uint8)).resize((pw, ph), Image.LANCZOS)
    cx, cy = (i % 2) * (pw + 12), (i // 2) * (ph + 70 + 12)
    d = ImageDraw.Draw(sheet)
    d.text((cx + 18, cy + 14), name, font=f, fill=(225, 228, 238))
    sheet.paste(p, (cx, cy + 70))
    Image.fromarray((np.clip(arr, 0, 1) * 255).astype(np.uint8)).save(OUT.replace('.png', f'-{i}.png'))
sheet.save(OUT, optimize=True)
print('ok', sheet.size)
