# -*- coding: utf-8 -*-
from vnd import *

def faq_page(pages):
    seen = set(); groups = []
    for p in pages:
        items = [(q, a) for q, a in p.get("faq", []) if q not in seen]
        for q, a in items: seen.add(q)
        if items: groups.append((p, items))
    allq = [x for _, it in groups for x in it]
    secs = "".join(f'<h2 style="font-size:24px;margin-top:1.4em">{esc(p["title"].split(" – ")[0].split(" | ")[0])}</h2><div class="faq">' + "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)} <a href=\"{p['path']}\">Xem thêm</a></p></details>" for q, a in it) + "</div>" for p, it in groups)
    body = f'''<section class="phero"><div class="wrap">{crumbs_html([("Hỏi đáp", "/hoi-dap/")])}<p class="kick">Hỏi đáp</p><h1>Hỏi đáp về làm nội thất gỗ MDF tại Hải Phòng</h1><p class="lead">{len(allq)} câu hỏi khách hay hỏi VND Home: giá, vật liệu, thời gian, thanh toán, bảo hành, khu vực phục vụ.</p></div></section>
<section class="sec" style="padding-top:32px"><div class="wrap"><div class="prose">{secs}</div></div></section>{cta()}'''
    return {"path": "/hoi-dap/", "title": "Hỏi đáp nội thất Hải Phòng – Giá, vật liệu, thời gian, bảo hành | VND Home",
            "desc": "Tổng hợp câu hỏi thường gặp khi làm nội thất gỗ MDF tại Hải Phòng: giá tủ bếp, tủ áo, MDF chống ẩm, thời gian thi công, thanh toán, bảo hành, khu vực 300 km.",
            "body": body, "allq": allq, "crumbs": [("Hỏi đáp", "/hoi-dap/")]}

def sitemap_page(pages):
    groups = [("Dịch vụ", lambda u: u in [x[0] for x in FOOT_SVC] or u in ("/", "/xuong-noi-that-hai-phong/", "/quy-trinh/", "/hoi-dap/", "/lien-he/", "/hop-tac-kien-truc-su/", "/gia-cong-noi-that-cho-nha-thau/")),
              ("Khu vực", lambda u: u.startswith("/khu-vuc") or (u.startswith("/noi-that-") and u not in [x[0] for x in FOOT_SVC])),
              ("Sản phẩm", lambda u: u.startswith("/san-pham/")), ("Kiến thức", lambda u: u.startswith("/kien-thuc/"))]
    out = ""
    for name, f in groups:
        L = [p for p in pages if not p["path"].endswith(".html") and f(p["path"])]
        out += f'<h2 style="font-size:26px;margin:1.6em 0 .8em">{name}</h2><div class="areas">' + "".join(f'<a href="{p["path"]}"><b style="font-size:17px">{esc(p["title"].split(" | ")[0].split(" – ")[0])}</b><span>{esc(p["desc"][:110].rsplit(" ",1)[0])}…</span></a>' for p in L) + "</div>"
    body = f'''<section class="phero"><div class="wrap">{crumbs_html([("Sơ đồ trang", "/so-do-trang/")])}<h1>Sơ đồ trang</h1><p class="lead">Tất cả các trang trên website VND Home.</p></div></section><section class="sec" style="padding-top:8px"><div class="wrap">{out}</div></section>'''
    return {"path": "/so-do-trang/", "title": "Sơ đồ trang website VND Home", "desc": "Danh sách tất cả các trang dịch vụ, khu vực và bài kiến thức trên website nội thất VND Home Hải Phòng.", "body": body, "crumbs": [("Sơ đồ trang", "/so-do-trang/")], "robots": "noindex,follow"}

def rss(arts):
    items = "".join(f"<item><title>{esc(t)}</title><link>{DOMAIN}{p}</link><guid>{DOMAIN}{p}</guid><description>{esc(d)}</description><pubDate>Wed, 16 Dec 2026 08:00:00 +0700</pubDate></item>" for p, t, d, i in arts)
    return f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel><title>Kiến thức nội thất – VND Home</title><link>{DOMAIN}/kien-thuc/</link><atom:link href="{DOMAIN}/feed.xml" rel="self" type="application/rss+xml"/><description>Kiến thức làm nội thất gỗ MDF từ xưởng VND Home Hải Phòng</description><language>vi</language>{items}</channel></rss>'
