# -*- coding: utf-8 -*-
# Kho sản phẩm: /san-pham/ -> /san-pham/<danh-muc>/ -> /san-pham/<danh-muc>/<mau>/
from vnd import *
from sp_data import CATS, P

HUB = "/san-pham/"
CAT = {c[0]: c for c in CATS}
def cpath(c): return f"{HUB}{c}/"
def ppath(p): return f"{HUB}{p['cat']}/{p['slug']}/"
def lc(t): return t[0].lower() + t[1:]
def gx(c, name): return lc(name) if c == "sofa" else lc(name) + " gỗ MDF"
def in_cat(c): return [p for p in P if p["cat"] == c]

def ph(name, icon="cube"):
    # Ô chờ ảnh thật: ghi rõ đang cập nhật, không dùng ảnh mẫu thay cho sản phẩm
    return (f'<div class="ph" role="img" aria-label="Ảnh thật {esc(name)} đang cập nhật">{ic(icon, 40)}'
            f'<b>Ảnh thật đang cập nhật</b><span>Nhắn Zalo để xem ảnh công trình VND Home đã làm cho mẫu này.</span></div>')

def pcard(p):
    icon = CAT[p["cat"]][4]
    return (f'<a class="card" href="{ppath(p)}">{ph(p["name"], icon)}<div class="tx"><h3>{p["name"]}</h3>'
            f'<p>{p["short"]}</p><span class="more">Xem chi tiết {ic("arrow",16)}</span></div></a>')

def itemlist(name, items):
    return {"@type": "ItemList", "name": name, "numberOfItems": len(items),
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "url": DOMAIN + u} for i, (n, u) in enumerate(items)]}

def hub():
    tiles = "".join(f'<a href="{cpath(c)}"><b>{n}</b><span>{d} {len(in_cat(c))} mẫu.</span></a>' for c, n, s, d, i in CATS)
    body = f'''<section class="phero"><div class="wrap">{crumbs_html([("Sản phẩm", HUB)])}<p class="kick">Kho sản phẩm</p><h1>Kho sản phẩm nội thất gỗ MDF VND Home</h1>
<p class="lead">{len(P)} mẫu nội thất xưởng VND Home sản xuất tại Hải Phòng, chia theo {len(CATS)} nhóm. Mỗi mẫu làm theo đúng kích thước nhà anh chị: đo tận nơi, dựng 3D miễn phí, cắt CNC tại xưởng.</p>
<div class="btns"><a class="btn b-or" href="{ZALO}" rel="nofollow noopener" target="_blank">{ic("chat",18)}Nhận 3D miễn phí</a><a class="btn b-ln" href="tel:{TEL}">{ic("phone",18)}{PHONE}</a></div></div></section>
<section class="sec" style="padding-top:8px"><div class="wrap"><div class="head"><h2>Chọn nhóm sản phẩm</h2><p class="lead mut">Ảnh công trình thật của từng mẫu đang được cập nhật. Nhắn Zalo để xem ảnh các công trình đã làm.</p></div><div class="areas">{tiles}</div></div></section>
<section class="sec paper"><div class="wrap"><div class="head"><h2>Tất cả mẫu</h2></div><div class="areas">{"".join(f'<a href="{ppath(p)}"><b style="font-size:17px">{p["name"]}</b><span>{p["short"]}</span></a>' for p in P)}</div></div></section>
{cta()}'''
    sch = [itemlist("Kho sản phẩm nội thất VND Home", [(n, cpath(c)) for c, n, s, d, i in CATS])]
    return {"path": HUB, "title": f"Kho sản phẩm nội thất gỗ MDF – {len(P)} mẫu đóng theo yêu cầu | VND Home",
            "desc": f"Kho {len(P)} mẫu nội thất gỗ MDF của xưởng VND Home Hải Phòng: tủ bếp, tủ quần áo, giường, bàn phấn, bàn thờ, kệ tivi, tủ giày, bàn học, sofa. Làm theo kích thước, 3D miễn phí.",
            "body": body, "crumbs": [("Sản phẩm", HUB)], "ptype": "CollectionPage", "schema": sch}

def cat_page(c):
    slug, name, svc, d, icon = CAT[c]
    items = in_cat(c)
    body = f'''<section class="phero"><div class="wrap">{crumbs_html([("Sản phẩm", HUB), (name, cpath(c))])}<p class="kick">Kho sản phẩm</p><h1>Các mẫu {gx(c, name)} đóng theo yêu cầu</h1>
<p class="lead">{d} Tất cả làm theo kích thước thật của nhà anh chị, xem bản 3D trước khi sản xuất.</p>
<div class="btns"><a class="btn b-or" href="{ZALO}" rel="nofollow noopener" target="_blank">{ic("chat",18)}Nhận 3D miễn phí</a><a class="btn b-ln" href="tel:{TEL}">{ic("phone",18)}{PHONE}</a></div></div></section>
<section class="sec" style="padding-top:8px"><div class="wrap"><div class="grid3">{"".join(pcard(p) for p in items)}</div>
<p style="margin-top:28px">Xem cách làm, vật liệu và câu hỏi thường gặp về {lc(name)} tại trang <a href="{svc}">{name} VND Home</a>. Giá tham khảo theo mét dài, m² có ở <a href="/bang-gia-noi-that/">bảng giá nội thất</a>.</p></div></section>
<section class="sec paper"><div class="wrap"><div class="head"><h2>Nhóm sản phẩm khác</h2></div><div class="areas">{"".join(f'<a href="{cpath(x)}"><b>{n}</b><span>{dd}</span></a>' for x, n, s, dd, i in CATS if x != c)}</div></div></section>
{cta()}'''
    sch = [itemlist(f"Mẫu {lc(name)} VND Home", [(p["name"], ppath(p)) for p in items])]
    return {"path": cpath(c), "title": f"Mẫu {gx(c, name)} đóng theo yêu cầu – {len(items)} kiểu | VND Home Hải Phòng",
            "desc": (f"Sofa VND Home nhận làm kèm gói nội thất phòng khách, cùng xưởng sofa đối tác:" if c == "sofa" else f"Các mẫu {gx(c, name)} của xưởng VND Home:") + f" {', '.join(lc(p['name'].split(' gỗ')[0]) for p in items)}. Làm theo kích thước, 3D miễn phí.",
            "body": body, "crumbs": [("Sản phẩm", HUB), (name, cpath(c))], "ptype": "CollectionPage", "schema": sch}

def prod_page(p):
    slug, cname, svc, cd, icon = CAT[p["cat"]]
    sib = [x for x in in_cat(p["cat"]) if x is not p]
    spec = "".join(f"<tr><th>{k}</th><td>{v}</td></tr>" for k, v in p["specs"])
    fit = "".join(f"<li>{x}</li>" for x in p["fit"])
    cus = "".join(f"<li>{x}</li>" for x in p["custom"])
    intro = "".join(f"<p>{x}</p>" for x in p["intro"])
    rel = "".join(f'<a href="{ppath(x)}"><b style="font-size:17px">{x["name"]}</b><span>{x["short"]}</span></a>' for x in sib)
    crumbs = [("Sản phẩm", HUB), (cname, cpath(p["cat"])), (p["name"], ppath(p))]
    body = f'''<section class="phero"><div class="wrap grid2"><div>{crumbs_html(crumbs)}<p class="kick">{cname}</p><h1>{p["name"]}</h1><p class="lead">{p["short"]} {"Làm theo kích thước phòng, kèm gói nội thất VND Home." if p["cat"] == "sofa" else "Đóng theo kích thước nhà anh chị tại xưởng VND Home Hải Phòng."}</p>
<div class="btns"><a class="btn b-or" href="{ZALO}" rel="nofollow noopener" target="_blank">{ic("chat",18)}Nhận báo giá mẫu này</a><a class="btn b-ln" href="tel:{TEL}">{ic("phone",18)}{PHONE}</a></div></div>{ph(p["name"], icon)}</div></section>
<section class="sec"><div class="wrap grid2"><div><h2>Giới thiệu mẫu</h2>{intro}</div><div><h2>Thông số tham khảo</h2><table class="spec"><tbody>{spec}</tbody></table><p class="small mut" style="margin-top:10px">Số đo phổ biến để tham khảo. Kích thước thật đo tận nơi theo từng công trình.</p></div></div></section>
<section class="sec paper"><div class="wrap grid2"><div><h2>Hợp với</h2><ul class="checks">{fit}</ul></div><div><h2>Anh chị có thể chọn</h2><ul class="checks">{cus}</ul></div></div></section>
<section class="sec"><div class="wrap"><div class="note"><b>Giá mẫu này tính thế nào?</b> Giá theo kích thước, vật liệu và phụ kiện anh chị chọn. Xem giá tham khảo tại <a href="/bang-gia-noi-that/">bảng giá nội thất</a>, hoặc nhắn Zalo ảnh và số đo để nhận báo giá chi tiết. Cách làm và vật liệu {lc(cname)} xem thêm ở trang <a href="{svc}">{cname} VND Home</a>.</div></div></section>
{f'<section class="sec" style="padding-top:0"><div class="wrap"><div class="head"><h2>Mẫu {lc(cname)} khác</h2></div><div class="areas">{rel}</div></div></section>' if rel else ""}
{faq_html(p["faq"])}{cta()}'''
    desc = (f'{p["name"]} làm kèm gói nội thất VND Home Hải Phòng. {p["short"]} 3D miễn phí cả phòng.' if p['cat'] == 'sofa' else f'{p["name"]} đóng theo yêu cầu tại xưởng VND Home Hải Phòng. {p["short"]} Đo tận nơi, 3D miễn phí, cắt CNC, lắp đặt tận nhà.')
    if len(desc) > 165: desc = desc[:162].rsplit(" ", 1)[0] + "…"
    return {"path": ppath(p), "title": f'{p["name"]} {"làm theo kích thước" if p["cat"] == "sofa" else "đóng theo yêu cầu"} | VND Home Hải Phòng', "desc": desc,
            "body": body, "faq": p["faq"], "crumbs": crumbs, "ptype": "ItemPage"}

def ALL():
    return [hub()] + [cat_page(c[0]) for c in CATS] + [prod_page(p) for p in P]
