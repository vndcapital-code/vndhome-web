# -*- coding: utf-8 -*-
from vnd import *
from pages_main import svc_page, feats, offer, price_html, steps_sec, card

REL_ALL = {
 "cc": ("/noi-that-chung-cu-hai-phong/", "Nội thất chung cư trọn gói", "Một đầu mối cho cả căn hộ"),
 "np": ("/noi-that-nha-pho-hai-phong/", "Nội thất nhà phố", "Nhà ống, liền kề nhiều tầng"),
 "tb": ("/tu-bep-hai-phong/", "Tủ bếp MDF chống ẩm", "Chữ I, L, U, bếp đảo"),
 "ta": ("/tu-quan-ao-hai-phong/", "Tủ quần áo", "Kịch trần, cánh mở, cánh lùa"),
 "gn": ("/giuong-ngu-hai-phong/", "Giường ngủ", "Đầu giường ốp, ngăn kéo gầm"),
 "kt": ("/ke-tivi-vach-op-hai-phong/", "Kệ tivi, vách ốp", "Đồng bộ phòng khách"),
 "bg": ("/bang-gia-noi-that/", "Bảng giá nội thất", "Giá tham khảo và cách tính"),
}
def rel(*k):
    return [REL_ALL[x] for x in k]

MAT_TABLE = (["Vật liệu", "Đặc điểm", "Nên dùng cho"], [
    ["MDF chống ẩm lõi xanh + Melamine", "Chịu ẩm tốt, bề mặt chống trầy, nhiều màu đơn sắc và vân gỗ", "Tủ bếp dưới, tủ lavabo, phòng hướng ẩm"],
    ["MDF + Laminate", "Bề mặt cứng, chịu nhiệt và va đập tốt hơn Melamine", "Cánh tủ bếp, mặt bàn, chỗ dùng nhiều"],
    ["MDF + Acrylic bóng gương", "Bóng sâu, dễ lau chùi, sang trọng", "Cánh tủ bếp hiện đại, căn hộ cao cấp"],
    ["MDF thường + Melamine", "Giá tốt, bề mặt đẹp, đủ bền ở khu vực khô", "Tủ áo, giường, kệ tivi phòng khô ráo"],
], "Chọn đúng loại ván cho từng vị trí")

def chung_cu():
    faq = [("Làm nội thất chung cư trọn gói gồm những gì?", "Thường gồm tủ bếp trên và dưới, tủ quần áo, giường, kệ tivi, vách ốp, tủ giày, bàn làm việc hoặc bàn trang điểm, tủ lavabo. Anh chị chọn hạng mục nào thì báo giá hạng mục đó."),
           ("Căn hộ 2 phòng ngủ làm nội thất mất bao lâu?", "Dự kiến 7 – 15 ngày làm việc kể từ khi chốt thiết kế và đặt cọc, tùy khối lượng. Lịch cụ thể ghi trong hợp đồng."),
           ("Khi nào nên gọi thợ đo?", "Sau khi căn hộ đã xong trần, sơn bả và ốp lát, vị trí điện nước đã cố định. Đo sớm hơn thì số đo dễ sai khi hoàn thiện thô thay đổi."),
           ("Có làm ở chung cư ngoài Hải Phòng không?", "Có, trong bán kính khoảng 300 km: Quảng Ninh, Hà Nội, Hưng Yên, Bắc Ninh, Ninh Bình và các tỉnh lân cận. Lịch đo và lắp đi theo tuyến."),
           ("Chung cư không cho thi công ồn thì sao?", "Ván được cắt, khoan, dán cạnh sẵn tại xưởng bằng máy CNC, tại công trình chủ yếu là lắp ráp nên ít bụi, ít ồn, đúng giờ thi công của tòa nhà.")]
    intro = """<p>Làm nội thất chung cư ở Hải Phòng, khó nhất là mỗi căn một số đo: tường lệch, cột, dầm, hộp kỹ thuật, ống nước đều khác nhau. Mua đồ sẵn thì hở, không vừa; thuê nhiều bên thì màu lệch nhau và khó quy trách nhiệm.</p>
<p>VND Home nhận <strong>nội thất chung cư trọn gói</strong> bằng một hợp đồng: đo cả căn, dựng 3D cả căn, báo giá theo từng hạng mục và lắp đặt đồng bộ một màu, một phong cách. Ván cắt sẵn bằng máy CNC tại xưởng nên lên công trình chỉ việc lắp, phù hợp quy định giờ thi công của các tòa chung cư.</p>
<ul class="checks"><li>Bếp: tủ dưới MDF chống ẩm, tủ trên, tủ kho, tủ lạnh âm</li><li>Phòng ngủ: tủ áo kịch trần, giường, bàn trang điểm, bàn học</li><li>Phòng khách: kệ tivi, vách ốp, tủ giày, tủ trang trí</li><li>Nhà tắm và lô gia: tủ lavabo, tủ máy giặt</li></ul>"""
    pts = [("ruler", "Đo đủ một lần", "Đo cả căn, ghi vị trí ổ điện, điều hòa, đường nước, cột, dầm để thiết kế không phải sửa."),
           ("cube", "3D cả căn hộ", "Xem màu sắc, cách bố trí của mọi phòng cùng lúc, đổi phương án trước khi sản xuất."),
           ("doc", "Một báo giá, tách từng phòng", "Dễ cân đối ngân sách: làm trước phòng nào, làm sau phòng nào."),
           ("truck", "Lắp gọn, ít ồn", "Hàng cắt sẵn tại xưởng, chở thẳng đến chân công trình.")]
    return svc_page("/noi-that-chung-cu-hai-phong/", "Nội thất chung cư", "Nội thất chung cư Hải Phòng",
        "Nội thất chung cư trọn gói tại Hải Phòng", "Một hợp đồng cho cả căn hộ: đo tận nơi, thiết kế 3D miễn phí, sản xuất bằng máy CNC tại xưởng, lắp đặt đồng bộ và bảo hành 24 tháng.",
        "bep-dao", "Bếp mở thông phòng khách, tủ gỗ sáng kịch trần", "Một đầu mối cho cả căn hộ", intro, pts, MAT_TABLE, faq,
        "Nội thất chung cư Hải Phòng trọn gói – Xưởng MDF VND Home | 3D miễn phí",
        "Thi công nội thất chung cư trọn gói tại Hải Phòng: tủ bếp, tủ áo, giường, kệ tivi bằng gỗ MDF. Đo tận nơi, 3D miễn phí, cắt CNC tại xưởng, lắp đặt nhanh, ít ồn. Gọi 0785 552 222.",
        "Thi công nội thất chung cư trọn gói",
        gallery=[("khach-2", "Phòng khách liền phòng ăn, tủ kính có đèn"), ("ngu-4", "Phòng ngủ hiện đại nội thất gỗ"), ("bep-3", "Bếp và phòng ăn căn hộ, trần đèn hắt")],
        related=rel("tb", "ta", "kt", "gn", "np", "bg"))

def nha_pho():
    faq = [("Nhà ống hẹp có làm tủ bếp chữ L được không?", "Được nếu chiều ngang bếp từ khoảng 2,2 m trở lên. Nhà quá hẹp nên làm chữ I kèm tủ cao để tăng chỗ chứa đồ. Khi đo, VND Home sẽ đề xuất phương án cụ thể."),
           ("Tầng cao, cầu thang hẹp có chở đồ lên được không?", "Đồ được sản xuất dạng tấm và module rồi lắp tại chỗ, nên vẫn đưa lên được qua cầu thang hẹp."),
           ("Có làm tủ gầm cầu thang không?", "Có. Gầm cầu thang là chỗ chứa đồ tốt cho nhà phố: tủ giày, tủ đồ, ngăn kéo kéo ra. Kích thước đo theo từng bậc."),
           ("Nhà phố tầng 1 ẩm có nên dùng MDF không?", "Nên dùng MDF chống ẩm lõi xanh, chân tủ nhựa cách sàn và dán cạnh kín cho tầng 1 và khu vực bếp, nhà tắm.")]
    intro = """<p>Nhà phố, nhà ống ở Hải Phòng thường hẹp ngang, sâu và nhiều tầng. Nội thất phải tận dụng từng góc: gầm cầu thang, hốc tường, chiếu nghỉ, tầng tum. Đồ làm sẵn hiếm khi vừa.</p>
<p>VND Home đo từng tầng, thiết kế 3D theo đúng nhà, rồi cắt CNC tại xưởng. Mỗi món được chia module nhỏ để đưa lên cầu thang hẹp và lắp tại chỗ.</p>
<ul class="checks"><li>Tủ bếp chữ I, L, tủ cao chứa đồ</li><li>Tủ giày, tủ gầm cầu thang, kệ sảnh</li><li>Tủ quần áo, giường, bàn học cho từng tầng</li><li>Vách ốp, kệ tivi phòng khách, phòng thờ đơn giản bằng MDF</li></ul>"""
    pts = [("ruler", "Tận dụng góc chết", "Gầm cầu thang, hốc tường, chiếu nghỉ thành chỗ chứa đồ."),
           ("leaf", "Chống ẩm tầng 1", "MDF chống ẩm lõi xanh, chân nhựa cách sàn cho tầng trệt."),
           ("truck", "Module nhỏ, lắp tại chỗ", "Đưa lên cầu thang hẹp dễ dàng, không phải cẩu."),
           ("doc", "Báo giá theo tầng", "Tách theo tầng, theo phòng để chủ nhà làm dần nếu cần.")]
    return svc_page("/noi-that-nha-pho-hai-phong/", "Nội thất nhà phố", "Nội thất nhà phố Hải Phòng",
        "Nội thất nhà phố, nhà ống tại Hải Phòng", "Đo từng tầng, thiết kế 3D theo đúng nhà, tận dụng gầm cầu thang và hốc tường. Sản xuất tại xưởng, chia module để lắp qua cầu thang hẹp.",
        "nha-1", "Nhà phố với cầu thang ốp gỗ và bếp sau cửa lùa", "Nội thất vừa khít nhà hẹp, nhiều tầng", intro, pts, MAT_TABLE, faq,
        "Nội thất nhà phố Hải Phòng – Nhà ống, liền kề | Xưởng MDF VND Home",
        "Làm nội thất nhà phố, nhà ống, nhà liền kề tại Hải Phòng bằng gỗ MDF: tủ bếp, tủ giày, tủ gầm cầu thang, tủ áo, giường. Đo tận nơi, 3D miễn phí. Gọi 0785 552 222.",
        "Thi công nội thất nhà phố", related=rel("cc", "tb", "ta", "kt", "bg"))

def tu_bep():
    faq = [("Tủ bếp MDF có bền không?", "Tủ bếp dùng MDF chống ẩm lõi xanh, dán cạnh kín và chân nhựa cách sàn có độ bền lâu dài trong điều kiện sử dụng bình thường. Khu chậu rửa nên dùng thêm tấm lót chống nước."),
           ("Làm tủ bếp mất bao lâu?", "Dự kiến 5 – 7 ngày làm việc từ khi chốt thiết kế đến khi lắp xong, tùy kích thước. Lắp đặt tại nhà thường 1 – 2 ngày."),
           ("Giá tủ bếp tính thế nào?", "Tính theo bóc tách thực tế từng tấm ván, bề mặt, phụ kiện (bản lề, ray, giá bát, thùng gạo) và đá mặt bếp nếu có. Báo giá chi tiết gửi miễn phí sau khi đo."),
           ("Có làm đá mặt bếp, kính ốp bếp không?", "Có. Đá, kính ốp bếp đặt theo đúng kích thước tủ và ghi thành dòng riêng trong báo giá."),
           ("Chiều cao tủ bếp dưới bao nhiêu là chuẩn?", "Mặt đá thường cao 810 – 860 mm tùy chiều cao người nấu chính; tủ dưới sâu khoảng 600 mm, tủ trên sâu 320 – 350 mm.")]
    intro = """<p>Bếp là nơi ẩm và nóng nhất trong nhà. VND Home dùng <strong>MDF chống ẩm lõi xanh</strong> cho toàn bộ tủ bếp dưới, dán cạnh kín bốn mặt và kê chân nhựa cách sàn để nước không ngấm lên ván.</p>
<p>Mỗi bộ tủ bếp được đo theo đúng vị trí bếp từ, máy hút mùi, chậu rửa, ổ điện và đường nước, rồi bóc tách thành từng tấm ván và cắt bằng máy CNC. Lỗ bản lề được khoan sẵn nên tủ lắp khít, cánh đều.</p>
<p>Trước khi ký hợp đồng anh chị nhận bản 3D và báo giá ghi rõ loại ván, độ dày, màu bề mặt, số bản lề, ray ngăn kéo, phụ kiện và đá mặt bếp. Xem thêm <a href="/kien-thuc/mau-tu-bep-chung-cu-dep/">mẫu tủ bếp chung cư</a>, <a href="/kien-thuc/tu-bep-acrylic-laminate-melamine/">tủ bếp Acrylic, Laminate hay Melamine</a>, <a href="/kien-thuc/chon-tu-bep-chu-i-chu-l-chu-u/">cách chọn tủ bếp chữ I, L, U</a> và <a href="/kien-thuc/bao-gia-tu-bep-mdf/">cách đọc báo giá tủ bếp MDF</a>.</p>"""
    pts = [("leaf", "Thân MDF chống ẩm", "Dùng cho toàn bộ tủ bếp dưới, khu chậu rửa có tấm lót."),
           ("shield", "Phụ kiện giảm chấn", "Bản lề và ray bi đóng êm, bền."),
           ("ruler", "Đo theo điện nước", "Chừa sẵn vị trí bếp, hút mùi, chậu, máy rửa bát."),
           ("clock", "Lắp 1 – 2 ngày", "Bếp căn hộ thông thường lắp xong trong 1 – 2 ngày.")]
    return svc_page("/tu-bep-hai-phong/", "Tủ bếp", "Tủ bếp Hải Phòng",
        "Tủ bếp MDF chống ẩm tại Hải Phòng", "Tủ bếp chữ I, L, U và bếp đảo, đo đúng từng centimet, dựng 3D trước khi sản xuất, cắt CNC tại xưởng.",
        "bep-4", "Tủ bếp gỗ óc chó tối màu, tủ cao liền trần", "Bền với hơi ẩm, khít từng milimet", intro, pts, MAT_TABLE, faq,
        "Tủ bếp Hải Phòng – Tủ bếp MDF chống ẩm đóng theo yêu cầu | VND Home",
        "Đóng tủ bếp MDF chống ẩm tại Hải Phòng: chữ I, L, U, bếp đảo. Đo tận nơi, 3D miễn phí, cắt CNC tại xưởng, lắp 1 – 2 ngày, bảo hành 24 tháng. Gọi 0785 552 222.",
        "Đóng tủ bếp MDF chống ẩm",
        gallery=[("bep-1", "Bếp chữ I màu kem, tủ trên kịch trần"), ("bep-2", "Bếp chữ L trắng có quầy bar"), ("bep-3", "Bếp và phòng ăn căn hộ")],
        related=rel("cc", "ta", "kt", "bg"))

def tu_ao():
    faq = [("Tủ quần áo tính giá theo m² như thế nào?", "Tính theo diện tích mặt đứng: chiều rộng × chiều cao của tủ. Ví dụ tủ rộng 2,4 m, cao 2,6 m là 6,24 m². Giá tham khảo từ 1.750.000 đ/m² mặt đứng (thân MDF chống ẩm, cánh Melamine, bản lề giảm chấn), chưa VAT."),
           ("Nên làm tủ áo kịch trần không?", "Nên, nếu trần phẳng. Tủ kịch trần không đọng bụi trên nóc, thêm ngăn để chăn màn trái mùa. Nếu có dầm, VND Home đo và cắt theo dầm."),
           ("Cánh mở hay cánh lùa tốt hơn?", "Cánh mở bền, kín, giá tốt; cánh lùa tiết kiệm lối đi trong phòng hẹp. Khi đo, xưởng sẽ tư vấn theo khoảng trống trước tủ."),
           ("Tủ áo có làm ngăn kéo, gương, đèn không?", "Có: ngăn kéo ray giảm chấn, khay phụ kiện, gương trong cánh và đèn LED cảm biến; mỗi thứ là một dòng trong báo giá.")]
    intro = """<p>Tủ quần áo là món dùng hằng ngày và chiếm cả một mảng tường, nên cần đúng kích thước phòng và đúng thói quen của người dùng: bao nhiêu ngăn treo dài, treo ngắn, ngăn kéo, chỗ để chăn màn.</p>
<p>VND Home làm <strong>tủ quần áo kịch trần</strong> theo số đo thực tế, chia khoang theo đồ của từng người. Thân tủ bằng MDF chống ẩm, cánh phủ Melamine hoặc Laminate, bản lề giảm chấn. Giá tính theo m² mặt đứng nên anh chị tự ước tính được trước.</p>
<ul class="checks"><li>Cánh mở, cánh lùa, tủ góc chữ L</li><li>Chia khoang: treo dài, treo ngắn, ngăn kéo, khay</li><li>Tủ áo kết hợp bàn trang điểm, bàn học</li></ul>
<p>Chưa biết chọn kiểu nào? Đọc <a href="/kien-thuc/tu-quan-ao-canh-lua-hay-canh-mo/">tủ quần áo cánh lùa hay cánh mở</a>.</p>"""
    pts = [("ruler", "Kịch trần, theo dầm", "Tận dụng hết chiều cao phòng, cắt theo dầm trần."),
           ("doc", "Giá theo m² mặt đứng", "Dễ tự ước tính: rộng × cao × đơn giá."),
           ("shield", "Bản lề giảm chấn", "Đóng êm, cánh không xệ theo thời gian."),
           ("cube", "Xem 3D trước", "Chọn màu cánh và cách chia khoang trên bản 3D.")]
    return svc_page("/tu-quan-ao-hai-phong/", "Tủ quần áo", "Tủ quần áo Hải Phòng",
        "Tủ quần áo gỗ MDF đóng theo yêu cầu tại Hải Phòng", "Tủ áo kịch trần, cánh mở hoặc cánh lùa, chia khoang theo đồ dùng. Giá tham khảo từ 1.750.000 đ/m² mặt đứng.",
        "tu-go", "Tủ quần áo gỗ kịch trần liền tường trong phòng ngủ", "Đúng kích thước phòng, đúng thói quen dùng", intro, pts, MAT_TABLE, faq,
        "Tủ quần áo Hải Phòng – Tủ áo MDF kịch trần giá xưởng | VND Home",
        "Đóng tủ quần áo gỗ MDF tại Hải Phòng: kịch trần, cánh mở, cánh lùa, chia khoang theo yêu cầu. Giá từ 1.750.000 đ/m² mặt đứng. 3D miễn phí. Gọi 0785 552 222.",
        "Đóng tủ quần áo gỗ MDF", offers=offer(1750000, "MTK", "m² mặt đứng"),
        gallery=[("ngu-3", "Phòng master tủ áo kính khung gỗ"), ("ngu-1", "Phòng ngủ ốp gỗ, trần đèn hắt"), ("ke-1", "Tủ gỗ âm tường có hốc đèn")],
        related=rel("gn", "cc", "kt", "bg"))

def giuong():
    faq = [("Giường gỗ MDF có chắc không?", "Giường dùng phản MDF 17 mm, khung chịu lực và chân đỡ giữa, đủ chắc cho sử dụng hằng ngày của gia đình."),
           ("Giá giường MDF bao nhiêu?", "Giá tham khảo từ 4.500.000 đ/chiếc cho giường 1m6 – 1m8 có đầu giường ốp MDF (chưa VAT). Thêm ngăn kéo, đầu giường bọc nệm, đèn thì báo giá thêm từng món."),
           ("Có làm giường có ngăn kéo dưới gầm không?", "Có, ngăn kéo ray bi giảm chấn hoặc gầm nâng thủy lực, tùy nhu cầu chứa đồ.")]
    intro = """<p>Giường làm theo yêu cầu cho phép chọn đúng kích thước đệm, chiều cao đầu giường hợp với tủ áo và vách ốp, cùng một màu ván trong phòng.</p>
<p>VND Home làm giường 1m6 – 1m8 phản MDF 17 mm, đầu giường ốp MDF hoặc bọc nệm, có thể thêm ngăn kéo dưới gầm và tab đầu giường liền khối.</p>
<ul class="checks"><li>Giường phản, giường hộp có ngăn kéo</li><li>Đầu giường ốp vách kịch trần</li><li>Tab đầu giường, giường tầng cho phòng trẻ em</li></ul>
<p>Phòng nhỏ? Xem <a href="/kien-thuc/noi-that-phong-ngu-nho-chung-cu/">cách làm nội thất phòng ngủ nhỏ chung cư</a>.</p>"""
    pts = [("shield", "Phản 17 mm", "Khung chịu lực, chân đỡ giữa."),
           ("cube", "Đồng bộ phòng ngủ", "Cùng màu với tủ áo, bàn trang điểm."),
           ("doc", "Giá từ 4,5 triệu", "Giường 1m6 – 1m8, đầu giường ốp MDF.")]
    return svc_page("/giuong-ngu-hai-phong/", "Giường ngủ", "Giường ngủ Hải Phòng",
        "Giường ngủ gỗ MDF đóng theo yêu cầu tại Hải Phòng", "Giường 1m6 – 1m8, đầu giường ốp, ngăn kéo dưới gầm, đồng bộ với tủ áo. Giá tham khảo từ 4.500.000 đ/chiếc.",
        "ngu-2", "Phòng ngủ master, đầu giường bọc nỉ, tủ kính dọc tường", "Chắc chắn, đồng bộ cả phòng ngủ", intro, pts, None, faq,
        "Giường ngủ gỗ MDF Hải Phòng – Đóng giường theo yêu cầu | VND Home",
        "Đóng giường ngủ gỗ công nghiệp MDF tại Hải Phòng: giường 1m6 – 1m8, đầu giường ốp, ngăn kéo gầm. Giá từ 4.500.000 đ/chiếc. Đo tận nơi, 3D miễn phí. Gọi 0785 552 222.",
        "Đóng giường ngủ gỗ MDF", offers=offer(4500000, "C62", "chiếc"), related=rel("ta", "cc", "kt", "bg"))

def ke_tivi():
    faq = [("Kệ tivi tính giá thế nào?", "Kệ tivi tính theo mét dài, giá tham khảo từ 1.250.000 đ/mét dài (kệ thấp có ngăn kéo, ray giảm chấn), chưa VAT. Vách ốp tính theo m² và báo giá sau khi đo."),
           ("Vách ốp MDF có bị ẩm mốc không?", "Tường hay ẩm nên xử lý chống thấm trước và dùng MDF chống ẩm; vách được làm khung, cách tường để thoáng khí."),
           ("Có đi dây điện, đèn LED trong vách tivi không?", "Có. Khi đo, xưởng ghi vị trí ổ cắm, dây tín hiệu để khoét lỗ, chừa máng dây và đèn hắt.")]
    intro = """<p>Phòng khách đẹp hay không phụ thuộc nhiều vào mảng tường tivi. Một vách ốp đúng tỉ lệ, kệ tivi thấp cùng màu với tủ giày, tủ trang trí làm cả căn hộ gọn và sang hơn.</p>
<p>VND Home làm kệ tivi, vách ốp tivi, vách ốp đầu giường, kệ trang trí bằng MDF phủ Melamine, Laminate hoặc lam sóng, đi dây điện và đèn LED âm ngay trong vách.</p>
<p>Xem ý tưởng ở bài <a href="/kien-thuc/mau-vach-tivi-dep/">mẫu vách tivi đẹp</a>, <a href="/kien-thuc/kich-thuoc-vach-tivi-ke-tivi/">kích thước vách tivi theo cỡ tivi</a>. Muốn sofa cùng tông với vách? Xem <a href="/sofa-hai-phong/">sofa đồng bộ phòng khách</a>.</p>"""
    pts = [("ruler", "Đúng tỉ lệ tường", "Vách và kệ thiết kế theo kích thước tivi và sofa."),
           ("cnc", "Khoét lỗ chính xác", "Ổ cắm, dây tín hiệu, đèn LED cắt sẵn tại xưởng."),
           ("doc", "Giá từ 1,25 triệu/m dài", "Kệ thấp có ngăn kéo, ray giảm chấn.")]
    return svc_page("/ke-tivi-vach-op-hai-phong/", "Kệ tivi, vách ốp", "Kệ tivi, vách ốp Hải Phòng",
        "Kệ tivi và vách ốp gỗ MDF tại Hải Phòng", "Vách tivi, vách ốp tường, kệ trang trí đồng bộ phòng khách, đi dây và đèn LED âm. Kệ tivi giá tham khảo từ 1.250.000 đ/mét dài.",
        "khach-5", "Vách tivi đá vân trắng, lam gỗ hai bên và vách CNC", "Mảng tường làm nên phòng khách", intro, pts, None, faq,
        "Kệ tivi, vách ốp tivi gỗ MDF Hải Phòng – Giá xưởng | VND Home",
        "Làm kệ tivi, vách ốp tivi, vách ốp tường gỗ MDF tại Hải Phòng. Kệ tivi từ 1.250.000 đ/mét dài, đi dây và đèn LED âm. Đo tận nơi, 3D miễn phí. Gọi 0785 552 222.",
        "Làm kệ tivi và vách ốp gỗ MDF", offers=offer(1250000, "LM", "mét dài"), related=rel("cc", "ta", "gn", "bg"))

def bang_gia():
    faq = [("Vì sao báo giá của VND Home ghi chi tiết từng tấm ván?", "Vì xưởng bóc tách bằng phần mềm từ chính bản 3D: số tấm ván, mét dán cạnh, bản lề, ray, công thợ. Chủ nhà dễ so sánh với đơn vị khác và biết chính xác mình trả tiền cho cái gì."),
           ("Giá đã gồm vận chuyển, lắp đặt chưa?", "Chi phí vận chuyển và lắp đặt được ghi rõ trong báo giá trước khi ký hợp đồng; công trình ở tỉnh xa có thêm dòng vận chuyển theo quãng đường."),
           ("Giá có thay đổi sau khi ký hợp đồng không?", "Không, trừ khi chủ nhà đổi thiết kế hoặc thêm hạng mục. Mọi thay đổi đều có báo giá bổ sung để chủ nhà duyệt."),
           ("Thanh toán mấy đợt?", "Ba đợt: 50% khi ký hợp đồng, 40% khi giao hàng đến công trình, 10% sau khi nghiệm thu.")]
    factors = feats([("leaf", "Loại ván", "MDF thường giá tốt hơn MDF chống ẩm lõi xanh; hãng ván theo lựa chọn của khách."),
                     ("cube", "Bề mặt", "Melamine, Laminate, Acrylic bóng gương: giá tăng dần."),
                     ("shield", "Phụ kiện", "Bản lề, ray giảm chấn, tay nắm, giá bát, thùng gạo, đèn LED."),
                     ("ruler", "Kích thước, kiểu dáng", "Số cánh, số ngăn kéo, góc chữ L, chữ U, kịch trần."),
                     ("doc", "Hạng mục đặt ngoài", "Đá mặt bếp, kính, nhôm kính, đồ bọc da được đặt theo kích thước tủ."),
                     ("truck", "Vị trí công trình", "Tầng cao, thang máy, quãng đường vận chuyển ngoài Hải Phòng.")])
    body = f'''{page_hero([("Bảng giá", "/bang-gia-noi-that/")], "Báo giá nội thất Hải Phòng", "Bảng giá nội thất gỗ MDF tại xưởng Hải Phòng 2026", "Giá tham khảo các hạng mục chính và cách tính. Báo giá chi tiết từng tấm ván, phụ kiện được gửi miễn phí sau khi đo thực tế.", "bep-3", "Bếp và phòng ăn căn hộ, trần đèn hắt")}
<section class="sec"><div class="wrap"><div class="head"><p class="kick">Giá tham khảo</p><h2>Giá theo hạng mục</h2><p class="lead">Áp dụng cho thân MDF chống ẩm hoặc MDF thường, bề mặt Melamine, phụ kiện giảm chấn tiêu chuẩn.</p></div>{price_html()}</div></section>
<section class="sec paper"><div class="wrap"><div class="head"><p class="kick">Cách tính</p><h2>Cách tự ước tính chi phí</h2></div>
<div class="tw"><table class="tbl"><thead><tr><th>Hạng mục</th><th>Đơn vị tính</th><th>Cách đo</th><th>Ví dụ</th></tr></thead><tbody>
<tr><td>Tủ quần áo</td><td>m² mặt đứng</td><td>Rộng × cao của mặt tủ</td><td>2,4 m × 2,6 m = 6,24 m² × 1.750.000 đ ≈ 10.920.000 đ</td></tr>
<tr><td>Kệ tivi</td><td>mét dài</td><td>Chiều dài kệ</td><td>2,4 m × 1.250.000 đ = 3.000.000 đ</td></tr>
<tr><td>Giường</td><td>chiếc</td><td>Theo kích thước đệm</td><td>Giường 1m8 từ 4.500.000 đ</td></tr>
<tr><td>Tủ bếp, vách ốp, tủ giày, bàn trang điểm, kệ thờ</td><td>theo bóc tách</td><td>Đo thực tế, bóc từng tấm</td><td>Báo giá sau khi đo</td></tr>
</tbody></table></div><p class="small mut" style="margin-top:14px">Ví dụ chỉ để ước tính nhanh theo giá tham khảo, chưa VAT. Giá chính thức theo báo giá bóc tách sau khi đo. Xem thêm bài <a href="/kien-thuc/chi-phi-noi-that-chung-cu-2-phong-ngu/">chi phí nội thất chung cư 2 phòng ngủ</a>.</p><p class="small" style="margin-top:8px">Báo giá chi tiết từng sản phẩm: <a href="/kien-thuc/bao-gia-tu-quan-ao-go-mdf/">tủ quần áo</a> · <a href="/kien-thuc/bao-gia-giuong-ngu-go-mdf/">giường ngủ</a> · <a href="/kien-thuc/bao-gia-tu-bep-mdf/">tủ bếp</a> · <a href="/kien-thuc/gia-ban-trang-diem-go-mdf/">bàn trang điểm</a> · <a href="/kien-thuc/xuong-noi-that-gia-re-hai-phong/">xưởng nội thất giá rẻ Hải Phòng</a></p></div></section>
<section class="sec"><div class="wrap"><div class="head"><p class="kick">Yếu tố giá</p><h2>Giá phụ thuộc vào những gì?</h2></div>{factors}</div></section>
<section class="sec dark"><div class="wrap grid2"><div><p class="kick">Cách báo giá</p><h2>Báo giá bằng phần mềm bóc tách</h2></div><div><p class="lead">Sau khi đo, phương án 3D được bóc tách thành từng tấm ván: tính chính xác số tấm cần dùng, số mét dán cạnh, số bản lề, ray và công thợ.</p><p class="lead">Báo giá gửi chủ nhà ghi rõ kích thước và vật liệu từng hạng mục, dễ so sánh với các đơn vị khác. Thanh toán ba đợt 50% – 40% – 10%.</p></div></div></section>
{faq_html(faq)}{cta()}'''
    sch = [{"@type": "OfferCatalog", "name": "Bảng giá nội thất MDF VND Home 2026", "url": DOMAIN + "/bang-gia-noi-that/", "itemListElement": [
        {"@type": "Offer", "name": "Tủ quần áo MDF", "price": 1750000, "priceCurrency": "VND", "seller": {"@id": ORG_ID}, "priceSpecification": {"@type": "UnitPriceSpecification", "price": 1750000, "priceCurrency": "VND", "unitText": "m² mặt đứng"}},
        {"@type": "Offer", "name": "Giường ngủ MDF 1m6 – 1m8", "price": 4500000, "priceCurrency": "VND", "seller": {"@id": ORG_ID}},
        {"@type": "Offer", "name": "Kệ tivi MDF", "price": 1250000, "priceCurrency": "VND", "seller": {"@id": ORG_ID}, "priceSpecification": {"@type": "UnitPriceSpecification", "price": 1250000, "priceCurrency": "VND", "unitText": "mét dài"}}]}]
    return {"path": "/bang-gia-noi-that/", "title": "Bảng giá nội thất Hải Phòng 2026 – Giá tủ áo, giường, kệ tivi MDF tại xưởng",
            "desc": "Bảng giá nội thất gỗ MDF tại xưởng Hải Phòng 2026: tủ quần áo từ 1.750.000 đ/m², kệ tivi từ 1.250.000 đ/m dài, giường từ 4.500.000 đ. Cách tính, ví dụ, báo giá miễn phí.",
            "body": body, "faq": faq, "img": "bep-3", "crumbs": [("Bảng giá", "/bang-gia-noi-that/")], "schema": sch}

ALL = [chung_cu, nha_pho, tu_bep, tu_ao, giuong, ke_tivi, bang_gia]
