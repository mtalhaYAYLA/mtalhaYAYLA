#!/usr/bin/env python3
"""Builds the README graphics. Edit the texts in T, then run: python3 tools/build.py"""
from html import escape as e
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"
BG, CARD, LINE, CY, TX, MU, GR, RD = "#100028", "#1b0a3d", "#3a2470", "#00bfe7", "#ffffff", "#b9aed6", "#4ade80", "#fb7185"

T = {
    "en": {
        "impact": [("15 → 1.38 min", "glass test time (ECE R-43)"), ("97.9%", "cap and fill defect accuracy"),
                   ("45,000 / hour", "bottles, designed line speed"), ("700+", "automated tests in 3 products")],
        "now": [("GOZLE", "gozle", ["Checks every packing step on", "camera against a recipe"]),
                ("Fleet management", "fleet", ["Monitor, update and control", "many stations from one panel"]),
                ("ILGE-DESK", "desk", ["Secure remote desktop for", "Linux, Windows and macOS"]),
                ("ILGE-HUB", "hub", ["Self-hosted Git server that", "works fully offline"])],
        "flow": [("Capture", ["Industrial cameras", "RTSP, PLC signals"]), ("AI service", ["Detection, tracking", "TensorRT, DeepStream"]),
                 ("Logic service", ["Process rules", "and recipes"]), ("Operator", ["Live screen", "Reports, reject signal"])],
        "base": ["Docker Compose", "Regression tests in the build", "Offline install", "One-command rollback"],
        "bottles": ["OK", "NO CAP", "LIFTED CAP", "WRONG COLOR", "LOW FILL"],
        "monitor": ["Containers", "New error found", "Email sent"], "pipe": [("Source", "uridecodebin", "RTSP, video files"), ("Decode", "nvv4l2decoder", "GPU, NVDEC"), ("Batch", "nvstreammux", "Many cameras"), ("Infer", "nvinfer", "TensorRT FP16"), ("Track", "nvtracker", "Object IDs"), ("Output", "nvdsosd", "Overlay, RTSP")],
        "tofas": {"title": "Worker activity by production line", "legend": ["Working", "Standing", "Walking"],
                  "rows": [("Assembly", "operations, cycles", [(0, 26), (1, 12), (0, 22), (2, 10), (0, 30)]), ("Die shop", "die number by OCR", [(2, 12), (0, 34), (1, 16), (0, 28), (2, 10)]), ("Suspension", "30 min reports", [(0, 18), (2, 14), (0, 30), (1, 20), (0, 18)])]},
        "ugurlu": {"title": "Machine and robot status", "legend": ["Running", "Idle", "Robot cycle", "Abnormal"],
                   "rows": [("Glass machine", "running or stopped", [(0, 34), (1, 14), (0, 26), (3, 10), (0, 16)]), ("Robot", "cycle times", [(2, 14), (1, 4), (2, 14), (1, 4), (2, 14), (1, 4), (2, 22), (1, 6), (2, 18)]), ("Shift report", "total durations", [(0, 32), (1, 10), (0, 34), (3, 8), (0, 16)])]},
        "track": ["YOU DRAW", "TRACKED", "PLEASE CHECK"], "alt": ["Results", "Projects at ILGE AI", "Architecture"],
    },
    "tr": {
        "impact": [("15 → 1,38 dk", "cam test süresi (ECE R-43)"), ("%97,9", "kapak ve dolum hatası doğruluğu"),
                   ("45.000 / saat", "şişe, tasarlanan hat hızı"), ("700+", "otomatik test, 3 üründe")],
        "now": [("GOZLE", "gozle", ["Her paketleme adımını kamerayla", "reçeteye göre kontrol eder"]),
                ("Filo yönetimi", "fleet", ["Sahadaki istasyonları tek", "panelden izler ve günceller"]),
                ("ILGE-DESK", "desk", ["Linux, Windows ve macOS için", "güvenli uzak masaüstü"]),
                ("ILGE-HUB", "hub", ["Tamamen internetsiz çalışan", "şirket içi Git sunucusu"])],
        "flow": [("Görüntü alma", ["Endüstriyel kamera", "RTSP, PLC sinyali"]), ("AI servisi", ["Tespit, takip", "TensorRT, DeepStream"]),
                 ("Logic servisi", ["Süreç kuralları", "ve reçeteler"]), ("Operatör", ["Canlı ekran", "Rapor, red sinyali"])],
        "base": ["Docker Compose", "Build içinde regresyon testi", "İnternetsiz kurulum", "Tek komutla geri alma"],
        "bottles": ["OK", "KAPAK YOK", "KALKIK KAPAK", "YANLIŞ RENK", "EKSİK DOLUM"],
        "monitor": ["Konteynerler", "Yeni hata bulundu", "E-posta gitti"], "pipe": [("Kaynak", "uridecodebin", "RTSP, video"), ("Çözme", "nvv4l2decoder", "GPU, NVDEC"), ("Toplama", "nvstreammux", "Çok kamera"), ("Çıkarım", "nvinfer", "TensorRT FP16"), ("Takip", "nvtracker", "Nesne kimliği"), ("Çıktı", "nvdsosd", "Çizim, RTSP")],
        "tofas": {"title": "Üretim hattına göre işçi aktivitesi", "legend": ["Çalışıyor", "Duruyor", "Yürüyor"],
                  "rows": [("Montaj", "operasyon, çevrim", [(0, 26), (1, 12), (0, 22), (2, 10), (0, 30)]), ("Kalıp", "OCR ile kalıp no", [(2, 12), (0, 34), (1, 16), (0, 28), (2, 10)]), ("Süspansiyon", "30 dk raporlar", [(0, 18), (2, 14), (0, 30), (1, 20), (0, 18)])]},
        "ugurlu": {"title": "Makine ve robot durumu", "legend": ["Çalışıyor", "Bekliyor", "Robot çevrimi", "Anormal"],
                   "rows": [("Cam makinesi", "çalışıyor / durdu", [(0, 34), (1, 14), (0, 26), (3, 10), (0, 16)]), ("Robot", "çevrim süreleri", [(2, 14), (1, 4), (2, 14), (1, 4), (2, 14), (1, 4), (2, 22), (1, 6), (2, 18)]), ("Vardiya raporu", "toplam süreler", [(0, 32), (1, 10), (0, 34), (3, 8), (0, 16)])]},
        "track": ["SEN ÇİZ", "TAKİP EDİLDİ", "KONTROL ET"], "alt": ["Sonuçlar", "İLGE AI projeleri", "Mimari"],
    },
}

CSS = """<style>text{font-family:'Segoe UI',Ubuntu,'Helvetica Neue',Arial,sans-serif}
.p{animation:p 2.4s ease-in-out infinite}.b{animation:b 5s ease-in-out infinite}.d{stroke-dasharray:5 7;animation:d 1.2s linear infinite}
.s{animation:s 4s ease-in-out infinite}.m{animation:m 6s linear infinite}
@keyframes p{50%{opacity:.35}}@keyframes b{0%,100%{transform:translateX(0)}50%{transform:translateX(16px)}}
@keyframes d{to{stroke-dashoffset:-24}}@keyframes s{0%,100%{transform:translateY(0)}50%{transform:translateY(62px)}}
@keyframes m{to{transform:translateX(-90px)}}@media(prefers-reduced-motion:reduce){*{animation:none!important}}</style>"""


def t(x, y, s, size=14, fill=TX, w=400, a="start"):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{w}" text-anchor="{a}">{e(s)}</text>'


def r(x, y, w, h, fill=CARD, st=LINE, rx=10, ex=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{st}" {ex}/>'


def svg(w, h, body, title, bg=True):
    back = r(.5, .5, w - 1, h - 1, BG, LINE, 14) if bg else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" '
            f'aria-label="{e(title)}"><title>{e(title)}</title>{CSS}{back}{body}</svg>')


def box(x, y, w, h, label, c=CY, cls=""):
    lw = 8 + len(label) * 6.2
    return (f'<g class="{cls}"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" fill-opacity=".08" stroke="{c}" stroke-width="2"/>'
            f'<rect x="{x-1}" y="{y-14}" width="{lw}" height="14" fill="{c}"/>{t(x+3, y-3.5, label, 10, BG, 700)}</g>')


# ---- small illustrations, each drawn on a 170x110 stage
def art(kind):
    g = r(0, 0, 170, 110, "#0a001c", LINE, 8)
    if kind == "gozle":
        g += f'<path d="M0 92H170" stroke="{LINE}" stroke-width="3"/>'
        g += f'<path d="M48 48l36-12 36 12v40l-36 8-36-8z" fill="#8a5a2b"/><path d="M48 48l36 10 36-10-36-12z" fill="#b9803f"/><path d="M84 58v38" stroke="#5d3a18" stroke-width="2"/>'
        g += box(40, 32, 90, 68, "box 0.98") + f'<path class="s" d="M36 34H134" stroke="{GR}" stroke-width="2" opacity=".8"/>'
        g += f'<circle cx="152" cy="18" r="9" fill="{GR}"/><path d="M148 18l3 3 5-6" stroke="{BG}" stroke-width="2" fill="none"/>'
    elif kind == "fleet":
        for i in range(12):
            x, y = 12 + (i % 4) * 38, 12 + (i // 4) * 31
            c = CY if i == 6 else GR
            g += r(x, y, 32, 24, CARD, LINE, 4) + f'<circle class="{"p" if i in (1, 6, 8) else ""}" cx="{x+24}" cy="{y+8}" r="3" fill="{c}"/>'
            g += f'<path d="M{x+6} {y+16}h{10+(i*5)%12}" stroke="{c}" stroke-width="2"/>'
    elif kind == "desk":
        for x in (12, 106):
            g += r(x, 30, 52, 36, CARD, CY, 4) + f'<path d="M{x+26} 66v8M{x+14} 75h24" stroke="{CY}" stroke-width="2"/>'
        g += f'<path d="M20 40h22M20 48h30M20 56h16" stroke="{MU}" stroke-width="2"/><path d="M114 40h22M114 48h30M114 56h16" stroke="{MU}" stroke-width="2"/>'
        g += f'<path class="d" d="M66 48H104" stroke="{GR}" stroke-width="2"/>'
        g += f'<rect x="78" y="45" width="14" height="11" rx="2" fill="{GR}"/><path d="M81 45v-4a4 4 0 0 1 8 0v4" stroke="{GR}" stroke-width="2" fill="none"/>'
    else:
        g += f'<path d="M24 80H146M50 80C62 80 62 50 74 50H112C124 50 124 80 134 80" stroke="{CY}" stroke-width="3" fill="none"/><path d="M80 50C88 50 88 26 98 26H122" stroke="#a78bfa" stroke-width="3" fill="none"/>'
        for x, y, c in ((24, 80, CY), (50, 80, CY), (76, 50, CY), (110, 50, CY), (134, 80, GR), (122, 26, "#a78bfa")):
            g += f'<circle class="{"p" if c != CY else ""}" cx="{x}" cy="{y}" r="6" fill="{BG}" stroke="{c}" stroke-width="3"/>'
    return g


def impact(L, mobile):
    n, w, cw = (2, 440, 200) if mobile else (4, 880, 205)
    b = ""
    for i, (big, small) in enumerate(L["impact"]):
        x, y = 15 + (i % n) * (cw + 10), 15 + (i // n) * 100
        b += r(x, y, cw, 90) + f'<path d="M{x+16} {y+1}h34" stroke="{CY}" stroke-width="3"/>'
        b += t(x + cw / 2, y + 45, big, 25, CY, 700, "middle") + t(x + cw / 2, y + 70, small, 13, MU, 400, "middle")
    return svg(w, 220 if mobile else 120, b, L["alt"][0] + ": " + "; ".join(f"{a} {c}" for a, c in L["impact"]))


def now(L, mobile):
    n, w = (1, 440) if mobile else (2, 880)
    b = ""
    for i, (name, kind, lines) in enumerate(L["now"]):
        x, y, cw = 15 + (i % n) * 430, 15 + (i // n) * 145, 410 if mobile else 420
        b += r(x, y, cw, 135) + f'<g transform="translate({x+12} {y+12})">{art(kind)}</g>'
        b += t(x + 197, y + 42, name, 19, TX, 700) + f'<path d="M{x+197} {y+53}h28" stroke="{CY}" stroke-width="3"/>'
        b += "".join(t(x + 197, y + 80 + k * 21, s, 14, MU) for k, s in enumerate(lines))
    return svg(w, 600 if mobile else 310, b, L["alt"][1] + ": " + "; ".join(f"{a}, {' '.join(c)}" for a, _, c in L["now"]))


def flow(L, mobile):
    b = ""
    if mobile:
        for i, (h, ls) in enumerate(L["flow"]):
            y = 15 + i * 98
            b += r(15, y, 410, 72) + f'<circle cx="51" cy="{y+36}" r="18" fill="{BG}" stroke="{CY}" stroke-width="2"/>' + t(51, y + 42, str(i + 1), 17, CY, 700, "middle")
            b += t(86, y + 31, h, 18, TX, 700) + t(86, y + 54, " · ".join(ls), 13.5, MU)
            if i < 3:
                b += f'<path class="d" d="M220 {y+73}v24" stroke="{GR}" stroke-width="3"/>'
        for i, s in enumerate(L["base"]):
            b += r(15 + (i % 2) * 208, 407 + (i // 2) * 42, 202, 34, BG, CY, 17) + t(116 + (i % 2) * 208, 429 + (i // 2) * 42, s, 12.5, TX, 600, "middle")
        return svg(440, 498, b, L["alt"][2])
    for i, (h, ls) in enumerate(L["flow"]):
        x = 15 + i * 220
        b += r(x, 15, 190, 118) + f'<circle cx="{x+26}" cy="42" r="14" fill="{BG}" stroke="{CY}" stroke-width="2"/>' + t(x + 26, 47, str(i + 1), 14, CY, 700, "middle")
        b += t(x + 48, 48, h, 17, TX, 700) + "".join(t(x + 16, 84 + k * 22, s, 14, MU) for k, s in enumerate(ls))
        if i < 3:
            b += f'<path class="d" d="M{x+191} 74h28" stroke="{GR}" stroke-width="3"/>'
    for i, s in enumerate(L["base"]):
        b += r(15 + i * 215, 150, 205, 36, BG, CY, 18) + t(117.5 + i * 215, 173, s, 13, TX, 600, "middle")
    return svg(880, 201, b, L["alt"][2] + ": " + " → ".join(h for h, _ in L["flow"]) + ". " + ", ".join(L["base"]))


def pipeline(L, mobile):
    """DeepStream pipeline: six steps with their GStreamer element names"""
    n, w = (2, 440) if mobile else (6, 880)
    bw, step = (195, 215) if mobile else (128, 144.4)
    b = ""
    for i, (h, el, note) in enumerate(L["pipe"]):
        x, y = 15 + i % n * step, 15 + i // n * 122
        last = i == len(L["pipe"]) - 1
        if not last and (i + 1) % n:
            b += f'<path class="d" d="M{x+bw} {y+48}h{step-bw}" stroke="{GR}" stroke-width="3"/>'
        elif not last:
            b += f'<path class="d" d="M{x+bw/2} {y+96}v13H{15+bw/2}v13" fill="none" stroke="{GR}" stroke-width="3"/>'
        b += r(x, y, bw, 96, CARD, GR if "TensorRT" in note else LINE) + t(x + bw / 2, y + 32, h, 16, TX, 700, "middle")
        b += f'<text x="{x+bw/2}" y="{y+56}" font-size="12.5" fill="{CY}" text-anchor="middle" style="font-family:ui-monospace,Menlo,Consolas,monospace">{e(el)}</text>'
        b += t(x + bw / 2, y + 79, note, 12, MU, 400, "middle")
    return svg(w, 370 if mobile else 126, b, "DeepStream: " + " → ".join(f"{h} ({el})" for h, el, _ in L["pipe"]))


def bottles(labels):
    """labels: ok, no cap, lifted cap, wrong colour, low fill"""
    ok, none, lifted, colour, low = labels
    b = '<defs><clipPath id="c"><rect width="800" height="450"/></clipPath></defs><g clip-path="url(#c)">' + r(0, 0, 800, 450, "#0a001c", "none", 0)
    b += f'<rect y="386" width="800" height="26" fill="{CARD}"/><path d="M0 386H800M0 412H800" stroke="{LINE}" stroke-width="3"/>'
    for i, lab in enumerate(labels):
        x, bad = 50 + i * 160, lab != ok
        lv, c = 240 if lab == low else 195, RD if bad else GR
        b += f'<path d="M{x+18} 120h24v28c0 14 18 18 18 40v186a12 12 0 0 1-12 12H{x+12}a12 12 0 0 1-12-12V188c0-22 18-26 18-40z" fill="#9bdcf0" fill-opacity=".16" stroke="#9bdcf0" stroke-width="3"/>'
        b += f'<path d="M{x+2} {lv}h56v{372-lv}a10 10 0 0 1-10 10H{x+12}a10 10 0 0 1-10-10z" fill="{CY}" fill-opacity=".45"/>'
        if lab != none:
            turn = f'transform="rotate(-20 {x+30} 98) translate(0 -7)"' if lab == lifted else ""
            b += f'<rect x="{x+14}" y="101" width="32" height="20" rx="3" fill="{"#fb923c" if lab == colour else CY}" {turn}/>'
        box = (x - 24, 176, 108, 216) if lab == low else (x - 14, 76, 88, 62) if bad else (x - 24, 76, 108, 316)
        b += f'<rect class="{"p" if bad else ""}" x="{box[0]}" y="{box[1]}" width="{box[2]}" height="{box[3]}" fill="none" stroke="{c}" stroke-width="4"/>'
        b += f'<rect x="{x-45}" y="28" width="150" height="32" rx="4" fill="{c}"/>' + t(x + 30, 50, lab, 17, BG, 700, "middle")
    return svg(800, 450, b + "</g>", "Illustration: cap and fill level inspection. " + ", ".join(labels), False)


def monitor(labels):
    """labels: containers, new error, email sent"""
    b = r(0, 0, 800, 450, "#0a001c", "none", 0) + r(40, 40, 720, 370, CARD, LINE, 14)
    for i, (n, v) in enumerate((("CPU", 42), ("GPU", 71), ("RAM", 58), ("DISK", 91))):
        y, c = 92 + i * 48, RD if v > 90 else CY
        b += t(70, y + 6, n, 20, TX, 700) + r(142, y - 10, 230, 18, BG, LINE, 9) + f'<rect x="142" y="{y-10}" width="{v*2.3}" height="18" rx="9" fill="{c}"/>' + t(386, y + 6, f"{v}%", 18, MU)
    b += t(470, 98, labels[0], 20, TX, 700)
    for i in range(12):
        x, y, bad = 470 + i % 4 * 64, 116 + i // 4 * 48, i == 6
        b += f'<rect class="{"p" if bad else ""}" x="{x}" y="{y}" width="52" height="36" rx="6" fill="{BG}" stroke="{RD if bad else GR}" stroke-width="3"/><path d="M{x+12} {y+18}h28" stroke="{RD if bad else GR}" stroke-width="4"/>'
    b += r(70, 300, 660, 76, BG, RD, 10) + f'<circle class="p" cx="106" cy="338" r="14" fill="{RD}"/>' + t(106, 345, "!", 20, BG, 700, "middle") + t(138, 345, labels[1], 21, TX, 600)
    b += f'<path class="d" d="M420 338h80" stroke="{CY}" stroke-width="4"/><path d="M522 320h48v36h-48zM522 320l24 20 24-20" fill="none" stroke="{CY}" stroke-width="4"/>' + t(588, 345, labels[2], 21, CY, 600)
    return svg(800, 450, b, "Illustration: central monitoring of servers and containers", False)


def track(labels):
    """labels: you draw, tracked, check this frame"""
    b = r(0, 0, 800, 450, "#0a001c", "none", 0)
    frames = ((0, -8, 0), (1, 14, 0), (2, 38, 1), (3, 62, 0))
    for i, turn, hidden in frames:
        x, y = 20 + i % 2 * 390, 18 + i // 2 * 212
        cx, cy, c, lab = x + 120 + i * 40, y + 118, CY if i == 0 else "#fbbf24" if hidden else GR, labels[0] if i == 0 else labels[2] if hidden else labels[1]
        b += r(x, y, 370, 202, CARD, LINE, 10) + f'<path d="M{x+10} {y+172}h350" stroke="{LINE}" stroke-width="3"/>'
        b += f'<g transform="rotate({turn} {cx} {cy})"><rect x="{cx-34}" y="{cy-34}" width="68" height="68" rx="6" fill="#b9803f"/><path d="M{cx-34} {cy-8}h68M{cx} {cy-34}v68" stroke="#5d3a18" stroke-width="4"/></g>'
        if hidden:
            b += f'<rect x="{cx+8}" y="{y+52}" width="34" height="120" rx="6" fill="#2d1b5a" stroke="{LINE}" stroke-width="2"/>'
        b += f'<rect class="{"p" if hidden else ""}" x="{cx-54}" y="{cy-54}" width="108" height="108" fill="none" stroke="{c}" stroke-width="4"/>'
        b += f'<rect x="{x+10}" y="{y+10}" width="{len(lab)*10.6+22}" height="28" rx="5" fill="{c}"/>' + t(x + 21, y + 30, lab, 17, BG, 700) + t(x + 356, y + 30, str(i * 5 + 1), 17, MU, 600, "end")
    return svg(800, 450, b, "Illustration: draw a box once and SAM follows the object. " + ", ".join(labels), False)


def timeline(L):
    """L: title, rows [(name, note, [(state, width), ...])], legend. Widths of a row add up to 100."""
    colors = (GR, "#fbbf24", CY, "#ff6b81")
    b = r(0, 0, 800, 450, "#0a001c", "none", 0) + t(28, 48, L["title"], 23, TX, 700)
    for i, (name, note, segs) in enumerate(L["rows"]):
        y = 76 + i * 100
        b += r(20, y, 760, 88, CARD, LINE, 10) + t(38, y + 40, name, 20, TX, 700) + t(38, y + 66, note, 16, MU)
        x = 262
        for state, width in segs:
            b += f'<rect x="{x}" y="{y+22}" width="{width*5-4}" height="44" rx="5" fill="{colors[state]}"/>'
            x += width * 5
    x = 38
    for i, name in enumerate(L["legend"]):
        b += f'<rect x="{x}" y="396" width="20" height="20" rx="4" fill="{colors[i]}"/>' + t(x + 30, 413, name, 18, TX, 600)
        x += len(name) * 11 + 66
    b += '<path class="p" d="M700 70V376" stroke="#ffffff" stroke-width="3"/>'
    return svg(800, 450, b, "Illustration: " + L["title"] + ": " + ", ".join(L["legend"]), False)


BONES = "h-n n-s1 n-s2 s1-e1 e1-w1 s2-e2 e2-w2 s1-p1 s2-p2 p1-p2 p1-k1 k1-a1 p2-k2 k2-a2"


def pose():
    b = r(0, 0, 800, 450, "#0a001c", "none", 0) + "".join(f'<path d="M{x} 0L{400+(x-400)*2} 450" stroke="{CARD}" stroke-width="2"/>' for x in range(0, 801, 100))
    b += f'<path d="M0 384H800" stroke="{LINE}" stroke-width="3"/><rect x="330" y="250" width="180" height="134" rx="6" fill="{CARD}" stroke="{LINE}" stroke-width="3"/><path d="M350 250v-34h140v34" fill="none" stroke="{MU}" stroke-width="8"/>'
    def person(x, f, c, lab):
        P = dict(h=(0, 95), n=(0, 130), s1=(-32, 142), s2=(32, 142), e1=(-20 if f > 0 else -78, 200), w1=(60 if f > 0 else -112, 218), e2=(72 if f > 0 else 18, 190), w2=(112 if f > 0 else -62, 220), p1=(-20, 245), p2=(20, 245), k1=(-26, 312), k2=(28, 312), a1=(-30, 380), a2=(32, 380))
        g = "".join(f'<path d="M{x+P[a][0]} {P[a][1]}L{x+P[d][0]} {P[d][1]}" stroke="{c}" stroke-width="6" stroke-linecap="round"/>' for a, d in (q.split("-") for q in BONES.split()))
        g += "".join(f'<circle cx="{x+a}" cy="{d}" r="{17 if k == "h" else 7}" fill="{BG if k == "h" else TX}" stroke="{c}" stroke-width="4"/>' for k, (a, d) in P.items())
        return g + f'<rect x="{x-125}" y="60" width="250" height="334" fill="none" stroke="{c}" stroke-width="3" stroke-dasharray="12 8"/><rect x="{x-126}" y="34" width="{len(lab)*10+16}" height="26" fill="{c}"/>' + t(x - 118, 53, lab, 17, BG, 700)
    b += person(215, 1, CY, "ID 1 · assembly") + person(620, -1, "#a78bfa", "ID 2 · fastening")
    return svg(800, 450, b, "Illustration: pose estimation and worker activity on an assembly line", False)


for lang, L in T.items():
    for name, fn in (("impact", impact), ("now", now), ("flow", flow), ("pipeline", pipeline)):
        for mobile in (False, True):
            (OUT / lang / f"{name}{'-mobile' if mobile else ''}.svg").write_text(fn(L, mobile), encoding="utf-8")
    (OUT / lang / "bottling.svg").write_text(bottles(L["bottles"]), encoding="utf-8")
    (OUT / lang / "tracking.svg").write_text(track(L["track"]), encoding="utf-8")
    (OUT / lang / "tofas.svg").write_text(timeline(L["tofas"]), encoding="utf-8")
    (OUT / lang / "ugurlu.svg").write_text(timeline(L["ugurlu"]), encoding="utf-8")
    (OUT / lang / "monitoring.svg").write_text(monitor(L["monitor"]), encoding="utf-8")
(OUT / "assembly.svg").write_text(pose(), encoding="utf-8")
