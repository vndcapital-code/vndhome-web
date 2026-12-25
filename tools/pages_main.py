# -*- coding: utf-8 -*-
from vnd import *

def card(u, img, t, d, more="Xem chi tiết"):
    sz = "(max-width: 560px) 100vw, (max-width: 900px) 50vw, 380px"
    return f'<a class="card" href="{u}">{kpic(img[3:], t, sz) if img.startswith("sp:") else pic(img, t, sz)}<div class="tx"><h3>{t}</h3><p>{d}</p><span class="more">{more} {ic("arrow",16)}</span></div></a>'

def feats(items, dark=False, one=False):
    return f'<div class="feat{" one" if one else ""}">' + "".join(f'<div>{ic(i,30)}<h3>{t}</h3><p>{d}</p></div>' for i, t, d in items) + "</div>"

STEPS = [("Tư vấn", "Gọi hoặc nhắn Zalo: nhu cầu, phong cách, ngân sách và thời gian muốn vào ở."),
         ("Đo tận nơi", "Đo từng bức tường, vị trí điện, nước, cột, dầm, trần; chụp ảnh hiện trạng."),
         ("Thiết kế 3D", "Dựng phương án 3D đúng số đo căn nhà, chỉnh đến khi anh chị ưng ý."),
         ("Báo giá bóc tách", "Phần mềm bóc từng tấm ván, phụ kiện, công thợ. Ghi rõ vật liệu từng hạng mục."),
         ("Ký hợp đồng", "Chốt thiết kế, đặt cọc, chốt lịch sản xuất và lắp đặt theo ngày."),
         ("Cắt CNC tại xưởng", "Máy CNC 4 đầu cắt, khoan theo file bóc tách; dán cạnh kín mép."),
         ("Vận chuyển, lắp đặt", "Chở thẳng từ xưởng đến công trình, lắp đặt, vệ sinh sau thi công."),
         ("Nghiệm thu, bảo hành", "Nghiệm thu cùng chủ nhà, bàn giao, bảo hành 24 tháng.")]

def steps_html():
    return '<ol class="steps">' + "".join(f"<li><h3>{t}</h3><p>{d}</p></li>" for t, d in STEPS) + "</ol>"

def steps_sec(title="Tám bước rõ ràng, biết trước chi phí", cls="paper"):
    return f'<section class="sec {cls}"><div class="wrap"><div class="head"><p class="kick">Quy trình</p><h2>{title}</h2><p class="lead">Anh chị duyệt bản 3D và báo giá chi tiết trước khi xưởng cắt tấm ván đầu tiên. Chi phí chỉ thay đổi khi anh chị đổi thiết kế.</p></div>{steps_html()}<p style="margin-top:28px"><a class="more" href="/quy-trinh/">Xem chi tiết từng bước {ic("arrow",16)}</a></p></div></section>'

PRICES = [("Tủ quần áo", "1.750.000", "đ / m² mặt đứng", ["Thân MDF chống ẩm", "Cánh phủ Melamine", "Bản lề giảm chấn"], "/tu-quan-ao-hai-phong/"),
          ("Giường ngủ", "4.500.000", "đ / chiếc", ["Giường 1m6 – 1m8", "Đầu giường ốp MDF", "Phản MDF 17 mm"], "/giuong-ngu-hai-phong/"),
          ("Kệ tivi", "1.250.000", "đ / mét dài", ["Kệ thấp có ngăn kéo", "Ray bi giảm chấn", "Phối màu theo phòng"], "/ke-tivi-vach-op-hai-phong/")]

def price_html():
    cards = "".join(f'<div><h3>{t}</h3><p class="mut small" style="margin:0">Giá từ</p><p class="v">{v}</p><p class="u">{u}</p><ul class="checks">{"".join(f"<li>{x}</li>" for x in L)}</ul><a class="more" href="{link}">Chi tiết {t.lower()} {ic("arrow",16)}</a></div>' for t, v, u, L, link in PRICES)
    return f'<div class="price">{cards}</div><p class="small mut" style="margin-top:18px">Giá tham khảo năm 2026, chưa gồm VAT. Giá thực tế phụ thuộc kích thước, loại ván, bề mặt và phụ kiện; báo giá chi tiết gửi miễn phí sau khi đo.</p>'

AREA_CARDS = [("/khu-vuc-phuc-vu/#hai-phong", "Hải Phòng", "Nội thành, Thủy Nguyên, An Dương, Kiến An, Kiến Thụy, Tiên Lãng, Vĩnh Bảo…"),
              ("/noi-that-hai-duong/", "Hải Dương cũ", "Nay thuộc TP Hải Phòng: Hải Dương, Chí Linh, Kinh Môn…"),
              ("/noi-that-quang-ninh/", "Quảng Ninh", "Hạ Long, Uông Bí, Quảng Yên, Cẩm Phả, Đông Triều"),
              ("/noi-that-thai-binh-hung-yen/", "Thái Bình, Hưng Yên", "Khoảng 1 giờ đi xe từ xưởng"),
              ("/noi-that-ha-noi/", "Hà Nội", "Khoảng 2 giờ theo cao tốc Hà Nội – Hải Phòng"),
              ("/khu-vuc-phuc-vu/", "Các tỉnh trong 300 km", "Bắc Ninh, Ninh Bình, Lạng Sơn, Thái Nguyên, Phú Thọ, Thanh Hóa…")]

def areas_html():
    return '<div class="areas">' + "".join(f'<a href="{u}"><b>{t}</b><span>{d}</span></a>' for u, t, d in AREA_CARDS) + "</div>"

HOME_FAQ = [
 ("Xưởng nội thất VND Home ở đâu?", f"VND Home là xưởng nội thất gỗ công nghiệp MDF tại Hải Phòng, xưởng đặt tại {ADDR}, mở cửa {HOURS} hằng ngày. Đơn vị chủ quản là {LEGAL} (mã số doanh nghiệp {MST}). Gọi hoặc Zalo {PHONE} để hẹn lịch đo."),
 ("VND Home nhận làm nội thất ở những tỉnh nào?", "Nhận đo, sản xuất và lắp đặt trong bán kính khoảng 300 km quanh Hải Phòng: Hải Phòng (gồm cả Hải Dương cũ), Quảng Ninh, Hà Nội, Hưng Yên (gồm Thái Bình cũ), Bắc Ninh, Ninh Bình, Lạng Sơn, Thái Nguyên, Phú Thọ và Thanh Hóa."),
 ("Thiết kế 3D có mất phí không?", "Không. Sau khi đo thực tế, VND Home dựng bản 3D theo đúng kích thước căn nhà và gửi kèm báo giá chi tiết, không thu phí thiết kế."),
 ("Nên dùng MDF thường hay MDF chống ẩm?", "Khu vực bếp, nhà tắm, tường hay ẩm nên dùng MDF chống ẩm lõi xanh. Phòng ngủ, phòng khách khô ráo có thể dùng MDF thường để tiết kiệm chi phí."),
 ("Làm nội thất chung cư mất bao lâu?", "Căn hộ 2 phòng ngủ dự kiến 7 – 15 ngày làm việc kể từ khi chốt thiết kế và đặt cọc, tùy khối lượng. Tủ bếp riêng lẻ khoảng 5 – 7 ngày."),
 ("Giá nội thất được tính thế nào?", "Giá tính theo bóc tách thực tế từng tấm ván, phụ kiện và công thợ của chính phương án 3D đã chốt. Giá tham khảo: tủ quần áo từ 1.750.000 đ/m² mặt đứng, kệ tivi từ 1.250.000 đ/mét dài, giường từ 4.500.000 đ/chiếc (chưa VAT)."),
 ("Thanh toán như thế nào?", "Ba đợt: 50% khi ký hợp đồng, 40% khi giao hàng đến công trình, 10% sau khi nghiệm thu."),
 ("Bảo hành bao lâu?", "Bảo hành 24 tháng cho kết cấu và phụ kiện trong điều kiện sử dụng bình thường."),
]

def home():
    hero_sizes = "100vw"
    body = f'''<section class="hero">{pic("hero", "Bếp gỗ hiện đại với đảo bếp, phong cách nội thất VND Home thực hiện", hero_sizes, eager=True)}<div class="wrap">
<p class="kick">Xưởng nội thất gỗ MDF · Hải Phòng</p>
<h1>Xưởng nội thất Hải Phòng, may đo cho từng căn nhà</h1>
<p class="lead">VND Home đo tận nơi, dựng 3D miễn phí, cắt ván bằng máy CNC tại xưởng và lắp đặt trọn gói nội thất chung cư, nhà phố: tủ bếp, tủ quần áo, giường, kệ tivi, vách ốp. Báo giá ghi rõ từng tấm ván trước khi làm.</p>
<div class="btns"><a class="btn b-or" href="{ZALO}" rel="nofollow noopener" target="_blank">{ic("chat",18)}Nhận thiết kế 3D miễn phí</a><a class="btn b-ln" href="tel:{TEL}">{ic("phone",18)}Gọi {PHONE}</a></div>
<div class="facts"><div><b>CNC 4 đầu</b><span>Cắt, khoan tại xưởng</span></div><div><b>3D miễn phí</b><span>Đúng số đo căn nhà</span></div><div><b>Báo giá bóc tách</b><span>Từng tấm ván, phụ kiện</span></div><div><b>300 km</b><span>Quanh Hải Phòng</span></div></div>
</div></section>

<section class="sec"><div class="wrap grid2" style="align-items:center"><div class="rad" style="aspect-ratio:4/3">{pic("khach-1", "Phòng khách căn hộ với vách gỗ và tủ kệ thấp", "(max-width: 760px) 100vw, 560px")}</div>
<div><p class="kick">Về VND Home</p><h2>Nội thất Hải Phòng làm thẳng từ xưởng, không qua trung gian</h2>
<p class="lead">VND Home thiết kế, sản xuất và lắp đặt nội thất gỗ công nghiệp MDF cho căn hộ chung cư, nhà phố và văn phòng. Mọi hạng mục được bóc tách trên phần mềm, cắt bằng máy CNC ngay tại xưởng ở Hải Phòng, nên kích thước khít, ít hao hụt và giá sát với chi phí thật.</p>
<ul class="checks"><li>Đo tận nơi, ghi đủ điện, nước, cột, dầm trước khi thiết kế</li><li>Bản 3D đúng số đo, chỉnh đến khi chủ nhà ưng ý</li><li>Báo giá ghi rõ loại ván, độ dày, bề mặt, phụ kiện từng hạng mục</li><li>MDF chống ẩm lõi xanh cho bếp và khu vực ẩm</li></ul>
<a class="more" href="/xuong-noi-that-hai-phong/">Xem xưởng sản xuất {ic("arrow",16)}</a></div></div></section>

<section class="sec paper"><div class="wrap"><div class="head"><p class="kick">Dịch vụ</p><h2>Nội thất gỗ MDF cho từng không gian</h2><p class="lead">Từ một chiếc tủ bếp đến nội thất trọn gói cả căn hộ, một đầu mối từ đo đạc đến bàn giao.</p></div>
<div class="svc">
{card("/noi-that-chung-cu-hai-phong/", "sp:tu-bep-co-dao", "Nội thất chung cư trọn gói", "Một hợp đồng cho cả căn: bếp, phòng ngủ, phòng khách, lô gia.")}
{card("/tu-bep-hai-phong/", "sp:tu-bep-chu-l", "Tủ bếp MDF chống ẩm", "Chữ I, L, U, bếp đảo. Đo theo vị trí bếp từ, hút mùi, chậu rửa.")}
{card("/tu-quan-ao-hai-phong/", "sp:tu-ao-canh-mo-kich-tran", "Tủ quần áo", "Kịch trần, cánh mở hoặc cánh lùa, chia khoang theo đồ dùng.")}
{card("/giuong-ngu-hai-phong/", "sp:giuong-dau-boc-ni", "Giường ngủ", "Giường 1m6 – 1m8, đầu giường ốp, ngăn kéo dưới gầm.")}
{card("/ke-tivi-vach-op-hai-phong/", "sp:vach-tivi-lam-go", "Kệ tivi và vách ốp", "Vách tivi, vách ốp tường, kệ trang trí đồng bộ màu phòng khách.")}
{card("/noi-that-nha-pho-hai-phong/", "sp:vach-tivi-kem-tu-ke", "Nội thất nhà phố", "Nhà ống, nhà liền kề nhiều tầng: tủ bếp, tủ áo, tủ giày, gầm cầu thang.")}
</div>
<p class="small" style="margin-top:22px">Sản phẩm khác: <a href="/noi-that-tron-goi-hai-phong/">nội thất trọn gói cả nhà</a> · <a href="/ban-tho-go-mdf-hai-phong/">bàn thờ gỗ MDF</a> · <a href="/sofa-hai-phong/">sofa đồng bộ</a> · <a href="/tu-giay-hai-phong/">tủ giày</a> · <a href="/ban-trang-diem-hai-phong/">bàn trang điểm</a> · <a href="/ban-lam-viec-hai-phong/">bàn làm việc, bàn học</a> · <a href="/phong-tho-go-mdf-hai-phong/">kệ thờ, tủ thờ</a> · <a href="/noi-that-van-phong-hai-phong/">nội thất văn phòng</a> · <a href="/noi-that-homestay-ha-long/">homestay, căn hộ cho thuê</a> · Kiến trúc sư, nhà thiết kế: <a href="/hop-tac-kien-truc-su/">hợp tác gia công theo bản vẽ</a> · Nhà thầu: <a href="/gia-cong-noi-that-cho-nha-thau/">gia công đồ gỗ cho công trình</a></p></div></section>

<section class="sec dark"><div class="wrap"><div class="head"><p class="kick">Lý do chọn</p><h2>Vì sao chủ nhà chọn xưởng VND Home</h2></div>
{feats([("cnc","Cắt CNC tại xưởng","Máy CNC router 4 đầu, bàn 2500 × 1300 mm, cắt trọn khổ ván 1220 × 2440 mm. Mép cắt sạch, lỗ bản lề khoan sẵn."),
("cube","Thiết kế 3D miễn phí","Thấy rõ phương án trong chính căn nhà mình trước khi quyết định, không phải đoán qua ảnh mẫu."),
("doc","Báo giá minh bạch","Phần mềm bóc tách từng tấm ván, mét dán cạnh, bản lề, ray và công thợ; dễ so sánh với đơn vị khác."),
("leaf","Vật liệu đúng chỗ","MDF chống ẩm lõi xanh cho bếp, nhà tắm; MDF thường cho phòng khô. Hãng ván theo lựa chọn của khách."),
("clock","Tiến độ theo ngày","Lịch sản xuất và lắp đặt chốt trong hợp đồng, cập nhật qua Zalo cho chủ nhà."),
("shield","Bảo hành 24 tháng","Kết cấu và phụ kiện. Xưởng ở Hải Phòng nên hỗ trợ nhanh khi cần.")], True)}
</div></section>

{steps_sec()}

<section class="sec"><div class="wrap"><div class="head"><p class="kick">Giá tận xưởng</p><h2>Bảng giá nội thất Hải Phòng tham khảo</h2><p class="lead">Sản xuất trực tiếp tại xưởng nên giá sát chi phí thật. Xem cách tính và các yếu tố làm thay đổi giá ở trang bảng giá.</p></div>
{price_html()}<p style="margin-top:8px"><a class="more" href="/bang-gia-noi-that/">Xem bảng giá đầy đủ {ic("arrow",16)}</a></p></div></section>

<section class="sec sand"><div class="wrap"><div class="head"><p class="kick">Khu vực phục vụ</p><h2>Làm nội thất trong bán kính 300 km quanh Hải Phòng</h2><p class="lead">Xưởng đặt tại Kiến Thụy, Hải Phòng. Đội đo và đội lắp đặt đi theo tuyến, đồ được chở thẳng từ xưởng đến công trình.</p></div>{areas_html()}</div></section>

<section class="sec"><div class="wrap"><div class="head"><p class="kick">Kiến thức</p><h2>Đọc trước khi làm nội thất</h2></div>
<div class="grid3">
<a class="card" href="/kien-thuc/lam-noi-that-o-hai-phong-can-biet/"><div class="tx"><h3>Làm nội thất ở Hải Phòng: 7 điều cần biết</h3><p>Nồm ẩm ven biển, quy định chung cư, nhà ống nhiều tầng, chi phí và cách chọn xưởng.</p><span class="more">Đọc bài {ic("arrow",16)}</span></div></a>
<a class="card" href="/kien-thuc/chi-phi-noi-that-chung-cu-2-phong-ngu/"><div class="tx"><h3>Chi phí nội thất chung cư 2 phòng ngủ tính thế nào?</h3><p>Cách tự ước tính theo m² mặt đứng, mét dài và từng hạng mục, kèm ví dụ cụ thể.</p><span class="more">Đọc bài {ic("arrow",16)}</span></div></a>
<a class="card" href="/kien-thuc/dat-xuong-hay-mua-do-noi-that-san/"><div class="tx"><h3>Đặt xưởng nội thất hay mua đồ làm sẵn?</h3><p>So sánh kích thước, vật liệu, thời gian, giá và cách kết hợp tiết kiệm nhất.</p><span class="more">Đọc bài {ic("arrow",16)}</span></div></a>
</div></div></section>

<section class="sec sand" id="danh-gia"><div class="wrap grid2" style="align-items:center"><div><p class="kick">Đánh giá</p><h2>Khách hàng đánh giá VND Home trên Google</h2>
<p class="lead">Đánh giá do chính khách hàng viết trên Google Maps, xưởng không sửa hay chọn lọc. Anh chị đã làm nội thất với VND Home, mời anh chị chấm sao và kể lại trải nghiệm để người sau dễ chọn xưởng.</p></div>
<div><div class="btns"><a class="btn b-or" href="{REVIEW}" rel="noopener" target="_blank"><span aria-hidden="true" style="font-size:20px;line-height:1">★</span>Đánh giá VND Home trên Google</a></div>
<p class="small mut" style="margin-top:14px">Bấm nút là mở thẳng ô chấm sao của xưởng trên Google, đăng nhập Gmail là đánh giá được.</p></div></div></section>

{faq_html(HOME_FAQ)}
{cta()}'''
    return {"path": "/", "title": "VND Home – Xưởng nội thất MDF Hải Phòng | Làm trọn gói cả nhà, giá tận xưởng",
            "desc": "Xưởng nội thất Hải Phòng VND Home: thiết kế, sản xuất, thi công nội thất chung cư, nhà phố trọn gói bằng gỗ MDF. Cắt CNC tại xưởng, 3D miễn phí, báo giá từng tấm ván. Gọi 0785 552 222.",
            "body": body, "faq": HOME_FAQ, "img": "hero", "preload": preload_hero("hero", hero_sizes)}

# ---------- trang dịch vụ (khung chung) ----------
def svc_page(path, crumb, kick, h1, lead, img, alt, intro_h2, intro, points, table, faq, title, desc, sname, offers=None, extra="", gallery=None, related=None):
    pts = feats(points, one=True)
    tbl = ""
    if table:
        head, rows, cap = table
        tbl = f'<section class="sec"><div class="wrap"><div class="head"><p class="kick">Vật liệu</p><h2>{cap}</h2></div><div class="tw"><table class="tbl"><thead><tr>{"".join(f"<th>{h}</th>" for h in head)}</tr></thead><tbody>{"".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)}</tbody></table></div></div></section>'
    gal = ""
    if gallery:
        gal = '<section class="sec paper"><div class="wrap"><div class="head"><p class="kick">Tham khảo phong cách</p><h2>Một số phong cách có thể làm bằng MDF</h2><p class="lead mut">Ảnh minh họa phong cách; ảnh công trình thật của VND Home được cập nhật dần.</p></div><div class="grid3">' + "".join(f'<figure style="margin:0"><div class="rad" style="aspect-ratio:4/3">{pic(i, c, "(max-width: 560px) 100vw, 380px")}</div><figcaption class="small mut" style="margin-top:8px">{c}</figcaption></figure>' for i, c in gallery) + "</div></div></section>"
    rel = ""
    if related:
        rel = '<section class="sec"><div class="wrap"><div class="head"><p class="kick">Xem thêm</p><h2>Hạng mục liên quan</h2></div><div class="areas">' + "".join(f'<a href="{u}"><b>{t}</b><span>{d}</span></a>' for u, t, d in related) + "</div></div></section>"
    body = f'''{page_hero([(crumb, path)], kick, h1, lead, img, alt)}
<section class="sec"><div class="wrap grid2"><div><h2>{intro_h2}</h2>{intro}</div><div>{pts}</div></div></section>
{extra}{tbl}{gal}{steps_sec(cls="paper" if not gallery else "")}{rel}{faq_html(faq)}{cta()}'''
    schema = [service_schema(sname, path, desc, offers)]
    return {"path": path, "title": title, "desc": desc, "body": body, "faq": faq, "img": img, "crumbs": [(crumb, path)], "schema": schema}
