# -*- coding: utf-8 -*-
# Kho sản phẩm: /san-pham/ -> /san-pham/<danh-muc>/ -> /san-pham/<danh-muc>/<mau>/
from vnd import *
from sp_data import CATS, P
import json, os
KM = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "khometa.json")))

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

KH = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "khohero.json")))
def imgs(p):
    # Ảnh đầu trang đứng đầu danh sách; mỗi mẫu một ảnh đầu trang riêng, không trùng mẫu khác
    L = KM.get(p["slug"], []); h = KH.get(p["slug"], 0)
    return [L[h]] + L[:h] + L[h+1:] if L else L
def iurl(m, w=None): return f'/img/sp/{m["f"]}-{w or m["w"]}.webp'
def alt(p, i):
    # Từ khóa thô cho tìm kiếm ảnh: tên mẫu + nơi hợp + thương hiệu + Hải Phòng
    fit = p["fit"][(i - 1) % len(p["fit"])]
    return f'{p["name"]} mẫu {i} – hợp {lc(fit)}, nội thất VND Home Hải Phòng'
def cap(p, i): return f'Mẫu tham khảo {i}: {lc(p["name"])}. VND Home đóng theo kích thước nhà anh chị.'
def simg(m, a, sizes="(max-width: 760px) 100vw, 50vw", eager=False):
    ss = ", ".join(f"{iurl(m, w)} {w}w" for w in m["ws"])
    h = m["h"]; load = 'fetchpriority="high" loading="eager"' if eager else 'loading="lazy"'
    return (f'<img src="{iurl(m)}" srcset="{ss}" sizes="{sizes}" width="{m["w"]}" height="{h}" alt="{esc(a)}" {load} '
            f'decoding="async" style="background:{m["bg"]};width:100%;height:auto;border-radius:var(--r)">')
def cover(p, icon, eager=False, sizes="(max-width: 760px) 100vw, 33vw"):
    L = imgs(p)
    return simg(L[0], alt(p, 1), sizes, eager) if L else ph(p["name"], icon)

# Cách tính giá từng mẫu. Chỉ dùng mức giá đã công bố ở bảng giá 2026 (chưa VAT); mẫu chưa có mức công bố thì ghi đơn vị tính và báo giá sau khi đo.
GIA_CAT = {"tu-bep": ("mét dài", "mét", "1 bộ", "đo theo chiều dài tủ dưới và tủ trên"),
           "tu-quan-ao": ("m² mặt đứng", "m²", "1 cái", "rộng × cao mặt tủ"),
           "giuong-ngu": ("chiếc", "cái", "1 chiếc", "theo kích thước đệm"),
           "ban-trang-diem": ("cái", "cái", "1 bộ", "theo kích thước bàn, gương và số ngăn"),
           "ban-tho": ("cái", "cái", "1 bộ", "theo kích thước và số tầng, số ngăn"),
           "ke-tivi-vach-op": ("m² vách", "m²", "1 bộ", "rộng × cao mảng vách"),
           "tu-giay": ("cái", "cái", "1 cái", "theo chiều dài, chiều cao và số ngăn"),
           "ban-lam-viec": ("cái", "cái", "1 bộ", "theo kích thước bàn và giá sách đi kèm"),
           "sofa": ("bộ", "bộ", "1 bộ", "theo số chỗ ngồi và chất liệu bọc"),
           "tu-lavabo-logia": ("cái", "cái", "1 cái", "theo kích thước tủ"),
           "tu-ke-trang-tri": ("cái", "cái", "1 bộ", "theo kích thước và số ngăn kệ")}
GIA_REF = {  # slug: (đơn vị, giá từ, ghi chú, ví dụ)
    "tu-ao-canh-mo-kich-tran": ("m² mặt đứng", "1.750.000 đ", "thân MDF chống ẩm, cánh phủ Melamine, bản lề giảm chấn", "Tủ rộng 2,4 m, cao 2,6 m = 6,24 m² × 1.750.000 đ ≈ 10.920.000 đ."),
    "tu-ao-canh-lua": ("m² mặt đứng", "1.750.000 đ", "thân MDF chống ẩm, cánh phủ Melamine; ray cánh lùa tính theo loại chọn", "Tủ rộng 2,4 m, cao 2,6 m = 6,24 m² × 1.750.000 đ ≈ 10.920.000 đ."),
    "tu-ao-goc-chu-l": ("m² mặt đứng", "1.750.000 đ", "thân MDF chống ẩm, cánh phủ Melamine; cộng diện tích cả hai cạnh tủ", "Hai cạnh 1,8 m và 1,2 m, cao 2,6 m = 7,8 m² × 1.750.000 đ ≈ 13.650.000 đ."),
    "tu-ao-lien-ban-phan": ("m² mặt đứng", "1.750.000 đ", "mức cho phần tủ áo; phần bàn phấn, gương báo thêm sau khi đo", "Phần tủ rộng 1,8 m, cao 2,6 m = 4,68 m² × 1.750.000 đ ≈ 8.190.000 đ, chưa gồm bàn phấn."),
    "giuong-hop-ngan-keo": ("chiếc", "4.500.000 đ", "giường 1m6 – 1m8, đầu ốp MDF, phản 17 mm; phần ngăn kéo báo thêm theo số ngăn", "Giường 1m8 đầu ốp MDF từ 4.500.000 đ, cộng ngăn kéo theo số ngăn chọn."),
    "giuong-dau-boc-ni": ("chiếc", "4.500.000 đ", "mức cho giường 1m6 – 1m8 đầu ốp MDF; đầu bọc nỉ báo thêm theo vải chọn", "Giường 1m8 từ 4.500.000 đ, cộng phần bọc nỉ đầu giường."),
    "ke-tivi-treo-tuong": ("mét dài", "1.250.000 đ", "kệ có ngăn kéo, ray giảm chấn, phối màu theo phòng", "Kệ dài 2,4 m × 1.250.000 đ = 3.000.000 đ."),
}
GIA_SLUG = {"ke-tivi-treo-tuong": ("mét dài", "mét", "1 cái", "theo chiều dài kệ"), "tu-tho-dung": ("cái", "cái", "1 cái", "theo kích thước tủ"),
            "giuong-tang-tre-em": ("bộ", "bộ", "1 bộ", "theo kích thước hai tầng giường và cầu thang, ngăn kéo"),
            "giuong-buc-kieu-nhat": ("m² bục", "m²", "1 bộ", "rộng × dài mặt bục")}
def gia(p):
    u, u1, ub, how = GIA_SLUG.get(p["slug"], GIA_CAT[p["cat"]])
    return u, u1, ub, how, GIA_REF.get(p["slug"])
def gia_text(p):
    u, u1, ub, how, ref = gia(p); ln = lc(p["name"])
    if p["cat"] == "sofa":
        return (f"{p['name']} tính theo bộ, giá theo số chỗ ngồi, kích thước, khung và chất liệu bọc. VND Home báo giá sofa khi làm kèm gói nội thất phòng khách, "
                f"sau khi chốt kích thước và vải bọc. Nhắn Zalo ảnh mẫu và kích thước phòng để nhận giá sơ bộ.")
    if ref:
        return f"Giá tham khảo 2026 từ {ref[1]}/{ref[0]}, chưa VAT ({ref[2]}). {ref[3]} Giá chính thức theo báo giá bóc tách sau khi đo."
    return (f"{p['name']} tính theo {u}, đo {how}. Giá thay đổi theo kích thước, loại ván, bề mặt và phụ kiện, "
            f"nên VND Home báo giá bóc tách từng tấm ván sau khi đo, gửi miễn phí. Nhắn Zalo ảnh mẫu và số đo để nhận giá sơ bộ trong ngày.")
def gia_faq(p, n):
    u, u1, ub, how, ref = gia(p); ln = lc(p["name"])
    q = [(f"{p['name']} giá bao nhiêu?", gia_text(p)),
         (f"Giá {ln} bao nhiêu 1 {u1}?", (f"Từ {ref[1]}/{ref[0]} (giá tham khảo 2026, chưa VAT). {ref[3]}" if ref else gia_text(p) if p["cat"] == "sofa" else
             f"Mẫu này tính theo {u}. Đơn giá 1 {u1} phụ thuộc loại ván MDF thường hay chống ẩm, bề mặt Melamine, Laminate hay Acrylic và phụ kiện, nên VND Home báo đúng đơn giá sau khi đo và chốt vật liệu.")),
         (f"Làm {ub} {ln} hết bao nhiêu tiền?", f"Tổng tiền {ub} bằng kích thước thật nhân đơn giá {u} theo vật liệu anh chị chọn, cộng phụ kiện. VND Home đo tận nơi, dựng 3D và gửi báo giá chi tiết miễn phí trước khi đặt cọc."),
         (f"Có những mẫu {ln} nào?", f"Trang này có {n} mẫu {ln} tham khảo. Anh chị chọn kiểu ưng ý, VND Home đóng theo kích thước nhà, đổi màu, chỉnh số ngăn theo yêu cầu.")]
    return q if n >= 2 else q[:3]
def gia_html(p):
    u, u1, ub, how, ref = gia(p); ln = lc(p["name"])
    cell = f"Từ {ref[1]}/{ref[0]}, chưa VAT" if ref else "Báo giá bóc tách sau khi đo, miễn phí"
    return (f'<section class="sec" id="gia"><div class="wrap grid2"><div><h2>Giá {ln} bao nhiêu?</h2><p>{gia_text(p)}</p>'
            f'<p class="small mut">Xem thêm <a href="/bang-gia-noi-that/">bảng giá nội thất 2026</a>.</p></div>'
            f'<div><table class="spec"><tbody><tr><th>Đơn vị tính</th><td>{u}</td></tr><tr><th>Cách đo</th><td>{how[0].upper() + how[1:]}</td></tr>'
            f'<tr><th>Giá</th><td>{cell}</td></tr><tr><th>Giá phụ thuộc</th><td>Kích thước, loại ván, bề mặt, phụ kiện</td></tr></tbody></table>'
            f'<div class="btns" style="margin-top:14px"><a class="btn b-or" href="{ZALO}" rel="nofollow noopener" target="_blank">{ic("chat",18)}Nhận báo giá {ln}</a></div></div></div></section>')
SHOW = 9  # 1 ảnh lớn + 8 ảnh nhỏ = 3 hàng đều trên máy tính
GAL_JS = """<div class="lb" id="lb" hidden><button class="lbx" aria-label="Đóng">×</button><button class="lbp" aria-label="Ảnh trước">‹</button><img alt=""><button class="lbn" aria-label="Ảnh sau">›</button><span class="lbc"></span></div>
<script>(function(){var g=document.querySelector('.gal');if(!g)return;var b=document.getElementById('gm');if(b)b.onclick=function(){g.classList.add('all');b.remove()};
var L=[].slice.call(g.querySelectorAll('a')),lb=document.getElementById('lb'),im=lb.querySelector('img'),c=lb.querySelector('.lbc'),i=0;
function show(k){i=(k+L.length)%L.length;im.src=L[i].href;im.alt=L[i].querySelector('img').alt;c.textContent=(i+1)+' / '+L.length}
function close(){lb.hidden=true;document.body.style.overflow=''}
L.forEach(function(a,k){a.onclick=function(e){e.preventDefault();show(k);lb.hidden=false;document.body.style.overflow='hidden'}});
lb.querySelector('.lbx').onclick=close;lb.querySelector('.lbp').onclick=function(){show(i-1)};lb.querySelector('.lbn').onclick=function(){show(i+1)};
lb.onclick=function(e){if(e.target===lb)close()};document.addEventListener('keydown',function(e){if(lb.hidden)return;if(e.key==='Escape')close();if(e.key==='ArrowLeft')show(i-1);if(e.key==='ArrowRight')show(i+1)})})();</script>"""
def gallery(p):
    L = imgs(p)
    if len(L) < 2: return ""
    fig = "".join(f'<figure{" class=x" if i > SHOW else ""}><a href="{iurl(m)}">{simg(m, alt(p, i), "(max-width: 760px) 100vw, 50vw" if i == 1 else "(max-width: 760px) 50vw, 25vw")}</a></figure>'
                  for i, m in enumerate(L, 1))
    more = f'<p class="gmw"><button class="btn b-ln" id="gm" type="button">Xem thêm {len(L) - SHOW} mẫu</button></p>' if len(L) > SHOW else ""
    return (f'<section class="sec paper"><div class="wrap"><div class="head"><h2>{len(L)} mẫu {lc(p["name"])} đẹp</h2>'
            f'<p class="lead mut">{len(L)} mẫu thiết kế tham khảo. Bấm vào ảnh để xem lớn. Anh chị chọn kiểu ưng ý, VND Home dựng 3D theo kích thước thật rồi mới sản xuất.</p></div>'
            f'<div class="gal{" f" if len(L) >= 3 else ""}">{fig}</div>{more}</div></section>')
def img_schema(p):
    return [{"@type": "ImageObject", "contentUrl": DOMAIN + iurl(m), "url": DOMAIN + iurl(m), "name": alt(p, i), "caption": cap(p, i),
             "width": m["w"], "height": m["h"], "encodingFormat": "image/webp", **({"representativeOfPage": True} if i == 1 else {})}
            for i, m in enumerate(imgs(p), 1)]

def pcard(p, eager=False):
    icon = CAT[p["cat"]][4]
    return (f'<a class="card" href="{ppath(p)}">{cover(p, icon, eager)}<div class="tx"><h3>{p["name"]}</h3>'
            f'<p>{p["short"]}</p><span class="more">Xem chi tiết {ic("arrow",16)}</span></div></a>')

def itemlist(name, items):
    return {"@type": "ItemList", "name": name, "numberOfItems": len(items),
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "url": DOMAIN + u} for i, (n, u) in enumerate(items)]}

def hub():
    tiles = "".join(f'<a href="{cpath(c)}"><b>{n}</b><span>{d} {len(in_cat(c))} mẫu.</span></a>' for c, n, s, d, i in CATS)
    body = f'''<section class="phero"><div class="wrap">{crumbs_html([("Sản phẩm", HUB)])}<p class="kick">Kho sản phẩm</p><h1>Kho sản phẩm nội thất gỗ MDF VND Home</h1>
<p class="lead">{len(P)} mẫu nội thất xưởng VND Home sản xuất tại Hải Phòng, chia theo {len(CATS)} nhóm. Mỗi mẫu làm theo đúng kích thước nhà anh chị: đo tận nơi, dựng 3D miễn phí, cắt CNC tại xưởng.</p>
<div class="btns"><a class="btn b-or" href="{ZALO}" rel="nofollow noopener" target="_blank">{ic("chat",18)}Nhận 3D miễn phí</a><a class="btn b-ln" href="tel:{TEL}">{ic("phone",18)}{PHONE}</a></div></div></section>
<section class="sec" style="padding-top:8px"><div class="wrap"><div class="head"><h2>Chọn nhóm sản phẩm</h2><p class="lead mut">Mỗi mẫu có ảnh thiết kế tham khảo để anh chị chọn kiểu. Nhắn Zalo để xem ảnh công trình thật VND Home đã làm.</p></div><div class="areas">{tiles}</div></div></section>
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
<section class="sec" style="padding-top:8px"><div class="wrap"><div class="head"><h2>{len(items)} mẫu {lc(name)} của VND Home</h2></div><div class="grid3">{"".join(pcard(p, i == 0) for i, p in enumerate(items))}</div>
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
    n = len(imgs(p)); ln = lc(p["name"]); u1 = gia(p)[1]; fq = gia_faq(p, n) + p["faq"]
    body = f'''<section class="phero"><div class="wrap grid2"><div>{crumbs_html(crumbs)}<p class="kick">{cname}</p><h1>{p["name"]}</h1><p class="lead">{p["short"]} {"Làm theo kích thước phòng, kèm gói nội thất VND Home." if p["cat"] == "sofa" else "Đóng theo kích thước nhà anh chị tại xưởng VND Home Hải Phòng."}</p>
<div class="btns"><a class="btn b-or" href="{ZALO}" rel="nofollow noopener" target="_blank">{ic("chat",18)}Nhận báo giá mẫu này</a><a class="btn b-ln" href="tel:{TEL}">{ic("phone",18)}{PHONE}</a></div></div><div class="himg">{cover(p, icon, True, "(max-width: 760px) 100vw, 50vw")}</div></div></section>
<section class="sec"><div class="wrap grid2"><div><h2>Giới thiệu mẫu</h2>{intro}</div><div><h2>Thông số tham khảo</h2><table class="spec"><tbody>{spec}</tbody></table><p class="small mut" style="margin-top:10px">Số đo phổ biến để tham khảo. Kích thước thật đo tận nơi theo từng công trình.</p></div></div></section>
{gallery(p)}
<section class="sec paper"><div class="wrap grid2"><div><h2>Hợp với</h2><ul class="checks">{fit}</ul></div><div><h2>Anh chị có thể chọn</h2><ul class="checks">{cus}</ul></div></div></section>
{gia_html(p)}
{f'<section class="sec" style="padding-top:0"><div class="wrap"><div class="head"><h2>Mẫu {lc(cname)} khác</h2></div><div class="areas">{rel}</div></div></section>' if rel else ""}
{faq_html(fq)}{cta()}'''
    ref = gia(p)[4]; gp = f"giá từ {ref[1]}/{ref[0]}" if ref else f"giá theo {gia(p)[0]}"
    desc = f'{n} mẫu {ln} đẹp, {gp}. {p["short"]} Xưởng VND Home Hải Phòng đo tận nơi, 3D miễn phí.' if n >= 2 else None
    desc = desc or (f'{p["name"]} làm kèm gói nội thất VND Home Hải Phòng. {p["short"]} 3D miễn phí cả phòng.' if p['cat'] == 'sofa' else f'{p["name"]} đóng theo yêu cầu tại xưởng VND Home Hải Phòng. {p["short"]} Đo tận nơi, 3D miễn phí, cắt CNC, lắp đặt tận nhà.')
    if len(desc) > 165: desc = desc[:162].rsplit(" ", 1)[0] + "…"
    return {"path": ppath(p), "title": (f'{n} mẫu {ln} đẹp, giá bao nhiêu 1 {u1} | VND Home' if n >= 2 else f'{p["name"]} giá bao nhiêu 1 {u1} | VND Home Hải Phòng'), "desc": desc,
            "body": body, "faq": fq, "crumbs": crumbs, "ptype": "ItemPage", "schema": img_schema(p), **({"js": GAL_JS} if imgs(p) else {}),
            "imgs": [(DOMAIN + iurl(m), alt(p, i)) for i, m in enumerate(imgs(p), 1)],
            **({"og": (DOMAIN + iurl(imgs(p)[0]), imgs(p)[0]["w"], imgs(p)[0]["h"], alt(p, 1))} if imgs(p) else {})}

def ALL():
    return [hub()] + [cat_page(c[0]) for c in CATS] + [prod_page(p) for p in P]
