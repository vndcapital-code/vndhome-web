# -*- coding: utf-8 -*-
"""Bộ dựng web tĩnh VND Home. Chạy: python3 build.py  -> ghi ra thư mục site."""
import json, os, html, re

DOMAIN = "https://vndhome.622.vn"
BRAND = "VND Home"
PHONE = "0785 552 222"
TEL = "0785552222"
TEL_INTL = "+84785552222"
ZALO = "https://zalo.me/0785552222"
EMAIL = "vungocdauofficial@gmail.com"
ADDR = "Kiến Hưng, Kiến Thụy, Hải Phòng"  # địa chỉ xưởng, khớp Google Maps
POSTAL = "180000"
HOURS = "8:00 – 17:30"
LEGAL_ADDR = "Thôn Đồng Cống, xã Tiên Lãng, TP Hải Phòng"  # trụ sở đăng ký kinh doanh
BIZ_NAME = "VND Home - Xưởng Nội Thất Gỗ MDF"
LEGAL = "Công ty TNHH VND Capital"
MST = "0202358493"
TODAY = "2026-12-19"
FB = "https://www.facebook.com/vndnoithat"
TIKTOK = "https://www.tiktok.com/@vndnoithat"
# Dán link Google Maps của xưởng vào đây khi có (ví dụ https://maps.app.goo.gl/...), web sẽ tự hiện nút "Chỉ đường"
MAPS = "https://maps.app.goo.gl/bGfo5EZPJ15BUQ1E9"
REVIEW = "https://g.page/r/CehA7xcWLWIbEAE/review"
GEO = (20.7560, 106.6560)  # Kiến Thụy, Hải Phòng (gần đúng)

META = json.load(open(os.path.join(os.path.dirname(__file__), "imgmeta.json")))

def esc(s):
    return html.escape(s, quote=True)

# ---------- ảnh ----------
KMETA = json.load(open(os.path.join(os.path.dirname(__file__), "khometa.json")))
KHERO = json.load(open(os.path.join(os.path.dirname(__file__), "khohero.json")))
def kpic(slug, alt, sizes="(max-width: 760px) 100vw, 33vw", eager=False):
    # Ảnh đầu trang của một mẫu trong kho sản phẩm, dùng lại cho thẻ ở trang chủ và trang dịch vụ
    m = KMETA[slug][KHERO.get(slug, 0)]
    ss = ", ".join(f'/img/sp/{m["f"]}-{w}.webp {w}w' for w in m["ws"])
    load = 'fetchpriority="high" loading="eager"' if eager else 'loading="lazy"'
    return (f'<img src="/img/sp/{m["f"]}-{m["w"]}.webp" srcset="{ss}" sizes="{sizes}" width="{m["w"]}" height="{m["h"]}" alt="{esc(alt)}" {load} '
            f'decoding="async" style="background:{m["bg"]}">')

def pic(name, alt, sizes="(max-width: 760px) 100vw, 50vw", eager=False, cls="", ratio=None):
    m = META[name]
    ws = m["ws"]
    av = ", ".join(f"/img/{name}-{w}.avif {w}w" for w in ws)
    wb = ", ".join(f"/img/{name}-{w}.webp {w}w" for w in ws)
    mid = min(ws, key=lambda w: abs(w - 800))
    h = round(m["h"] * mid / m["w"])
    load = 'fetchpriority="high" loading="eager"' if eager else 'loading="lazy"'
    c = f' class="{cls}"' if cls else ""
    return (f'<picture{c}><source type="image/avif" srcset="{av}" sizes="{sizes}">'
            f'<img src="/img/{name}-{mid}.webp" srcset="{wb}" sizes="{sizes}" width="{mid}" height="{h}" '
            f'alt="{esc(alt)}" {load} decoding="async" style="background:{m["bg"]}"></picture>')

def preload_hero(name, sizes):
    ws = META[name]["ws"]
    av = ", ".join(f"/img/{name}-{w}.avif {w}w" for w in ws)
    return f'<link rel="preload" as="image" type="image/avif" imagesrcset="{av}" imagesizes="{sizes}" fetchpriority="high">'

# ---------- biểu tượng ----------
IC = {
 "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 005 5L15 13l5 2v4a2 2 0 01-2 2A16 16 0 013 6a2 2 0 012-2z"/>',
 "chat": '<path d="M4 5h16v11H9l-5 4z"/><path d="M8 10h8M8 13h5"/>',
 "cnc": '<rect x="3" y="4" width="18" height="12" rx="1"/><path d="M8 20h8M12 16v4M7 8h6M7 11h10"/>',
 "cube": '<path d="M12 3l8 4.5v9L12 21l-8-4.5v-9L12 3z"/><path d="M12 12l8-4.5M12 12v9M12 12L4 7.5"/>',
 "doc": '<path d="M7 3h7l5 5v13H7z"/><path d="M14 3v5h5M10 13h6M10 17h6"/>',
 "pin": '<path d="M12 21s-7-6.5-7-12a7 7 0 0114 0c0 5.5-7 12-7 12z"/><circle cx="12" cy="9" r="2.5"/>',
 "ruler": '<path d="M3 17L17 3l4 4L7 21z"/><path d="M7 13l2 2M10 10l2 2M13 7l2 2"/>',
 "shield": '<path d="M12 3l7 3v6c0 4.5-3 7.5-7 9-4-1.5-7-4.5-7-9V6l7-3z"/><path d="M9 12l2 2 4-4"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "leaf": '<path d="M5 19c0-8 6-14 15-14 0 9-6 15-14 15"/><path d="M5 19l7-7"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="1"/><path d="M3 7l9 6 9-6"/>',
 "truck": '<path d="M3 6h11v10H3zM14 10h4l3 3v3h-7"/><circle cx="7" cy="18" r="2"/><circle cx="17" cy="18" r="2"/>',
 "fb": '<path d="M14 8h3V4h-3a4 4 0 00-4 4v3H7v4h3v7h4v-7h3l1-4h-4V8z"/>',
 "tt": '<path d="M14 3v11.5a3.5 3.5 0 11-3.5-3.5"/><path d="M14 3c.5 3 2.5 5 5.5 5"/>',
 "map": '<path d="M9 4L3 6v14l6-2 6 2 6-2V4l-6 2z"/><path d="M9 4v14M15 6v14"/>',
 "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
}
def ic(n, s=22):
    return (f'<svg class="ic" width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{IC[n]}</svg>')

# ---------- CSS (nhúng thẳng vào trang để không chặn hiển thị) ----------
LATIN = "U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AB,U+2122,U+2190-2193,U+2212"
VIET = "U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,U+0300-0301,U+0303-0304,U+0308-0309,U+0323,U+0329,U+1EA0-1EF9"
def ff(fam, w, file, rng):
    return f"@font-face{{font-family:'{fam}';font-style:normal;font-weight:{w};font-display:swap;src:url(/fonts/{file}) format('woff2');unicode-range:{rng}}}"
FONTS = "".join([
    ff("BVP", 400, "bvp-400-la.woff2", LATIN), ff("BVP", 400, "bvp-400-vi.woff2", VIET),
    ff("BVP", 600, "bvp-600-la.woff2", LATIN), ff("BVP", 600, "bvp-600-vi.woff2", VIET),
    ff("Lora", 600, "lora-la.woff2", LATIN), ff("Lora", 600, "lora-vi.woff2", VIET),
    # Phông dự phòng đo cùng cỡ chữ thật: khi phông web tải xong chữ không nhảy dòng (CLS ~ 0)
    "@font-face{font-family:'BVP fb';font-weight:400;src:local('Arial'),local('ArialMT'),local('Liberation Sans'),local('LiberationSans');size-adjust:107.7%;ascent-override:92.9%;descent-override:24.6%;line-gap-override:0%}",
    "@font-face{font-family:'BVP fb';font-weight:600;src:local('Arial Bold'),local('Arial-BoldMT'),local('Liberation Sans Bold'),local('LiberationSans-Bold');size-adjust:104.4%;ascent-override:95.8%;descent-override:25.4%;line-gap-override:0%}",
    "@font-face{font-family:'Lora fb';font-weight:600;src:local('Times New Roman Bold'),local('TimesNewRomanPS-BoldMT'),local('Liberation Serif Bold'),local('LiberationSerif-Bold');size-adjust:106.5%;ascent-override:94.4%;descent-override:25.7%;line-gap-override:0%}",
])

CSS = FONTS + """
:root{--ink:#1b1915;--ink2:#26221d;--paper:#f6f1ea;--sand:#ece4d8;--line:#e3dace;--line-d:#3a342c;--mut:#675f55;--mut-d:#b5ab9d;--or:#e66a22;--or-t:#9a4313;--or-d:#a94815;--orb:#c2541a;--w:#fff;
--serif:'Lora','Lora fb',Georgia,'Times New Roman',serif;--sans:'BVP','BVP fb',system-ui,-apple-system,'Segoe UI',Roboto,Arial,sans-serif;--wrap:1180px;--sec:clamp(64px,8vw,112px);--r:6px}
*,*::before,*::after{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;scroll-padding-top:80px}
body{margin:0;font:400 16.5px/1.7 var(--sans);color:var(--ink);background:var(--w);-webkit-font-smoothing:antialiased;text-rendering:optimizeLegibility}
img{display:block;max-width:100%;height:auto}picture{display:block}
a{color:inherit}
h1,h2,h3{font-family:var(--serif);font-weight:600;margin:0 0 .5em;line-height:1.2;text-wrap:balance;letter-spacing:-.005em}
h1{font-size:clamp(34px,5vw,58px);line-height:1.1}
h2{font-size:clamp(28px,3.4vw,42px)}
h3{font-size:clamp(19px,1.8vw,22px);line-height:1.35}
p{margin:0 0 1em}ul{padding-left:1.2em}li{margin:.3em 0}
.wrap{max-width:var(--wrap);margin:0 auto;padding:0 22px}
.sec{padding:var(--sec) 0}.paper{background:var(--paper)}.sand{background:var(--sand)}
.dark{background:var(--ink);color:#f3eee7}.dark .mut,.dark .lead{color:var(--mut-d)}
.kick{font:600 13px/1.2 var(--sans);letter-spacing:.14em;text-transform:uppercase;color:var(--or-t);margin:0 0 14px}
.dark .kick{color:#f08a4b}.hero .kick{color:#ffb98c}
.lead{font-size:clamp(17px,1.5vw,19px);color:var(--mut);max-width:41.91em}
.mut{color:var(--mut)}.small{font-size:14px}
.head{max-width:760px;margin:0 0 44px}.head.c{margin-left:auto;margin-right:auto;text-align:center}.head.c .lead{margin-left:auto;margin-right:auto}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:52px;padding:0 26px;border-radius:var(--r);border:1.5px solid transparent;font:600 16px/1 var(--sans);text-decoration:none;cursor:pointer;transition:background .2s,color .2s,border-color .2s}
.btn .ic{flex:none}
.b-or{background:var(--orb);color:#fff}.b-or:hover{background:var(--or-d)}
.b-ln{border-color:currentColor}.b-ln:hover{background:var(--ink);color:#fff;border-color:var(--ink)}
.hero .b-ln,.dark .b-ln{color:#fff}.hero .b-ln:hover,.dark .b-ln:hover{background:#fff;color:var(--ink);border-color:#fff}
.btns{display:flex;flex-wrap:wrap;gap:14px;margin-top:28px}
.more{display:inline-flex;align-items:center;gap:8px;font-weight:600;color:var(--or-t);text-decoration:none}.more:hover{text-decoration:underline}
.skip{position:absolute;left:-999px}.skip:focus{left:12px;top:12px;z-index:99;background:#fff;padding:10px}
/* đầu trang */
.hd{position:sticky;top:0;z-index:40;background:rgba(27,25,21,.97);color:#fff;border-bottom:1px solid var(--line-d)}
.hd .wrap{display:flex;align-items:center;gap:24px;height:72px}
.logo{display:block;flex:none}.logo img{width:136px;height:44px}
.nav{display:flex;gap:4px;margin-left:auto}
.nav a{font-size:15px;color:#e9e2d8;text-decoration:none;padding:10px 12px;border-radius:4px}
.nav a:hover,.nav a[aria-current]{color:#fff;background:rgba(255,255,255,.08)}
.mnav{display:none;margin-left:auto}
.mnav summary{list-style:none;cursor:pointer;width:46px;height:46px;display:grid;place-items:center;border:1px solid var(--line-d);border-radius:var(--r)}
.mnav summary::-webkit-details-marker{display:none}
.mnav summary span,.mnav summary span::before,.mnav summary span::after{display:block;width:20px;height:2px;background:#fff;position:relative;content:""}
.mnav summary span::before{position:absolute;top:-6px}.mnav summary span::after{position:absolute;top:6px}
.mnav .panel{position:absolute;left:0;right:0;top:72px;background:var(--ink);padding:10px 22px 24px;border-bottom:1px solid var(--line-d)}
.mnav .panel a{display:block;padding:13px 0;color:#f3eee7;text-decoration:none;border-bottom:1px solid var(--line-d);font-size:17px}
/* hero */
.hero{position:relative;color:#fff;background:var(--ink);min-height:min(88vh,760px);display:flex;align-items:flex-end}
.hero picture,.hero picture img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.hero::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(20,18,15,.86) 0%,rgba(20,18,15,.62) 45%,rgba(20,18,15,.12) 100%),linear-gradient(0deg,rgba(20,18,15,.6),transparent 40%)}
.hero .wrap{position:relative;z-index:1;width:100%;padding-top:96px;padding-bottom:clamp(48px,7vw,88px)}
.hero h1{max-width:9.465em}.hero .lead{color:#e6dfd4;max-width:36.5em}
.facts{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:1px;background:rgba(255,255,255,.18);margin-top:48px;border-radius:var(--r);overflow:hidden;max-width:900px}
.facts div{background:rgba(20,18,15,.55);backdrop-filter:blur(6px);padding:18px 18px}
.facts b{display:block;font:600 18px/1.3 var(--serif)}.facts span{font-size:14px;color:#ddd5c9}
.phero{background:var(--paper);padding:clamp(40px,6vw,72px) 0 clamp(40px,5vw,64px)}
.phero .grid2{align-items:center}
.crumb{font-size:14px;color:var(--mut);margin:0 0 18px}.crumb a{color:var(--mut)}.crumb span{margin:0 6px}
/* lưới */
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:clamp(32px,5vw,72px)}
.grid3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:28px}
.grid4{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:24px}
.rad{border-radius:var(--r);overflow:hidden}
.rad img{width:100%;height:100%;object-fit:cover}
.svc{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:28px}
.card{display:flex;flex-direction:column;text-decoration:none;color:inherit;background:#fff;border:1px solid var(--line);border-radius:var(--r);overflow:hidden;transition:box-shadow .2s,transform .2s}
.card:hover{box-shadow:0 14px 34px rgba(27,25,21,.12);transform:translateY(-2px)}
.card picture{aspect-ratio:4/3;overflow:hidden}.card img{width:100%;height:100%;object-fit:cover}
.card .tx{padding:20px 22px 24px}.card h3{margin-bottom:6px}.card p{color:var(--mut);margin:0 0 12px;font-size:15.5px}
.feat{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}
.feat.one{grid-template-columns:1fr;gap:14px}.feat.one div{padding:20px 22px}
.feat div{padding:26px;border:1px solid var(--line);border-radius:var(--r);background:#fff}
.dark .feat div{background:var(--ink2);border-color:var(--line-d)}
.feat .ic{color:var(--or);margin-bottom:12px}.feat h3{font-size:19px;margin-bottom:6px}.feat p{margin:0;font-size:15.5px;color:var(--mut)}
.dark .feat p{color:var(--mut-d)}
.steps{counter-reset:s;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px;list-style:none;padding:0;margin:0}
.steps li{counter-increment:s;margin:0;padding:24px;background:#fff;border:1px solid var(--line);border-radius:var(--r)}
.steps li::before{content:counter(s,decimal-leading-zero);display:block;font:600 26px/1 var(--serif);color:var(--or);margin-bottom:12px}
.steps h3{font-size:18px;margin-bottom:6px}.steps p{margin:0;font-size:15px;color:var(--mut)}
.checks{list-style:none;padding:0}.checks li{position:relative;padding-left:30px;margin:.55em 0}
.checks li::before{content:"";position:absolute;left:2px;top:.5em;width:14px;height:8px;border-left:2px solid var(--or);border-bottom:2px solid var(--or);transform:rotate(-45deg)}
.tbl{width:100%;min-width:600px;border-collapse:collapse;font-size:15.5px;background:#fff}
.tbl th,.tbl td{text-align:left;padding:14px 16px;border-bottom:1px solid var(--line);vertical-align:top}
.tbl th{background:var(--sand);font-weight:600}
.tw{overflow-x:auto;border:1px solid var(--line);border-radius:var(--r)}
.price{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px}
.price div{background:#fff;border:1px solid var(--line);border-radius:var(--r);padding:28px}
.price .v{font:600 30px/1.1 var(--serif);color:var(--ink);margin:6px 0 2px}.price .u{color:var(--mut);font-size:14px;margin-bottom:14px}
.faq details{border-bottom:1px solid var(--line);padding:4px 0}
.faq summary{cursor:pointer;list-style:none;font:600 18px/1.45 var(--sans);padding:16px 36px 16px 0;position:relative}
.faq summary::-webkit-details-marker{display:none}
.faq summary::after{content:"+";position:absolute;right:4px;top:12px;font:400 26px/1 var(--sans);color:var(--or)}
.faq details[open] summary::after{content:"–"}
.faq details p{color:var(--mut);margin:0 0 18px}
.areas{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.areas a,.areas div{display:block;padding:18px 20px;border:1px solid var(--line);border-radius:var(--r);background:#fff;text-decoration:none}
.areas b{display:block;font-family:var(--serif);font-size:19px}.areas span{font-size:14.5px;color:var(--mut)}
.prose{max-width:760px}.prose h2{font-size:clamp(24px,2.6vw,32px);margin-top:1.6em}.prose h3{margin-top:1.4em}
.prose p,.prose li{font-size:17px}
.gal{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}@media(min-width:760px){.gal{grid-template-columns:repeat(4,minmax(0,1fr));gap:14px}}.gal figure{margin:0;overflow:hidden;border-radius:var(--r);aspect-ratio:4/5;background:var(--sand);position:relative}.gal.f figure:first-child{grid-column:span 2}@media(min-width:760px){.gal.f figure:first-child{grid-row:span 2;aspect-ratio:auto}}.gal a{position:absolute;inset:0}.gal img{width:100%!important;height:100%!important;object-fit:cover;border-radius:0!important;transition:transform .5s ease}.gal a:hover img{transform:scale(1.04)}.gal .x{display:none}.gal.all .x{display:block}.gmw{text-align:center;margin-top:22px}.himg{overflow:hidden;border-radius:var(--r);background:#f3ede4;display:flex;align-items:center;justify-content:center}.himg img{width:100%!important;height:auto!important;max-height:620px;object-fit:contain;border-radius:0!important}.lb{position:fixed;inset:0;z-index:99;background:rgba(15,13,10,.94);display:flex;align-items:center;justify-content:center}.lb[hidden]{display:none}.lb img{max-width:92vw;max-height:86vh;border-radius:6px}.lb button{position:absolute;background:rgba(255,255,255,.12);color:#fff;border:0;border-radius:50%;width:48px;height:48px;font-size:30px;line-height:1;cursor:pointer}.lbx{top:14px;right:14px}.lbp{left:12px;top:50%}.lbn{right:12px;top:50%}.lbc{position:absolute;bottom:16px;left:0;right:0;text-align:center;color:#ddd;font-size:14px}@media(prefers-reduced-motion:reduce){.gal img{transition:none}}.card img{border-radius:var(--r) var(--r) 0 0!important;aspect-ratio:4/3;object-fit:cover}.ph{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px;text-align:center;aspect-ratio:4/3;background:var(--sand);border:1px dashed #cdbfab;border-radius:var(--r);color:var(--mut);padding:20px}.ph svg{color:var(--or-t)}.ph b{font-family:var(--serif);font-size:19px;color:var(--ink)}.ph span{font-size:14.5px;max-width:20.28em}
.spec{width:100%;border-collapse:collapse;font-size:15.5px;background:#fff;border:1px solid var(--line);border-radius:var(--r)}.spec th,.spec td{padding:11px 14px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}.spec th{width:34%;font-weight:600;background:var(--paper)}
.note{border-left:3px solid var(--or);background:var(--paper);padding:16px 20px;border-radius:0 var(--r) var(--r) 0;margin:1.4em 0}
.cta{background:var(--ink);color:#fff;border-radius:var(--r);padding:clamp(32px,5vw,56px);display:grid;grid-template-columns:1.4fr 1fr;gap:32px;align-items:center}
.cta h2{margin:0 0 10px}.cta p{color:var(--mut-d);margin:0}.cta .btns{margin:0;justify-content:flex-end}
.form{display:grid;gap:14px}.form label{font-weight:600;font-size:15px;display:grid;gap:6px}
.form input,.form select,.form textarea{font:inherit;padding:12px 14px;border:1px solid #cfc5b7;border-radius:var(--r);background:#fff;width:100%}
.form textarea{min-height:110px}
.contact{display:grid;gap:14px}.contact a,.contact div{display:flex;gap:14px;align-items:flex-start;text-decoration:none;padding:18px;border:1px solid var(--line);border-radius:var(--r);background:#fff}
.contact .ic{color:var(--or);flex:none;margin-top:3px}.contact b{display:block}
/* chân trang */
.ft{background:#141210;color:var(--mut-d);padding:72px 0 110px;font-size:15px}
.ft .cols{display:grid;grid-template-columns:1.3fr 1fr 1fr 1fr;gap:40px}
.ft h2{font:600 14px/1 var(--sans);letter-spacing:.12em;text-transform:uppercase;color:#fff;margin:6px 0 18px}
.ft a{display:block;color:var(--mut-d);text-decoration:none;padding:5px 0}.ft a:hover{color:#fff}
.ft .legal{border-top:1px solid var(--line-d);margin-top:48px;padding-top:24px;font-size:13.5px;line-height:1.8}
.ft .nap b{color:#fff}.soc{display:flex;gap:10px;margin-top:8px}.soc a{display:grid;place-items:center;width:44px;height:44px;border:1px solid var(--line-d);border-radius:50%;padding:0;color:#e9e2d8}.soc a:hover{background:var(--orb);border-color:var(--orb);color:#fff}
.bar{position:fixed;left:0;right:0;bottom:0;z-index:45;display:none;grid-template-columns:1fr 1fr;gap:1px;background:var(--line-d)}
.bar a{display:flex;align-items:center;justify-content:center;gap:8px;min-height:56px;font-weight:600;color:#fff;text-decoration:none;background:var(--ink)}
.bar a:first-child{background:var(--orb)}
:focus-visible{outline:3px solid var(--or);outline-offset:2px}
@media (max-width:1060px){.nav{display:none}.mnav{display:block}.steps{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:900px){.svc,.feat,.grid3,.price,.areas{grid-template-columns:1fr 1fr}.grid4{grid-template-columns:1fr 1fr}.ft .cols{grid-template-columns:1fr 1fr}.cta{grid-template-columns:1fr}.cta .btns{justify-content:flex-start}}
@media (max-width:760px){.grid2{grid-template-columns:1fr}.facts{grid-template-columns:1fr 1fr}.bar{display:grid}.hero{min-height:auto}.hero .wrap{padding-top:140px}}
@media (max-width:560px){body{font-size:16px}.svc,.feat,.grid3,.price,.areas,.steps,.ft .cols,.grid4{grid-template-columns:1fr}.btns .btn{width:100%}}
@media (prefers-reduced-motion:reduce){*{transition:none!important}}
"""

def mini_css(s):
    s = re.sub(r"\s*\n\s*", "", s)
    s = re.sub(r"\s*([{};,>])\s*", r"\1", s)
    s = s.replace(";}", "}")
    return s

# ---------- điều hướng ----------
NAV = [("/", "Trang chủ"), ("/san-pham/", "Sản phẩm"), ("/noi-that-chung-cu-hai-phong/", "Chung cư trọn gói"), ("/tu-bep-hai-phong/", "Tủ bếp"),
       ("/tu-quan-ao-hai-phong/", "Tủ áo"), ("/bang-gia-noi-that/", "Bảng giá"), ("/xuong-noi-that-hai-phong/", "Xưởng"),
       ("/kien-thuc/", "Kiến thức"), ("/lien-he/", "Liên hệ")]

def header(path):
    links = "".join(f'<a href="{u}"{" aria-current=page" if u == path else ""}>{t}</a>' for u, t in NAV)
    mlinks = "".join(f'<a href="{u}">{t}</a>' for u, t in NAV + [("/khu-vuc-phuc-vu/", "Khu vực phục vụ"), ("/quy-trinh/", "Quy trình")])
    return f'''<a class="skip" href="#nd">Bỏ qua menu</a>
<header class="hd"><div class="wrap"><a class="logo" href="/" aria-label="VND Home – Nội thất Hải Phòng, về trang chủ"><img src="/img/logo-272.webp" width="136" height="44" alt="VND Home – Thiết kế, thi công nội thất"></a>
<nav class="nav" aria-label="Menu chính">{links}</nav>
<details class="mnav"><summary aria-label="Mở menu"><span></span></summary><nav class="panel" aria-label="Menu điện thoại">{mlinks}</nav></details>
</div></header>'''

FOOT_SVC = [("/noi-that-tron-goi-hai-phong/", "Nội thất trọn gói cả nhà"), ("/noi-that-chung-cu-hai-phong/", "Nội thất chung cư trọn gói"), ("/noi-that-nha-pho-hai-phong/", "Nội thất nhà phố"),
            ("/tu-bep-hai-phong/", "Tủ bếp MDF"), ("/tu-quan-ao-hai-phong/", "Tủ quần áo"), ("/giuong-ngu-hai-phong/", "Giường ngủ"),
            ("/ke-tivi-vach-op-hai-phong/", "Kệ tivi, vách ốp"), ("/sofa-hai-phong/", "Sofa đồng bộ"), ("/tu-giay-hai-phong/", "Tủ giày"), ("/ban-trang-diem-hai-phong/", "Bàn trang điểm"),
            ("/ban-lam-viec-hai-phong/", "Bàn làm việc"), ("/ban-tho-go-mdf-hai-phong/", "Bàn thờ gỗ MDF"), ("/phong-tho-go-mdf-hai-phong/", "Phòng thờ, kệ thờ"), ("/noi-that-van-phong-hai-phong/", "Nội thất văn phòng"),
            ("/noi-that-homestay-ha-long/", "Homestay Hạ Long"), ("/bang-gia-noi-that/", "Bảng giá nội thất")]
FOOT_AREA = [("/khu-vuc-phuc-vu/", "Khu vực phục vụ 300 km"), ("/noi-that-kien-thuy/", "Nội thất Kiến Thụy"), ("/noi-that-kien-an/", "Nội thất Kiến An"),
             ("/noi-that-an-duong/", "Nội thất An Dương"), ("/noi-that-thuy-nguyen/", "Nội thất Thủy Nguyên"), ("/noi-that-hai-duong/", "Nội thất Hải Dương"), ("/noi-that-quang-ninh/", "Nội thất Quảng Ninh"),
             ("/noi-that-ha-noi/", "Nội thất Hà Nội"), ("/noi-that-thai-binh-hung-yen/", "Nội thất Thái Bình, Hưng Yên")]
FOOT_CO = [("/san-pham/", "Kho sản phẩm"), ("/xuong-noi-that-hai-phong/", "Xưởng sản xuất"), ("/hop-tac-kien-truc-su/", "Hợp tác kiến trúc sư"), ("/gia-cong-noi-that-cho-nha-thau/", "Gia công cho nhà thầu"), ("/quy-trinh/", "Quy trình làm việc"), ("/kien-thuc/", "Kiến thức nội thất"), ("/hoi-dap/", "Hỏi đáp"), ("/lien-he/", "Liên hệ"), ("/so-do-trang/", "Sơ đồ trang")]

def footer():
    col = lambda t, L: f'<div><h2>{t}</h2>' + "".join(f'<a href="{u}">{x}</a>' for u, x in L) + "</div>"
    return f'''<footer class="ft"><div class="wrap"><div class="cols">
<div class="nap"><a class="logo" href="/" aria-label="VND Home"><img src="/img/logo-272.webp" width="136" height="44" alt="VND Home" loading="lazy"></a>
<p style="margin-top:18px">Xưởng nội thất gỗ công nghiệp MDF tại Hải Phòng. Đo tận nơi, dựng 3D, cắt CNC tại xưởng, lắp đặt trong bán kính 300 km.</p>
<p><b>{BIZ_NAME}</b><br>Xưởng: {ADDR}<br>Mở cửa: {HOURS} hằng ngày<br><a href="tel:{TEL}" style="display:inline">{PHONE}</a> · <a href="mailto:{EMAIL}" style="display:inline">{EMAIL}</a></p>
<div class="soc"><a href="{FB}" rel="noopener me" target="_blank" aria-label="Facebook VND Home">{ic("fb",20)}</a><a href="{TIKTOK}" rel="noopener me" target="_blank" aria-label="TikTok VND Home">{ic("tt",20)}</a><a href="{ZALO}" rel="nofollow noopener" target="_blank" aria-label="Zalo VND Home">{ic("chat",20)}</a>{f'<a href="{MAPS}" rel="noopener" target="_blank" aria-label="VND Home trên Google Maps">{ic("map",20)}</a>' if MAPS else ""}</div></div>
{col("Dịch vụ", FOOT_SVC)}{col("Khu vực", FOOT_AREA)}{col("Công ty", FOOT_CO)}
</div>
<div class="legal">VND Home là thương hiệu của <b>{LEGAL.upper()}</b> (tên viết tắt: VND CAPITAL). Mã số doanh nghiệp: {MST}. Trụ sở đăng ký: {LEGAL_ADDR}, Việt Nam. Xưởng sản xuất: {ADDR}. Điện thoại: {PHONE}. Email: {EMAIL}.<br>Một số ảnh trên website là ảnh minh họa phong cách; ảnh công trình thật của VND Home được cập nhật dần. © 2026 VND Home.</div>
</div></footer>
<nav class="bar" aria-label="Liên hệ nhanh"><a href="tel:{TEL}">{ic("phone",20)}Gọi {PHONE}</a><a href="{ZALO}" rel="nofollow noopener" target="_blank">{ic("chat",20)}Nhắn Zalo</a></nav>'''

# ---------- schema ----------
ORG_ID = DOMAIN + "/#doanh-nghiep"
AREAS = ["Hải Phòng", "Hải Dương", "Quảng Ninh", "Hà Nội", "Hưng Yên", "Thái Bình", "Bắc Ninh", "Bắc Giang", "Ninh Bình", "Nam Định", "Hà Nam", "Lạng Sơn", "Thái Nguyên", "Phú Thọ", "Vĩnh Phúc", "Thanh Hóa"]

def biz():
    return {
        "@type": "HomeAndConstructionBusiness", "@id": ORG_ID, "name": BIZ_NAME,
        "alternateName": ["VND Home", "Nội thất VND Home", "Xưởng nội thất VND Home", "VND Home – Xưởng nội thất Hải Phòng"],
        "legalName": LEGAL, "taxID": MST, "url": DOMAIN + "/", "telephone": TEL_INTL, "email": EMAIL,
        "logo": DOMAIN + "/img/icon-512.png", "image": [DOMAIN + "/img/og.jpg", DOMAIN + "/img/xuong-mat-tien-1200.webp", DOMAIN + "/img/xuong-cnc-1200.webp", DOMAIN + "/img/hero-1200.webp"],
        "description": "Xưởng sản xuất và thi công nội thất gỗ công nghiệp MDF tại Hải Phòng: tủ bếp, tủ quần áo, giường, kệ tivi, vách ốp, nội thất chung cư và nhà phố trọn gói. Đo tận nơi, thiết kế 3D miễn phí, cắt CNC tại xưởng, phục vụ bán kính 300 km.",
        "address": {"@type": "PostalAddress", "streetAddress": "Kiến Hưng, Kiến Thụy", "addressLocality": "Hải Phòng", "addressRegion": "Hải Phòng", "postalCode": POSTAL, "addressCountry": "VN"},
        "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"], "opens": "08:00", "closes": "17:30"}],
        "geo": {"@type": "GeoCoordinates", "latitude": GEO[0], "longitude": GEO[1]},
        "areaServed": [{"@type": "GeoCircle", "geoMidpoint": {"@type": "GeoCoordinates", "latitude": GEO[0], "longitude": GEO[1]}, "geoRadius": "300000"}]
                      + [{"@type": "AdministrativeArea", "name": a} for a in AREAS],
        "priceRange": "₫₫", "currenciesAccepted": "VND", "paymentAccepted": "Tiền mặt, chuyển khoản",
        "knowsAbout": ["Nội thất gỗ công nghiệp MDF", "MDF chống ẩm lõi xanh", "Tủ bếp", "Tủ quần áo", "Nội thất chung cư", "Gia công CNC", "Thiết kế nội thất 3D"],
        "contactPoint": {"@type": "ContactPoint", "telephone": TEL_INTL, "contactType": "customer service", "areaServed": "VN", "availableLanguage": "vi"},
        "sameAs": [FB, TIKTOK] + ([MAPS] if MAPS else []),
        **({"hasMap": MAPS} if MAPS else {}),
        "parentOrganization": {"@type": "Organization", "name": LEGAL, "legalName": LEGAL, "taxID": MST, "address": LEGAL_ADDR + ", Việt Nam"},
        "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Dịch vụ nội thất", "itemListElement": [
            {"@type": "Offer", "itemOffered": {"@type": "Service", "name": n, "url": DOMAIN + u}} for u, n in FOOT_SVC[:12]]},
    }

def ld(page):
    url = DOMAIN + page["path"]
    g = [biz(), {"@type": "WebSite", "@id": DOMAIN + "/#website", "url": DOMAIN + "/", "name": "VND Home", "alternateName": ["VND Home – Xưởng nội thất Hải Phòng", "Nội thất VND Home"], "inLanguage": "vi-VN", "publisher": {"@id": ORG_ID}}]
    wp = {"@type": page.get("ptype", "WebPage"), "@id": url + "#trang", "url": url, "name": page["title"], "description": page["desc"],
          "inLanguage": "vi-VN", "isPartOf": {"@id": DOMAIN + "/#website"}, "about": {"@id": ORG_ID}, "dateModified": TODAY}
    if page.get("img"):
        wp["primaryImageOfPage"] = DOMAIN + f"/img/{page['img']}-1200.webp" if 1200 in META[page['img']]['ws'] else DOMAIN + f"/img/{page['img']}-800.webp"
    g.append(wp)
    if page.get("crumbs"):
        items = [("Trang chủ", "/")] + page["crumbs"]
        g.append({"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": DOMAIN + u} for i, (n, u) in enumerate(items)]})
    if page.get("faq"):
        g.append({"@type": "FAQPage", "@id": url + "#hoi-dap", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in page["faq"]]})
    for x in page.get("schema", []):
        g.append(x)
    return json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False, separators=(",", ":"))

def service_schema(name, path, desc, offers=None, stype="Service"):
    d = {"@type": stype, "name": name, "url": DOMAIN + path, "description": desc, "provider": {"@id": ORG_ID},
         "areaServed": {"@type": "GeoCircle", "geoMidpoint": {"@type": "GeoCoordinates", "latitude": GEO[0], "longitude": GEO[1]}, "geoRadius": "300000"},
         "serviceType": name}
    if offers:
        d["offers"] = offers
    return d

def offer(price, unit, unit_text):
    return {"@type": "Offer", "priceCurrency": "VND", "availability": "https://schema.org/InStock",
            "priceSpecification": {"@type": "UnitPriceSpecification", "price": price, "priceCurrency": "VND", "unitCode": unit, "unitText": unit_text,
                                   "valueAddedTaxIncluded": False}}

def faq_html(items, title="Câu hỏi thường gặp"):
    qs = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in items)
    return f'<section class="sec" id="hoi-dap"><div class="wrap grid2"><div><p class="kick">Hỏi đáp</p><h2>{title}</h2><p class="lead">Chưa thấy câu trả lời anh chị cần? Gọi {PHONE} hoặc nhắn Zalo, VND Home trả lời trực tiếp.</p><div class="btns"><a class="btn b-or" href="tel:{TEL}">{ic("phone",18)}Gọi {PHONE}</a></div></div><div class="faq">{qs}</div></div></section>'

def cta(title="Nhận thiết kế 3D và báo giá chi tiết miễn phí", text="Thợ đến đo tận nơi. Anh chị xem phương án 3D và biết trước chi phí từng hạng mục trước khi đặt cọc."):
    return f'<section class="sec"><div class="wrap"><div class="cta"><div><h2>{title}</h2><p>{text}</p></div><div class="btns"><a class="btn b-or" href="{ZALO}" rel="nofollow noopener" target="_blank">{ic("chat",18)}Nhắn Zalo đặt lịch đo</a><a class="btn b-ln" href="tel:{TEL}">{ic("phone",18)}Gọi {PHONE}</a></div></div></div></section>'

def crumbs_html(crumbs):
    parts = ['<a href="/">Trang chủ</a>'] + [f'<a href="{u}">{n}</a>' if i < len(crumbs) - 1 else f'<span aria-current="page" style="margin:0">{n}</span>' for i, (n, u) in enumerate(crumbs)]
    return '<nav class="crumb" aria-label="Đường dẫn">' + "<span>/</span>".join(parts) + "</nav>"

def page_hero(crumbs, kick, h1, lead, img, alt, btn=True):
    b = f'<div class="btns"><a class="btn b-or" href="{ZALO}" rel="nofollow noopener" target="_blank">{ic("chat",18)}Nhận 3D miễn phí</a><a class="btn b-ln" href="tel:{TEL}">{ic("phone",18)}{PHONE}</a></div>' if btn else ""
    return f'<section class="phero"><div class="wrap grid2"><div>{crumbs_html(crumbs)}<p class="kick">{kick}</p><h1>{h1}</h1><p class="lead">{lead}</p>{b}</div><div class="rad" style="aspect-ratio:4/3">{pic(img, alt, "(max-width: 760px) 100vw, 560px", eager=True)}</div></div></section>'

def render(page):
    css = mini_css(CSS)
    url = DOMAIN + page["path"]
    og, ogw, ogh, oga = page.get("og", (DOMAIN + "/img/og.jpg", 1200, 630, "VND Home – Xưởng nội thất Hải Phòng"))
    pre = page.get("preload", "")
    fonts = ('<link rel="preload" href="/fonts/bvp-400-la.woff2" as="font" type="font/woff2" crossorigin>'
             '<link rel="preload" href="/fonts/lora-la.woff2" as="font" type="font/woff2" crossorigin>')
    robots = page.get("robots", "index,follow,max-image-preview:large,max-snippet:-1")
    canon = "" if page.get("nocanon") else f'<link rel="canonical" href="{url}"><link rel="alternate" hreflang="vi-VN" href="{url}"><link rel="alternate" hreflang="x-default" href="{url}">'
    extra_js = page.get("js", "")
    return f'''<!doctype html>
<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(page["title"])}</title><meta name="description" content="{esc(page["desc"])}">
{canon}<meta name="robots" content="{robots}">
{pre}{fonts}
<meta name="theme-color" content="#1b1915"><meta name="format-detection" content="telephone=no">
<meta name="geo.region" content="VN-HP"><meta name="geo.placename" content="Hải Phòng"><meta name="geo.position" content="{GEO[0]};{GEO[1]}"><meta name="ICBM" content="{GEO[0]}, {GEO[1]}">
<meta property="og:type" content="{page.get("ogtype","website")}"><meta property="og:locale" content="vi_VN"><meta property="og:site_name" content="VND Home"><meta property="og:title" content="{esc(page["title"])}"><meta property="og:description" content="{esc(page["desc"])}"><meta property="og:url" content="{url}"><meta property="og:image" content="{og}"><meta property="og:image:width" content="{ogw}"><meta property="og:image:height" content="{ogh}"><meta property="og:image:alt" content="{esc(oga)}"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" href="/img/icon-192.png" type="image/png" sizes="192x192"><link rel="apple-touch-icon" href="/img/apple-touch-icon.png"><link rel="manifest" href="/site.webmanifest"><link rel="alternate" type="application/rss+xml" title="Kiến thức nội thất VND Home" href="/feed.xml">
<style>{css}</style>
<script type="application/ld+json">{ld(page)}</script>
</head><body>
{header(page["path"])}
<main id="nd">{page["body"]}</main>
{footer()}{extra_js}
</body></html>'''

def write(root, page):
    p = page["path"]
    if p.endswith(".html"):
        fn = os.path.join(root, p.lstrip("/"))
    else:
        fn = os.path.join(root, p.strip("/"), "index.html") if p != "/" else os.path.join(root, "index.html")
    os.makedirs(os.path.dirname(fn), exist_ok=True)
    out = render(page)
    out = re.sub(r">\s*\n\s*<", "><", out)
    open(fn, "w", encoding="utf-8").write(out)
    return fn
