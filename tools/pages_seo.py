# -*- coding: utf-8 -*-
# Trang theo kế hoạch SEO 19/12/2026: bàn thờ, nội thất trọn gói cả nhà, gia công cho nhà thầu
from vnd import *
from pages_main import svc_page, feats
from pages_svc import REL_ALL, rel, MAT_TABLE
from pages_more import xuong_gallery

REL_ALL.update({
 "bt": ("/ban-tho-go-mdf-hai-phong/", "Bàn thờ gỗ MDF", "Bàn thờ treo tường, bàn thờ đứng, tủ thờ"),
 "trg": ("/noi-that-tron-goi-hai-phong/", "Nội thất trọn gói cả nhà", "Một xưởng làm đủ đồ gỗ cho cả căn"),
 "nt": ("/gia-cong-noi-that-cho-nha-thau/", "Gia công cho nhà thầu", "Thầu phụ đồ gỗ theo hồ sơ công trình"),
 "sf": ("/sofa-hai-phong/", "Sofa đồng bộ phòng khách", "Mọi mẫu sofa, thiết kế cùng nội thất cả nhà"),
})

def _table(kick, cap, head, rows, note="", cls=""):
    return (f'<section class="sec {cls}"><div class="wrap"><div class="head"><p class="kick">{kick}</p><h2>{cap}</h2></div>'
            f'<div class="tw"><table class="tbl"><thead><tr>{"".join(f"<th>{h}</th>" for h in head)}</tr></thead><tbody>'
            + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
            + f'</tbody></table></div>{note}</div></section>')

def ban_tho():
    path = "/ban-tho-go-mdf-hai-phong/"
    faq = [("Bàn thờ treo tường kích thước bao nhiêu là chuẩn?", "Kích thước bàn thờ treo được nhiều gia đình chọn là sâu 48 cm, rộng 69 cm hoặc 81 cm. Bàn thờ đứng, tủ thờ thường sâu 61 cm, rộng 107 cm, 127 cm hoặc 153 cm. Xưởng đóng theo đúng số đo gia chủ chọn, kể cả khi gia đình xem thước Lỗ Ban riêng."),
           ("Bàn thờ gỗ MDF có bền và có nên dùng không?", "MDF phủ Melamine hoặc Laminate vân gỗ, ván dày, có khung và bát treo chịu lực đủ cho bát hương, đồ thờ thông thường. Ưu điểm là phẳng, không cong vênh, không mối mọt như gỗ tự nhiên rẻ tiền, và cùng màu với nội thất cả nhà. Khu thắp hương nên có tấm chống nóng phía trên."),
           ("Giá bàn thờ gỗ MDF bao nhiêu?", "Bàn thờ báo giá theo bóc tách sau khi đo: kiểu treo hay đứng, kích thước, số tầng, hộc kéo, cánh tủ, đèn, vách ốp sau lưng. Gửi ảnh vị trí và kích thước qua Zalo 0785 552 222 để được báo giá sơ bộ."),
           ("Chung cư nên đặt bàn thờ ở đâu?", "Thường đặt ở vị trí trang nghiêm, tựa vào tường chắc, không đối diện cửa nhà vệ sinh, phía trên không phải lối đi hay nhà vệ sinh tầng trên. Hướng đặt cụ thể gia chủ nên hỏi thêm người có chuyên môn phong thủy; xưởng làm theo vị trí gia đình đã chọn."),
           ("Treo bàn thờ lên tường có chắc không?", "Bàn thờ treo được bắt vào tường gạch hoặc bê tông bằng bát thép và vít nở, đợt dày. Với tường thạch cao, xưởng tư vấn chuyển sang kiểu tủ thờ đứng hoặc gia cố khung trước khi treo."),
           ("Có làm bàn thờ Thần Tài, ông Địa không?", "Có, làm kệ thờ Thần Tài, ông Địa đặt sát đất cho cửa hàng và nhà ở, theo kích thước vị trí đặt.")]
    intro = """<p>Nhà chung cư, nhà ống ở Hải Phòng ít khi có phòng thờ riêng. Gia đình vẫn muốn bàn thờ trang nghiêm, chắc chắn, đúng kích thước mình chọn và có chỗ cất đồ lễ, mà bàn thờ bán sẵn thường không vừa vị trí, khác màu với đồ trong nhà.</p>
<p>VND Home đóng <strong>bàn thờ gỗ MDF theo yêu cầu</strong>: bàn thờ treo tường cho chung cư, bàn thờ đứng và tủ thờ có hộc kéo, bàn thờ hai tầng, vách ốp sau bàn thờ, đèn hắt nhẹ và tấm chống nóng khu thắp hương. Cắt CNC tại xưởng Kiến Thụy nên kích thước đúng từng li.</p>
<ul class="checks"><li>Bàn thờ treo tường chung cư</li><li>Bàn thờ đứng, tủ thờ có hộc kéo, cánh mở</li><li>Bàn thờ hai tầng (Phật và gia tiên)</li><li>Vách ốp sau bàn thờ, tấm chống nóng</li><li>Kệ thờ Thần Tài, ông Địa</li></ul>
<p>Xem thêm <a href="/kien-thuc/kich-thuoc-ban-tho-treo-tuong/">kích thước bàn thờ treo tường</a>, <a href="/kien-thuc/mau-ban-tho-chung-cu/">mẫu bàn thờ chung cư</a>. Cần làm cả không gian thờ ở tầng tum nhà phố? Xem <a href="/phong-tho-go-mdf-hai-phong/">phòng thờ, tủ thờ gỗ MDF</a>.</p>"""
    pts = [("ruler", "Đúng số đo gia chủ chọn", "Rộng, sâu, cao theo thước gia đình xem."),
           ("shield", "Treo chắc, đứng vững", "Ván dày, bát thép, vít nở vào tường gạch."),
           ("leaf", "Vân gỗ trang nghiêm", "Melamine, Laminate vân gỗ, cùng màu đồ nhà."),
           ("cnc", "Cắt CNC tại xưởng", "Mép thẳng, lỗ khoan sẵn, lắp gọn trong ngày.")]
    rows = [["Bàn thờ treo tường", "Chung cư, phòng khách nhỏ", "Phổ biến sâu 48 cm, rộng 69 hoặc 81 cm"],
            ["Bàn thờ đứng, tủ thờ", "Nhà phố, phòng thờ riêng, chung cư rộng", "Phổ biến sâu 61 cm, rộng 107, 127 hoặc 153 cm"],
            ["Bàn thờ hai tầng", "Thờ Phật ở trên, gia tiên ở dưới", "Theo chiều cao trần và vị trí đặt"],
            ["Kệ thờ Thần Tài, ông Địa", "Cửa hàng, nhà ở kinh doanh", "Theo góc đặt sát đất"]]
    extra = _table("Các kiểu bàn thờ", "Kiểu bàn thờ và kích thước hay dùng", ["Kiểu", "Hợp với", "Kích thước"], rows,
                   '<p class="small mut" style="margin-top:14px">Kích thước trên là số đo nhiều gia đình hay chọn, để anh chị tham khảo. Xưởng đóng theo số đo gia chủ quyết định.</p>')
    return svc_page(path, "Bàn thờ gỗ MDF", "Bàn thờ Hải Phòng",
        "Bàn thờ treo tường, bàn thờ đứng, tủ thờ gỗ MDF tại Hải Phòng",
        "Đóng bàn thờ theo đúng kích thước gia chủ chọn: treo tường cho chung cư, bàn thờ đứng và tủ thờ có hộc kéo cho nhà phố. Đo tận nơi, 3D miễn phí, cắt CNC tại xưởng.",
        "khach-4", "Phòng khách ấm với gỗ sáng màu", "Bàn thờ trang nghiêm, vừa khít vị trí", intro, pts, None, faq,
        "Bàn thờ gỗ MDF Hải Phòng – Bàn thờ treo tường, bàn thờ đứng, tủ thờ | VND Home",
        "Đóng bàn thờ gỗ MDF tại Hải Phòng: bàn thờ treo tường chung cư, bàn thờ đứng, tủ thờ có hộc kéo, đúng kích thước gia chủ chọn. Đo tận nơi, 3D miễn phí. Gọi 0785 552 222.",
        "Đóng bàn thờ gỗ MDF theo yêu cầu", extra=extra, related=rel("pt", "kt", "cc", "np", "bg"))

def tron_goi():
    path = "/noi-that-tron-goi-hai-phong/"
    faq = [("Làm nội thất trọn gói cả nhà gồm những gì?", "Gồm toàn bộ đồ gỗ đóng theo kích thước: tủ bếp, tủ quần áo, giường, bàn trang điểm, kệ tivi và vách ốp, tủ giày, bàn thờ, bàn làm việc, tủ lavabo. Anh chị chọn hạng mục nào thì báo giá hạng mục đó, không bắt buộc làm hết."),
           ("Làm nội thất trọn gói hết bao nhiêu tiền?", "Chi phí tính theo từng hạng mục sau khi đo và chốt 3D, nên mỗi nhà một khác. Giá tham khảo từng món có ở bảng giá nội thất; ví dụ cách tính cho căn hộ 2 phòng ngủ có trong bài chi phí nội thất chung cư 2 phòng ngủ."),
           ("Làm trọn gói mất bao lâu?", "Căn hộ 2 phòng ngủ dự kiến khoảng 7 – 15 ngày làm việc từ khi chốt thiết kế và đặt cọc. Nhà phố nhiều tầng tùy khối lượng; tiến độ ghi cụ thể trong hợp đồng."),
           ("Đặt trọn gói một xưởng có lợi gì hơn mua lẻ?", "Một lần đo, một bản 3D cho cả nhà nên màu ván, tay nắm, chiều cao đồng bộ; một hợp đồng, một đầu mối bảo hành; xưởng xếp tấm cắt chung cho cả nhà nên ít hao hụt ván."),
           ("Thanh toán trọn gói thế nào?", "50% khi ký hợp đồng, 40% khi giao hàng, 10% sau nghiệm thu. Bảo hành 24 tháng kết cấu và phụ kiện.")]
    intro = """<p>Nhận nhà mới hay xây xong nhà, chủ nhà phải lo cùng lúc tủ bếp, tủ áo, giường, kệ tivi, bàn thờ... Đặt mỗi món một nơi thì lệch màu, lệch kích thước, nhiều đầu mối, hỏng một món không biết gọi ai.</p>
<p>VND Home là <strong>xưởng sản xuất nhận làm full nội thất gỗ MDF cho cả căn nhà</strong>: đo một lần, dựng 3D cả nhà miễn phí, báo giá bóc tách từng hạng mục, cắt CNC tại xưởng Kiến Thụy rồi lắp đặt trọn gói. Chung cư, nhà ống, nhà liền kề, biệt thự, nhà cho thuê đều làm được.</p>
<ul class="checks"><li>Phòng khách: kệ tivi, vách tivi, tủ giày, bàn thờ, sofa đồng bộ</li><li>Bếp: tủ bếp trên dưới, đảo bếp, tủ kho</li><li>Phòng ngủ: tủ áo kịch trần, giường, bàn phấn, bàn học</li><li>Nhà tắm, giặt: tủ lavabo, tủ máy giặt chống ẩm</li></ul>"""
    pts = [("ruler", "Đo một lần cho cả nhà", "Một bản 3D, mọi món ăn khớp với nhau."),
           ("doc", "Báo giá bóc tách", "Từng hạng mục, từng tấm ván, biết trước chi phí."),
           ("cnc", "Làm thẳng từ xưởng", "Không qua trung gian, cắt CNC tại Kiến Thụy."),
           ("shield", "Một đầu mối bảo hành", "24 tháng kết cấu và phụ kiện.")]
    rows = [["Chung cư 1 – 2 phòng ngủ", "Tủ bếp, 1 – 2 tủ áo, 1 – 2 giường, kệ tivi hoặc vách tivi, tủ giày, bàn phấn, bàn thờ treo", '<a href="/noi-that-chung-cu-hai-phong/">Nội thất chung cư</a>'],
            ["Chung cư 3 phòng ngủ", "Như trên, thêm phòng ngủ con, bàn học, tủ sách", '<a href="/noi-that-chung-cu-hai-phong/">Nội thất chung cư</a>'],
            ["Nhà ống, nhà liền kề", "Tủ bếp, tủ giày, tủ gầm cầu thang, tủ áo và giường từng tầng, phòng thờ tầng tum", '<a href="/noi-that-nha-pho-hai-phong/">Nội thất nhà phố</a>'],
            ["Nhà cho thuê, homestay", "Nhiều phòng cùng mẫu: giường, tủ áo, kệ tivi, bếp nhỏ", '<a href="/noi-that-homestay-ha-long/">Nội thất cho thuê</a>']]
    extra = _table("Trọn gói theo loại nhà", "Mỗi loại nhà thường làm những món gì", ["Loại nhà", "Hạng mục thường làm", "Xem chi tiết"], rows,
                   '<p style="margin-top:16px">Xem giá tham khảo ở <a href="/bang-gia-noi-that/">bảng giá nội thất</a> và ví dụ <a href="/kien-thuc/chi-phi-noi-that-chung-cu-2-phong-ngu/">chi phí nội thất chung cư 2 phòng ngủ</a>.</p>', cls="paper")
    return svc_page(path, "Nội thất trọn gói", "Nội thất trọn gói Hải Phòng",
        "Làm nội thất trọn gói cả nhà tại Hải Phòng, thẳng từ xưởng MDF",
        "Một xưởng làm đủ đồ gỗ cho cả căn: tủ bếp, tủ áo, giường, bàn phấn, bàn thờ, vách tivi. Đo một lần, 3D miễn phí, báo giá bóc tách, lắp đặt trọn gói.",
        "khach-1", "Phòng khách căn hộ với vách gỗ và tủ kệ thấp", "Cả nhà một xưởng, một bản 3D, một hợp đồng", intro, pts, MAT_TABLE, faq,
        "Nội thất trọn gói Hải Phòng – Full nội thất gỗ MDF cả nhà từ xưởng | VND Home",
        "Làm nội thất trọn gói cả nhà tại Hải Phòng: tủ bếp, tủ áo, giường, bàn phấn, bàn thờ, vách tivi gỗ MDF. Đo một lần, 3D miễn phí, báo giá bóc tách. Gọi 0785 552 222.",
        "Thiết kế, thi công nội thất trọn gói", extra=extra, related=rel("cc", "np", "tb", "ta", "bt", "sf", "bg"))

def nha_thau():
    path = "/gia-cong-noi-that-cho-nha-thau/"
    faq = [("Xưởng có nhận thầu phụ phần đồ gỗ nội thất cho nhà thầu không?", "Có. VND Home nhận gia công và lắp đặt đồ gỗ nội thất MDF theo hồ sơ công trình cho nhà thầu xây dựng, công ty xây nhà trọn gói, chủ đầu tư nhiều căn."),
           ("Đơn giá gia công nội thất tính thế nào?", "Tính theo bóc tách từ hồ sơ: số tấm ván theo loại và bề mặt, mét dán cạnh, phụ kiện, công lắp và vận chuyển. Đơn giá theo mét dài (tủ bếp, kệ tivi) hoặc theo m² mặt đứng (tủ áo) có thể quy đổi để nhà thầu dễ so sánh."),
           ("Có xuất hóa đơn VAT không?", f"Có. VND Home là thương hiệu của {LEGAL}, mã số doanh nghiệp {MST}, ký hợp đồng và xuất hóa đơn cho doanh nghiệp."),
           ("Công trình nhiều căn cùng mẫu làm thế nào?", "Bóc tách một lần, xếp tấm tối ưu trên máy CNC và sản xuất hàng loạt, nên giá mỗi căn hợp lý hơn và các căn giống hệt nhau. Tiến độ từng đợt ghi trong hợp đồng theo lịch công trình."),
           ("Thanh toán và bảo hành với nhà thầu thế nào?", "Thỏa thuận theo từng hợp đồng: tạm ứng, thanh toán theo đợt nghiệm thu. Bảo hành 24 tháng kết cấu và phụ kiện.")]
    body = f'''{page_hero([("Gia công cho nhà thầu", path)], "Dành cho nhà thầu, công ty xây dựng", "Xưởng gia công nội thất gỗ MDF cho nhà thầu, công ty xây dựng tại Hải Phòng", "Anh chị lo phần xây, VND Home làm phần đồ gỗ: bóc tách từ hồ sơ, cắt CNC, dán cạnh, lắp đặt đúng lịch công trình, có hợp đồng và hóa đơn VAT.", "xuong-dan-canh", "Khu dán cạnh và ván MDF đã cắt tại xưởng VND Home")}
<section class="sec"><div class="wrap grid2"><div><p class="kick">Vì sao nhà thầu cần xưởng riêng</p><h2>Phần đồ gỗ hay làm chậm cả công trình</h2>
<p class="lead">Nhà xây xong nhưng tủ bếp, tủ áo chưa về thì chưa bàn giao được. Thuê thợ lẻ thì khó kiểm soát chất lượng và tiến độ, mỗi căn một kiểu.</p>
<ul class="checks"><li>Một xưởng nhận cả phần đồ gỗ của công trình</li><li>Bóc tách từ hồ sơ, báo giá theo hạng mục, dễ đưa vào dự toán</li><li>Nhiều căn cùng mẫu cắt CNC hàng loạt, căn nào cũng giống nhau</li><li>Tiến độ từng đợt ghi trong hợp đồng theo lịch công trình</li></ul></div>
<div>{feats([("doc","Hợp đồng, hóa đơn VAT","Ký với {LEGAL}, MST {MST}."),("cnc","CNC 4 đầu","Bàn 2500 × 1300 mm, cắt trọn khổ ván 1220 × 2440 mm."),("ruler","Đo kiểm hiện trạng","Đối chiếu hồ sơ với công trình trước khi cắt."),("truck","Trong bán kính 300 km","Hải Phòng, Quảng Ninh, Hưng Yên, Hà Nội và lân cận.")], one=True)}</div></div></section>
{xuong_gallery("Năng lực xưởng", "Xưởng tự cắt, dán cạnh và lắp ráp", "Ảnh thật tại xưởng VND Home ở Kiến Thụy, Hải Phòng.", [("xuong-cnc", "Máy CNC cắt và khoan ván theo file bóc tách"), ("xuong-cua", "Máy cưa bàn trượt cắt tấm ván MDF"), ("xuong-lap-bep", "Lắp khung tủ bếp tại xưởng trước khi giao")], more=True, cls="")}
<section class="sec paper"><div class="wrap"><div class="head"><p class="kick">Cách làm việc</p><h2>Năm bước từ hồ sơ đến bàn giao</h2></div>
<ol class="steps" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr))">
<li><h3>Gửi hồ sơ công trình</h3><p>Bản vẽ, danh mục đồ gỗ, vật liệu yêu cầu, lịch bàn giao.</p></li>
<li><h3>Bóc tách, báo giá</h3><p>Báo giá theo từng hạng mục, quy đổi theo mét dài hoặc m² nếu cần.</p></li>
<li><h3>Đo kiểm, duyệt mẫu</h3><p>Đo lại hiện trạng, duyệt mẫu ván, màu, phụ kiện.</p></li>
<li><h3>Sản xuất theo đợt</h3><p>Cắt CNC, dán cạnh tại xưởng, giao theo tiến độ từng đợt.</p></li>
<li><h3>Lắp đặt, nghiệm thu</h3><p>Lắp theo lịch công trình, biên bản nghiệm thu, bảo hành 24 tháng.</p></li>
</ol></div></section>
<section class="sec"><div class="wrap"><div class="head"><p class="kick">Phạm vi nhận</p><h2>Xưởng làm những hạng mục nào cho công trình?</h2></div>
<div class="areas"><a href="/tu-bep-hai-phong/"><b>Tủ bếp</b><span>MDF chống ẩm, Melamine, Laminate, Acrylic</span></a><a href="/tu-quan-ao-hai-phong/"><b>Tủ quần áo, giường</b><span>Theo mẫu chung cho nhiều căn</span></a><a href="/ke-tivi-vach-op-hai-phong/"><b>Kệ tivi, vách ốp</b><span>Ốp tường, ốp trần, vách trang trí</span></a><a href="/ban-tho-go-mdf-hai-phong/"><b>Bàn thờ, tủ thờ</b><span>Treo tường, đứng, tủ có hộc kéo</span></a><a href="/noi-that-van-phong-hai-phong/"><b>Văn phòng, showroom</b><span>Bàn cụm, quầy lễ tân, kệ trưng bày</span></a><a href="/noi-that-homestay-ha-long/"><b>Căn hộ cho thuê, homestay</b><span>Nhiều phòng cùng mẫu</span></a></div>
<p style="margin-top:20px">Kiến trúc sư, nhà thiết kế: xem <a href="/hop-tac-kien-truc-su/">hợp tác gia công theo bản vẽ</a>.</p></div></section>
{faq_html(faq)}{cta("Gửi hồ sơ công trình, nhận báo giá", "Gửi bản vẽ và danh mục đồ gỗ qua Zalo 0785 552 222. Xưởng bóc tách và gửi báo giá theo từng hạng mục.")}'''
    desc = "Xưởng gia công nội thất gỗ MDF cho nhà thầu, công ty xây dựng, chủ đầu tư nhiều căn tại Hải Phòng: bóc tách từ hồ sơ, cắt CNC, lắp theo tiến độ, hóa đơn VAT. Gọi 0785 552 222."
    sch = [service_schema("Gia công nội thất gỗ MDF cho nhà thầu, công ty xây dựng", path, desc)]
    sch[0]["audience"] = {"@type": "BusinessAudience", "audienceType": "Nhà thầu xây dựng, công ty xây nhà trọn gói, chủ đầu tư"}
    return {"path": path, "title": "Xưởng gia công nội thất cho nhà thầu, công ty xây dựng Hải Phòng | VND Home",
            "desc": desc, "body": body, "faq": faq, "img": "xuong-dan-canh", "crumbs": [("Gia công cho nhà thầu", path)], "schema": sch}

def sofa():
    path = "/sofa-hai-phong/"
    faq = [("VND Home có làm sofa không?", "Có. VND Home nhận sofa kèm gói nội thất: thiết kế sofa cùng lúc với vách tivi, kệ, tủ trong bản 3D cả nhà để đồng bộ màu và kích thước, sau đó sản xuất cùng xưởng sofa đối tác. Anh chị làm việc với một đầu mối từ thiết kế đến lắp đặt."),
           ("Nhận những mẫu sofa nào?", "Nhận mọi mẫu: sofa văng, sofa góc chữ L, sofa chữ U, sofa đơn, sofa giường, sofa khung gỗ, bọc nỉ, vải, da hoặc da công nghiệp, theo kích thước phòng khách."),
           ("Có nhận đóng riêng một bộ sofa không?", "Sofa được nhận kèm gói nội thất (phòng khách hoặc cả nhà) để thiết kế đồng bộ, liền mạch với đồ gỗ. Gọi 0785 552 222 để được tư vấn trường hợp cụ thể."),
           ("Giá sofa tính thế nào?", "Báo giá theo mẫu, kích thước, chất liệu khung và vải hoặc da bọc, ghi thành dòng riêng trong báo giá gói nội thất sau khi chốt thiết kế."),
           ("Sofa góc chữ L cho chung cư nên dài bao nhiêu?", "Tùy chiều dài bức tường và khoảng cách tới kệ tivi; nên chừa lối đi phía trước sofa khoảng 60 – 90 cm. Xưởng đo phòng rồi dựng 3D để chọn kích thước vừa.")]
    intro = """<p>Phòng khách đẹp hay không phụ thuộc nhiều vào chiếc sofa. Mua sofa sẵn ở cửa hàng thường lệch màu với vách tivi, kệ, tủ giày; to quá thì chật lối đi, nhỏ quá thì trống phòng.</p>
<p>VND Home <strong>thiết kế sofa cùng lúc với nội thất gỗ cả nhà</strong>: sofa nằm trong bản 3D phòng khách, cùng tông màu với vách tivi, kệ tivi, tủ, đúng kích thước bức tường. Chốt thiết kế xong, sofa được sản xuất cùng xưởng sofa đối tác, giao và lắp cùng đợt với đồ gỗ.</p>
<ul class="checks"><li>Sofa văng, sofa góc chữ L, sofa chữ U</li><li>Sofa giường cho căn hộ nhỏ, phòng cho thuê</li><li>Sofa khung gỗ, bọc nỉ, vải, da</li><li>Mọi mẫu, theo kích thước phòng khách</li></ul>
<p>Sofa nhận kèm gói nội thất. Xem <a href="/noi-that-tron-goi-hai-phong/">nội thất trọn gói cả nhà</a> và <a href="/ke-tivi-vach-op-hai-phong/">kệ tivi, vách ốp</a>.</p>"""
    pts = [("cube", "Đồng bộ trong bản 3D", "Sofa, vách tivi, kệ cùng một phương án."),
           ("ruler", "Đúng kích thước phòng", "Đo tường, lối đi rồi mới chọn cỡ sofa."),
           ("doc", "Một báo giá, một đầu mối", "Sofa là một dòng trong báo giá gói nội thất."),
           ("truck", "Giao cùng đợt", "Lắp đồ gỗ và đặt sofa trong cùng lịch.")]
    rows = [["Sofa văng (thẳng)", "Phòng khách hẹp, căn studio", "Dài theo bức tường, thường 1,8 – 2,4 m"],
            ["Sofa góc chữ L", "Chung cư 2 – 3 phòng ngủ, phòng khách có góc", "Theo hai cạnh tường, chừa lối đi phía trước"],
            ["Sofa chữ U", "Phòng khách rộng, nhà phố, biệt thự", "Cần phòng rộng, nhiều chỗ ngồi"],
            ["Sofa giường", "Căn hộ nhỏ, phòng cho thuê, phòng làm việc", "Mở ra thành giường khi có khách"]]
    extra = _table("Các kiểu sofa", "Kiểu sofa và phòng hợp với từng kiểu", ["Kiểu", "Hợp với", "Kích thước"], rows,
                   '<p class="small mut" style="margin-top:14px">Kích thước để tham khảo; cỡ chính xác chốt theo bản 3D phòng khách nhà anh chị.</p>')
    return svc_page(path, "Sofa", "Sofa Hải Phòng",
        "Sofa đồng bộ phòng khách tại Hải Phòng, thiết kế cùng nội thất gỗ",
        "Nhận mọi mẫu sofa: văng, góc chữ L, chữ U, sofa giường, bọc nỉ hoặc da. Thiết kế cùng vách tivi, kệ, tủ trong một bản 3D, giao cùng đợt với đồ gỗ.",
        "khach-3", "Phòng khách rộng với sofa xám", "Sofa ăn khớp với cả phòng khách", intro, pts, None, faq,
        "Sofa Hải Phòng – Sofa góc chữ L, sofa văng đồng bộ nội thất | VND Home",
        "Sofa đồng bộ phòng khách tại Hải Phòng: nhận mọi mẫu sofa văng, góc chữ L, chữ U, sofa giường, bọc nỉ hoặc da, thiết kế cùng nội thất gỗ trong bản 3D. Gọi 0785 552 222.",
        "Thiết kế sofa đồng bộ nội thất", extra=extra, related=rel("trg", "kt", "cc", "np"))

ALL = [tron_goi, ban_tho, nha_thau, sofa]
