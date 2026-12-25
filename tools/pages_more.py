# -*- coding: utf-8 -*-
from vnd import *
from pages_main import feats, steps_sec, STEPS, areas_html, card, AREA_CARDS

XUONG_IMGS = [
 ("xuong-mat-tien", "Mặt tiền xưởng VND Home ở Kiến Thụy, Hải Phòng"),
 ("xuong-cua", "Máy cưa bàn trượt cắt tấm ván MDF"),
 ("xuong-dan-canh", "Máy dán cạnh và ván đã cắt chờ dán mép"),
 ("xuong-lap-tu", "Thợ lắp ráp thử tủ tại xưởng trước khi giao"),
 ("xuong-lap-bep", "Lắp khung tủ bếp MDF trắng tại xưởng"),
 ("xuong-tong", "Bên trong xưởng: khu cắt, dán cạnh và ván thành phẩm"),
]

def xuong_gallery(kick="Ảnh thật tại xưởng", title="Xưởng VND Home hôm nay", lead="Ảnh chụp tại xưởng ở Kiến Thụy, Hải Phòng, không phải ảnh minh họa.", imgs=None, more=False, cls="paper"):
    imgs = imgs or XUONG_IMGS
    figs = "".join(f'<figure style="margin:0"><div class="rad" style="aspect-ratio:4/3">{pic(n, c, "(max-width: 560px) 100vw, (max-width: 900px) 50vw, 380px")}</div><figcaption class="small mut" style="margin-top:8px">{c}</figcaption></figure>' for n, c in imgs)
    m = f'<p style="margin-top:24px"><a class="more" href="/xuong-noi-that-hai-phong/">Xem xưởng sản xuất {ic("arrow",16)}</a></p>' if more else ""
    return f'<section class="sec {cls}"><div class="wrap"><div class="head"><p class="kick">{kick}</p><h2>{title}</h2><p class="lead mut">{lead}</p></div><div class="grid3">{figs}</div>{m}</div></section>'

def xuong():
    faq = [("Xưởng VND Home dùng máy gì?", "Máy CNC router 4 đầu (bộ điều khiển LNC), bàn làm việc 2500 × 1300 mm, cắt trọn khổ ván tiêu chuẩn 1220 × 2440 mm, cùng máy dán cạnh và máy khoan."),
           ("Có tham quan xưởng được không?", f"Được. Anh chị gọi {PHONE} để hẹn giờ, xưởng ở {ADDR}."),
           ("Xưởng có nhận gia công cắt CNC cho đơn vị khác không?", f"Có thể nhận theo năng lực máy tại từng thời điểm. Liên hệ {PHONE} để trao đổi file và khối lượng.")]
    body = f'''{page_hero([("Xưởng sản xuất", "/xuong-noi-that-hai-phong/")], "Xưởng nội thất Hải Phòng", "Xưởng sản xuất nội thất gỗ công nghiệp tại Hải Phòng", "Từ bản 3D đến tấm ván cắt sẵn: bóc tách bằng phần mềm, xếp tấm tối ưu, cắt và khoan bằng máy CNC 4 đầu, dán cạnh kín mép ngay tại xưởng.", "xuong-cnc", "Máy CNC cắt ván gỗ MDF tại xưởng VND Home ở Kiến Thụy, Hải Phòng")}
<section class="sec"><div class="wrap grid2"><div><h2>Làm thẳng tại xưởng, không qua trung gian</h2>
<p>Nhiều đơn vị nội thất nhận đơn rồi đặt lại xưởng khác sản xuất. VND Home tự sản xuất toàn bộ phần gỗ công nghiệp tại xưởng ở {ADDR}, nên kiểm soát được kích thước, vật liệu và tiến độ của từng đơn hàng.</p>
<p>Mỗi đơn hàng đi qua cùng một dây chuyền: bóc tách chi tiết trên phần mềm, xếp tấm để giảm hao hụt, xuất file cho máy CNC, cắt và khoan, dán cạnh, kiểm tra và đóng gói theo phòng. Hạng mục xưởng không tự làm như đá, kính, nhôm kính, đồ bọc da được đặt theo đúng kích thước tủ và ghi riêng trong báo giá.</p>
<ul class="checks"><li>Máy CNC router 4 đầu, bàn 2500 × 1300 mm</li><li>Cắt trọn khổ ván 1220 × 2440 mm</li><li>Lỗ bản lề, lỗ chốt khoan sẵn theo file</li><li>Dán cạnh kín mép chống ẩm</li><li>Đội thợ lắp đặt riêng, vệ sinh sau thi công</li></ul></div>
<div>{feats([("cnc","Sai số nhỏ","Máy cắt theo file bóc tách nên các tấm khớp nhau, cánh đều, ít phải sửa tại công trình."),("leaf","Ít hao hụt","Phần mềm xếp tấm tối ưu trên khổ ván, giảm phần thừa và giảm giá thành."),("clock","Chủ động tiến độ","Lịch máy do xưởng tự sắp, không phụ thuộc bên gia công ngoài."),("truck","Chở thẳng đến công trình","Đơn vị chủ quản VND Capital có xe tải chở hàng đường bộ.")], one=True)}</div></div></section>
{steps_sec("Quy trình từ bản vẽ đến lắp đặt")}
{xuong_gallery()}
<section class="sec"><div class="wrap"><div class="note"><b>Muốn xem tận nơi?</b> Gọi {PHONE} để hẹn giờ, xưởng ở {ADDR}. <a href="{MAPS}" rel="noopener" target="_blank">Xem đường đến xưởng trên Google Maps</a>.</div></div></section>
{faq_html(faq)}{cta("Đến xem xưởng hoặc hẹn lịch đo", "Gọi trước để xưởng sắp người đón. Hoặc nhắn Zalo để đặt lịch đo tận nhà.")}'''
    return {"path": "/xuong-noi-that-hai-phong/", "title": "Xưởng nội thất Hải Phòng – Xưởng gỗ công nghiệp MDF cắt CNC | VND Home",
            "desc": "Xưởng sản xuất nội thất gỗ công nghiệp MDF tại Hải Phòng: máy CNC 4 đầu, bóc tách phần mềm, dán cạnh kín mép. Làm thẳng tại xưởng, giá sát chi phí. Gọi 0785 552 222.",
            "body": body, "faq": faq, "img": "xuong-cnc", "crumbs": [("Xưởng sản xuất", "/xuong-noi-that-hai-phong/")]}

def quy_trinh():
    detail = [
     ("Tư vấn", "Anh chị gọi hoặc nhắn Zalo, gửi ảnh hiện trạng hoặc bản vẽ mặt bằng nếu có. VND Home hỏi rõ hạng mục, phong cách, ngân sách, thời gian muốn vào ở và hẹn lịch đo."),
     ("Đo tận nơi", "Thợ đo từng bức tường bằng thước laser, ghi độ lệch tường, vị trí ổ điện, đường nước, điều hòa, cột, dầm, trần; chụp ảnh từng góc. Phiếu đo thiếu dữ liệu thì không chuyển sang thiết kế."),
     ("Thiết kế 3D", "Dựng 3D đúng số đo, chọn màu ván, bề mặt, kiểu cánh. Chỉnh sửa đến khi chủ nhà chốt phương án. Thiết kế miễn phí."),
     ("Báo giá bóc tách", "Phương án đã chốt được bóc tách thành từng tấm ván, phụ kiện, công thợ. Báo giá ghi rõ vật liệu, kích thước từng hạng mục và lịch thanh toán."),
     ("Ký hợp đồng", "Ký hợp đồng, đặt cọc đợt 1 (50%), chốt ngày sản xuất và ngày lắp đặt."),
     ("Sản xuất tại xưởng", "Xếp tấm tối ưu, cắt và khoan bằng máy CNC, dán cạnh kín mép, kiểm tra và đóng gói theo phòng."),
     ("Vận chuyển, lắp đặt", "Chở đến công trình, thanh toán đợt 2 (40%) khi giao hàng, lắp đặt, căn chỉnh cánh, vệ sinh sau thi công."),
     ("Nghiệm thu, bảo hành", "Nghiệm thu cùng chủ nhà theo bản 3D đã chốt, thanh toán 10% còn lại, bàn giao và bảo hành 24 tháng.")]
    ol = '<ol class="steps" style="grid-template-columns:1fr 1fr">' + "".join(f"<li><h3>{t}</h3><p>{d}</p></li>" for t, d in detail) + "</ol>"
    faq = [("Có phải đặt cọc trước khi thiết kế không?", "Không. Đo và thiết kế 3D miễn phí; chỉ đặt cọc khi anh chị đồng ý với phương án và báo giá."),
           ("Chủ nhà theo dõi tiến độ thế nào?", "Lịch sản xuất và lắp đặt ghi trong hợp đồng; xưởng cập nhật qua Zalo theo từng mốc."),
           ("Nghiệm thu theo tiêu chí gì?", "Theo bản 3D và báo giá đã chốt: kích thước, màu, phụ kiện, độ khít cánh, ngăn kéo chạy êm, vệ sinh sạch.")]
    body = f'''{page_hero([("Quy trình", "/quy-trinh/")], "Quy trình làm nội thất", "Quy trình làm nội thất 8 bước, biết trước chi phí", "Từ cuộc gọi đầu tiên đến ngày bàn giao: mỗi bước có số liệu và biên bản rõ ràng. Anh chị duyệt 3D và báo giá trước khi xưởng cắt tấm ván đầu tiên.", "khach-4", "Phòng khách sáng màu, nội thất tối giản")}
<section class="sec paper"><div class="wrap"><div class="head"><p class="kick">Tám bước</p><h2>Chi tiết từng bước</h2></div>{ol}</div></section>
<section class="sec"><div class="wrap"><div class="head"><p class="kick">Cam kết</p><h2>Ba cam kết với chủ nhà</h2></div>{feats([("doc","Không phát sinh ẩn","Chi phí chỉ thay đổi khi chủ nhà đổi thiết kế, có báo giá bổ sung để duyệt."),("clock","Tiến độ theo ngày","Lịch sản xuất và lắp đặt chốt trong hợp đồng, cập nhật qua Zalo."),("shield","Bảo hành 24 tháng","Kết cấu và phụ kiện, trong điều kiện sử dụng bình thường.")])}</div></section>
{faq_html(faq)}{cta()}'''
    howto = {"@type": "HowTo", "name": "Quy trình làm nội thất tại VND Home", "step": [{"@type": "HowToStep", "position": i + 1, "name": t, "text": d} for i, (t, d) in enumerate(detail)]}
    return {"path": "/quy-trinh/", "title": "Quy trình làm nội thất 8 bước – Đo, 3D, báo giá, CNC, lắp đặt | VND Home",
            "desc": "Quy trình làm nội thất tại VND Home Hải Phòng: tư vấn, đo tận nơi, 3D miễn phí, báo giá bóc tách, ký hợp đồng, cắt CNC, lắp đặt, nghiệm thu và bảo hành 24 tháng.",
            "body": body, "faq": faq, "img": "khach-4", "crumbs": [("Quy trình", "/quy-trinh/")], "schema": [howto]}

# ---------- khu vực ----------
REGIONS = [
 ("hai-phong", "Hải Phòng", "Nơi đặt xưởng. Phục vụ toàn thành phố: khu nội thành cũ (Lê Chân, Ngô Quyền, Hồng Bàng, Hải An, Dương Kinh, Đồ Sơn, Kiến An), Thủy Nguyên, An Dương, An Lão, Kiến Thụy, Tiên Lãng, Vĩnh Bảo và khu vực Hải Dương cũ. Trang riêng: <a href=\"/noi-that-kien-thuy/\">Kiến Thụy</a>, <a href=\"/noi-that-kien-an/\">Kiến An</a>, <a href=\"/noi-that-an-duong/\">An Dương</a>, <a href=\"/noi-that-thuy-nguyen/\">Thủy Nguyên</a>.", "/"),
 ("hai-duong", "Hải Dương cũ (nay thuộc Hải Phòng)", "Hải Dương, Chí Linh, Kinh Môn, Cẩm Giàng, Gia Lộc, Thanh Miện, Ninh Giang và các khu vực lân cận.", "/noi-that-hai-duong/"),
 ("quang-ninh", "Quảng Ninh", "Hạ Long, Uông Bí, Quảng Yên, Đông Triều, Cẩm Phả; Vân Đồn, Móng Cái theo lịch tuyến.", "/noi-that-quang-ninh/"),
 ("thai-binh-hung-yen", "Hưng Yên (gồm Thái Bình cũ)", "Thái Bình, Quỳnh Phụ, Thái Thụy, Kiến Xương, Tiền Hải, Hưng Yên, Văn Lâm, Mỹ Hào.", "/noi-that-thai-binh-hung-yen/"),
 ("ha-noi", "Hà Nội", "Các quận, huyện có chung cư và nhà phố, đi theo cao tốc Hà Nội – Hải Phòng.", "/noi-that-ha-noi/"),
 ("tinh-khac", "Các tỉnh khác trong 300 km", "Bắc Ninh (gồm Bắc Giang cũ), Ninh Bình (gồm Nam Định, Hà Nam cũ), Lạng Sơn, Thái Nguyên, Phú Thọ (gồm Vĩnh Phúc cũ), Thanh Hóa.", None)]

def khu_vuc():
    ARW = ic("arrow", 16)
    blocks = "".join(f'<div id="{i}" style="scroll-margin-top:90px"><b>{t}</b><span>{d}</span>{('<br><a class="more" href="' + u + '">Xem trang khu vực ' + ARW + '</a>') if u and u != "/" else ""}</div>' for i, t, d, u in REGIONS)
    faq = [("VND Home nhận làm nội thất bán kính bao xa?", "Khoảng 300 km quanh xưởng ở Hải Phòng, gồm Hải Phòng, Quảng Ninh, Hà Nội, Hưng Yên, Bắc Ninh, Ninh Bình, Lạng Sơn, Thái Nguyên, Phú Thọ và Thanh Hóa."),
           ("Ở tỉnh xa có được đo tận nơi không?", "Có. Lịch đo được ghép theo tuyến để giảm chi phí đi lại; ngày đo được hẹn trước với chủ nhà."),
           ("Chi phí vận chuyển đến tỉnh khác tính thế nào?", "Ghi thành dòng riêng trong báo giá trước khi ký hợp đồng, tùy quãng đường và khối lượng hàng."),
           ("Bảo hành ở tỉnh xa thế nào?", "Vẫn bảo hành 24 tháng như ở Hải Phòng. Lỗi phụ kiện thường được xử lý trong chuyến kỹ thuật gần nhất theo tuyến.")]
    body = f'''{page_hero([("Khu vực phục vụ", "/khu-vuc-phuc-vu/")], "Khu vực phục vụ", "Làm nội thất trong bán kính 300 km quanh Hải Phòng", "Xưởng đặt tại Kiến Thụy, Hải Phòng. Đội đo, đội lắp và xe chở hàng đi theo tuyến tới Hải Dương, Quảng Ninh, Thái Bình, Hưng Yên, Hà Nội và các tỉnh lân cận.", "khach-3", "Phòng khách rộng với sofa xám và ô kính dài")}
<section class="sec"><div class="wrap"><div class="head"><p class="kick">Danh sách khu vực</p><h2>Tỉnh, thành VND Home nhận làm</h2><p class="lead">Tên tỉnh ghi theo địa giới hành chính mới từ năm 2025, kèm tên cũ để anh chị dễ tìm.</p></div><div class="areas">{blocks}</div></div></section>
<section class="sec paper"><div class="wrap grid2"><div><p class="kick">Làm việc ở tỉnh xa</p><h2>Ở xa vẫn đo tận nơi, lắp đặt tận nhà</h2></div><div><ul class="checks"><li>Gửi ảnh hiện trạng hoặc bản vẽ qua Zalo để báo giá sơ bộ trước</li><li>Hẹn ngày đo theo tuyến, đo một lần đủ dữ liệu</li><li>Duyệt 3D và báo giá online qua Zalo, không cần lên xưởng</li><li>Sản xuất tại xưởng Hải Phòng, chở và lắp trong một chuyến</li><li>Chi phí vận chuyển ghi rõ trong báo giá</li></ul></div></div></section>
{faq_html(faq)}{cta()}'''
    return {"path": "/khu-vuc-phuc-vu/", "title": "Khu vực phục vụ – Nội thất bán kính 300 km quanh Hải Phòng | VND Home",
            "desc": "VND Home nhận làm nội thất MDF trong bán kính 300 km quanh Hải Phòng: Hải Dương, Quảng Ninh, Thái Bình, Hưng Yên, Hà Nội, Bắc Ninh, Ninh Bình và các tỉnh lân cận.",
            "body": body, "faq": faq, "img": "khach-3", "crumbs": [("Khu vực phục vụ", "/khu-vuc-phuc-vu/")]}

def area_page(slug, name, h1, lead, img, alt, dist, local, why, faq, title, desc):
    path = f"/{slug}/"
    body = f'''{page_hero([("Khu vực phục vụ", "/khu-vuc-phuc-vu/"), (name, path)], f"Nội thất {name}", h1, lead, img, alt)}
<section class="sec"><div class="wrap grid2"><div><h2>Xưởng ở Hải Phòng, làm tận nhà ở {name}</h2>{local}</div><div>{feats(why, one=True)}</div></div></section>
<section class="sec paper"><div class="wrap"><div class="head"><p class="kick">Quãng đường</p><h2>Từ xưởng đến {name}</h2><p class="lead">{dist}</p></div>
<div class="svc">
{card("/noi-that-chung-cu-hai-phong/", "sp:tu-bep-co-dao", "Nội thất chung cư trọn gói", "Bếp, phòng ngủ, phòng khách trong một hợp đồng.")}
{card("/tu-bep-hai-phong/", "sp:tu-bep-chu-l", "Tủ bếp MDF chống ẩm", "Chữ I, L, U, bếp đảo theo đúng căn bếp.")}
{card("/tu-quan-ao-hai-phong/", "sp:tu-ao-canh-mo-kich-tran", "Tủ quần áo", "Kịch trần, chia khoang theo đồ dùng.")}
</div></div></section>
{steps_sec(cls="")}{faq_html(faq)}{cta()}'''
    sch = [service_schema(f"Thi công nội thất gỗ MDF tại {name}", path, desc)]
    sch[0]["areaServed"] = {"@type": "AdministrativeArea", "name": name}
    return {"path": path, "title": title, "desc": desc, "body": body, "faq": faq, "img": img,
            "crumbs": [("Khu vực phục vụ", "/khu-vuc-phuc-vu/"), (name, path)], "schema": sch}

def hai_duong():
    return area_page("noi-that-hai-duong", "Hải Dương", "Nội thất Hải Dương: đóng tủ bếp, tủ áo, nội thất chung cư từ xưởng Hải Phòng",
      "Hải Dương cũ nay thuộc TP Hải Phòng. VND Home đo tận nơi, dựng 3D miễn phí và lắp đặt nội thất MDF tại Hải Dương, Chí Linh, Kinh Môn và các khu vực lân cận.",
      "khach-2", "Phòng khách sáng với sofa da và tủ thấp",
      "Từ xưởng ở Kiến Thụy đến trung tâm Hải Dương cũ khoảng 60 – 70 km, đi khoảng 1 giờ 15 phút. Lịch đo và lắp đặt được xếp theo tuyến trong tuần.",
      """<p>Từ năm 2025, tỉnh Hải Dương được hợp nhất vào thành phố Hải Phòng. Với VND Home, Hải Dương là khu vực phục vụ thường xuyên như nội thành: cùng quy trình, cùng bảng giá, cùng chế độ bảo hành.</p>
<p>Anh chị ở các khu đô thị, chung cư mới hay nhà phố tại Hải Dương có thể gửi ảnh hiện trạng qua Zalo để được tư vấn sơ bộ, rồi hẹn ngày thợ đến đo.</p>
<ul class="checks"><li>Hải Dương, Chí Linh, Kinh Môn</li><li>Cẩm Giàng, Gia Lộc, Bình Giang, Thanh Miện, Ninh Giang, Tứ Kỳ</li></ul>""",
      [("ruler","Đo tận nơi","Thợ đo đến tận nhà, đo một lần đủ dữ liệu."),("cube","3D miễn phí","Duyệt 3D và báo giá qua Zalo."),("truck","Chở thẳng từ xưởng","Không qua kho trung gian.")],
      [("VND Home có làm nội thất ở Hải Dương không?", "Có. Hải Dương cũ nay thuộc TP Hải Phòng và nằm trong khu vực phục vụ thường xuyên của xưởng."),
       ("Giá ở Hải Dương có khác Hải Phòng không?", "Đơn giá sản phẩm như nhau. Chi phí vận chuyển, nếu có, ghi riêng trong báo giá trước khi ký."),
       ("Bao lâu thì lắp xong?", "Tùy khối lượng; căn hộ 2 phòng ngủ dự kiến 7 – 15 ngày làm việc từ khi chốt thiết kế và đặt cọc.")],
      "Nội thất Hải Dương – Đóng tủ bếp, tủ áo MDF từ xưởng Hải Phòng | VND Home",
      "Làm nội thất tại Hải Dương (nay thuộc TP Hải Phòng): tủ bếp, tủ quần áo, nội thất chung cư MDF. Đo tận nơi, 3D miễn phí, sản xuất tại xưởng Hải Phòng. Gọi 0785 552 222.")

def quang_ninh():
    return area_page("noi-that-quang-ninh", "Quảng Ninh", "Nội thất Quảng Ninh: tủ bếp, tủ áo, chung cư Hạ Long từ xưởng Hải Phòng",
      "VND Home nhận làm nội thất gỗ MDF tại Hạ Long, Uông Bí, Quảng Yên, Đông Triều, Cẩm Phả. Khí hậu ven biển ẩm, nên chú trọng MDF chống ẩm và dán cạnh kín.",
      "khach-1", "Phòng khách mở ra hiên với vách gỗ",
      "Từ xưởng ở Kiến Thụy đến Hạ Long khoảng 75 – 85 km, đi khoảng 1 giờ 15 phút qua cao tốc; Uông Bí, Quảng Yên gần hơn. Vân Đồn, Móng Cái đi theo lịch tuyến.",
      """<p>Quảng Ninh có nhiều chung cư, căn hộ ven biển và nhà phố ở Hạ Long, Cẩm Phả. Không khí mặn và ẩm làm ván, phụ kiện kém chất lượng nhanh xuống cấp, nên khi làm nội thất ở đây VND Home ưu tiên:</p>
<ul class="checks"><li>MDF chống ẩm lõi xanh cho tủ bếp, tủ lavabo và cả tủ áo sát tường ngoài</li><li>Dán cạnh kín bốn mặt, chân nhựa cách sàn</li><li>Bản lề, ray mạ chống gỉ</li></ul>
<p>Căn hộ cho thuê, homestay ở Hạ Long cũng là loại công trình phù hợp: cần đồ bền, dễ lau chùi, làm đồng loạt nhiều phòng cùng mẫu.</p>""",
      [("leaf","Chống ẩm ven biển","Ưu tiên MDF lõi xanh, dán cạnh kín."),("cube","3D và báo giá online","Duyệt qua Zalo, không cần lên xưởng."),("truck","Đi theo tuyến","Đo và lắp ghép lịch để giảm chi phí đi lại.")],
      [("VND Home có làm nội thất ở Hạ Long không?", "Có. Hạ Long, Uông Bí, Quảng Yên, Đông Triều, Cẩm Phả nằm trong khu vực phục vụ; Vân Đồn, Móng Cái theo lịch tuyến."),
       ("Có làm nội thất căn hộ cho thuê, homestay không?", "Có. Làm đồng loạt nhiều phòng cùng mẫu giúp giảm giá thành và dễ thay thế sau này."),
       ("Chi phí vận chuyển ra Quảng Ninh?", "Ghi thành dòng riêng trong báo giá, tùy quãng đường và khối lượng hàng.")],
      "Nội thất Quảng Ninh, Hạ Long – Tủ bếp, tủ áo MDF chống ẩm | VND Home",
      "Làm nội thất gỗ MDF chống ẩm tại Quảng Ninh: Hạ Long, Uông Bí, Quảng Yên, Cẩm Phả. Tủ bếp, tủ áo, chung cư, homestay. Đo tận nơi, 3D miễn phí. Gọi 0785 552 222.")

def thai_binh():
    return area_page("noi-that-thai-binh-hung-yen", "Thái Bình, Hưng Yên", "Nội thất Thái Bình, Hưng Yên: đặt thẳng từ xưởng MDF Hải Phòng",
      "Xưởng VND Home ở Kiến Thụy, Hải Phòng, cách Thái Bình cũ (nay thuộc tỉnh Hưng Yên) khoảng 1 giờ đi xe. Đo tận nơi, 3D miễn phí, lắp đặt tủ bếp, tủ áo, nội thất nhà phố và chung cư.",
      "ngu-5", "Phòng ngủ với đầu giường bọc nệm và tủ đầu giường",
      "Từ xưởng ở Kiến Thụy qua cầu sang Thái Thụy, Quỳnh Phụ khoảng 40 – 50 km; đến trung tâm Thái Bình khoảng 60 – 70 km. Khu vực Hưng Yên cũ, Văn Lâm, Mỹ Hào khoảng 90 – 110 km.",
      """<p>Từ năm 2025, Thái Bình và Hưng Yên hợp nhất thành tỉnh Hưng Yên. Với VND Home, đây là khu vực gần: từ xưởng ở Kiến Thụy chỉ khoảng 1 giờ đi xe, nên đo, lắp và bảo hành đều nhanh.</p>
<p>Nhà phố, nhà nhiều tầng ở Thái Bình, Hưng Yên thường cần tủ bếp, tủ áo, tủ giày, phòng thờ đơn giản và nội thất phòng ngủ cho từng tầng; VND Home làm theo đúng số đo từng tầng, chia module để đưa lên cầu thang hẹp.</p>
<ul class="checks"><li>Thái Bình, Quỳnh Phụ, Thái Thụy, Kiến Xương, Tiền Hải, Đông Hưng, Vũ Thư</li><li>Hưng Yên, Văn Lâm, Mỹ Hào, Văn Giang, Yên Mỹ, Khoái Châu</li></ul>""",
      [("pin","Gần xưởng","Khu Thái Bình cũ khoảng 1 giờ đi xe từ xưởng."),("ruler","Đo từng tầng","Nhà phố nhiều tầng đo đủ một lần."),("shield","Bảo hành nhanh","Kỹ thuật tới nhanh khi cần.")],
      [("VND Home có làm nội thất ở Thái Bình không?", "Có. Thái Bình cũ (nay thuộc tỉnh Hưng Yên) cách xưởng ở Kiến Thụy khoảng 1 giờ đi xe, là khu vực phục vụ thường xuyên."),
       ("Có làm ở Hưng Yên, Văn Giang, Mỹ Hào không?", "Có, trong bán kính phục vụ 300 km của xưởng."),
       ("Nhà phố nhiều tầng có làm trọn gói được không?", "Được. Đo từng tầng, thiết kế 3D cả nhà, báo giá tách theo tầng để chủ nhà làm dần nếu cần.")],
      "Nội thất Thái Bình, Hưng Yên – Đóng tủ bếp, tủ áo MDF giá xưởng | VND Home",
      "Làm nội thất gỗ MDF tại Thái Bình, Hưng Yên: tủ bếp, tủ quần áo, nhà phố, chung cư. Xưởng Hải Phòng cách khoảng 1 giờ, đo tận nơi, 3D miễn phí. Gọi 0785 552 222.")

def ha_noi():
    return area_page("noi-that-ha-noi", "Hà Nội", "Nội thất Hà Nội giá xưởng: đặt làm từ xưởng MDF Hải Phòng",
      "Chủ nhà ở Hà Nội có thể đặt nội thất trực tiếp từ xưởng VND Home ở Hải Phòng: đo tận nơi, duyệt 3D và báo giá qua Zalo, sản xuất bằng máy CNC và chở lên lắp trong một chuyến.",
      "khach-4", "Phòng khách sáng màu với gương mây tre",
      "Từ xưởng đến Hà Nội khoảng 110 – 120 km, đi khoảng 2 giờ theo cao tốc Hà Nội – Hải Phòng. Đo và lắp đặt đi theo lịch hẹn trước.",
      """<p>Ở Hà Nội có rất nhiều đơn vị nội thất, nhưng phần lớn nhận đơn rồi đặt xưởng gia công. Đặt thẳng tại xưởng giúp chủ nhà biết rõ ai sản xuất, dùng ván gì và trả đúng chi phí sản xuất, không qua nhiều lớp trung gian.</p>
<p>Phù hợp nhất với Hà Nội là các đơn nội thất chung cư trọn gói hoặc nhiều hạng mục cùng lúc, để chuyến đo và chuyến lắp được dùng hiệu quả.</p>
<ul class="checks"><li>Gửi mặt bằng căn hộ qua Zalo để báo giá sơ bộ</li><li>Hẹn ngày đo, duyệt 3D và báo giá online</li><li>Sản xuất tại Hải Phòng, chở và lắp trong một chuyến</li></ul>""",
      [("cnc","Đặt thẳng tại xưởng","Biết rõ ai sản xuất, dùng ván gì."),("doc","Báo giá bóc tách","Ghi từng tấm ván, phụ kiện, công thợ, vận chuyển."),("truck","Một chuyến lắp","Sản xuất xong toàn bộ rồi mới chở lên.")],
      [("Xưởng ở Hải Phòng có làm nội thất ở Hà Nội không?", "Có, Hà Nội nằm trong bán kính phục vụ 300 km. Phù hợp nhất với đơn chung cư trọn gói hoặc nhiều hạng mục."),
       ("Chi phí vận chuyển lên Hà Nội tính thế nào?", "Ghi thành dòng riêng trong báo giá trước khi ký, tùy khối lượng hàng."),
       ("Bảo hành ở Hà Nội thế nào?", "Bảo hành 24 tháng như ở Hải Phòng; lỗi phụ kiện được xử lý theo lịch kỹ thuật tuyến Hà Nội.")],
      "Nội thất Hà Nội giá xưởng – Đặt nội thất MDF từ xưởng Hải Phòng | VND Home",
      "Đặt nội thất chung cư, tủ bếp, tủ áo gỗ MDF tại Hà Nội trực tiếp từ xưởng VND Home Hải Phòng. Đo tận nơi, 3D và báo giá qua Zalo, giá tận xưởng. Gọi 0785 552 222.")

ALL = [xuong, quy_trinh, khu_vuc, hai_duong, quang_ninh, thai_binh, ha_noi]
