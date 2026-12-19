# -*- coding: utf-8 -*-
# Trang sản phẩm mới, trang hợp tác KTS, trang khu vực trong Hải Phòng (17/12/2026)
from vnd import *
from pages_main import svc_page, feats, card, steps_sec
from pages_svc import REL_ALL, rel, MAT_TABLE
from pages_more import area_page

REL_ALL.update({
 "tg": ("/tu-giay-hai-phong/", "Tủ giày", "Tủ giày âm tường, kịch trần, có ghế ngồi"),
 "btd": ("/ban-trang-diem-hai-phong/", "Bàn trang điểm", "Bàn phấn liền tủ áo, có gương đèn"),
 "blv": ("/ban-lam-viec-hai-phong/", "Bàn làm việc, bàn học", "Liền giá sách, theo góc phòng"),
 "pt": ("/phong-tho-go-mdf-hai-phong/", "Phòng thờ, tủ thờ", "Kệ thờ treo, tủ thờ chung cư"),
 "vp": ("/noi-that-van-phong-hai-phong/", "Nội thất văn phòng", "Bàn, tủ hồ sơ, quầy lễ tân"),
 "hs": ("/noi-that-homestay-ha-long/", "Homestay, căn hộ cho thuê", "Hạ Long, Quảng Ninh, Hải Phòng"),
 "kts": ("/hop-tac-kien-truc-su/", "Hợp tác kiến trúc sư", "Gia công theo bản vẽ của nhà thiết kế"),
})

def tu_giay():
    faq = [("Tủ giày sâu bao nhiêu là vừa?", "Tủ giày thường sâu 300 – 350 mm với đợt nghiêng, hoặc 350 – 400 mm với đợt phẳng. Giày cao cổ, ủng cần một khoang cao riêng."),
           ("Tủ giày có bị mùi không?", "Nên chừa khe thoáng ở chân và nóc tủ, dùng cánh nan hoặc khoét lỗ thoáng, đợt có khe để không khí lưu thông."),
           ("Giá tủ giày tính thế nào?", "Tủ giày báo giá theo bóc tách sau khi đo: kích thước, số cánh, ngăn kéo, ghế ngồi, gương và phụ kiện. Gửi kích thước hốc tường qua Zalo để được báo giá sơ bộ."),
           ("Có làm tủ giày kết hợp ghế ngồi, gương không?", "Có. Tủ giày kịch trần có hốc ghế ngồi, móc treo áo khoác, gương toàn thân là kiểu rất hợp với sảnh chung cư.")]
    intro = """<p>Giày dép bừa bộn ở cửa là thứ khách nhìn thấy đầu tiên. Tủ giày mua sẵn thường thấp, nông, không vừa hốc tường và nhanh đầy.</p>
<p>VND Home đóng <strong>tủ giày gỗ MDF theo kích thước sảnh</strong>: kịch trần để chứa cả giày mùa đông, có khoang cao cho ủng, hốc ngồi mang giày, móc áo khoác và gương. Chân tủ chừa khe thoáng để giày không ám mùi.</p>
<ul class="checks"><li>Tủ giày âm tường, tủ giày kịch trần</li><li>Tủ giày kết hợp ghế ngồi, gương, móc treo</li><li>Tủ giày gầm cầu thang cho nhà phố</li><li>Tủ giày cánh nan thoáng khí</li></ul>"""
    pts = [("ruler", "Đo theo hốc tường", "Vừa khít sảnh, không hở hai bên."),
           ("leaf", "Thoáng, chống ẩm", "MDF chống ẩm ở chân tủ, khe thoáng chống mùi."),
           ("cube", "Đồng bộ phòng khách", "Cùng màu với kệ tivi, vách ốp.")]
    return svc_page("/tu-giay-hai-phong/", "Tủ giày", "Tủ giày Hải Phòng",
        "Tủ giày gỗ MDF đóng theo yêu cầu tại Hải Phòng", "Tủ giày âm tường, kịch trần, có ghế ngồi và gương, đo đúng hốc sảnh. Thiết kế 3D miễn phí, sản xuất tại xưởng Kiến Thụy.",
        "ke-1", "Tủ giày và tủ âm tường lối vào, có ghế ngồi", "Gọn cửa nhà từ cái tủ đầu tiên", intro, pts, None, faq,
        "Tủ giày Hải Phòng – Đóng tủ giày gỗ MDF âm tường, kịch trần | VND Home",
        "Đóng tủ giày gỗ MDF tại Hải Phòng: âm tường, kịch trần, có ghế ngồi, gương, cánh nan thoáng khí. Đo tận nơi, 3D miễn phí, báo giá theo bóc tách. Gọi 0785 552 222.",
        "Đóng tủ giày gỗ MDF", related=rel("kt", "cc", "np", "ta", "bg"))

def ban_trang_diem():
    faq = [("Bàn trang điểm cao bao nhiêu?", "Mặt bàn thường cao 720 – 760 mm, sâu 400 – 450 mm, rộng từ 800 mm. Nếu ngồi ghế đôn thấp, mặt bàn nên thấp hơn một chút."),
           ("Giá bàn trang điểm (bàn phấn) gỗ MDF bao nhiêu?", "Báo giá theo bóc tách sau khi đo: kích thước, số ngăn kéo, gương, đèn LED, có liền tủ áo hay không. Gửi kích thước chỗ đặt qua Zalo để được báo giá sơ bộ."),
           ("Có làm bàn trang điểm liền tủ quần áo không?", "Có, đây là kiểu tiết kiệm diện tích nhất cho phòng ngủ chung cư: hốc bàn phấn nằm giữa hai khoang tủ áo, cùng một màu ván."),
           ("Gương có đèn LED có an toàn không?", "Đèn LED dùng nguồn điện áp thấp qua bộ đổi nguồn, dây đi âm trong ván và được khoan lỗ sẵn tại xưởng.")]
    intro = """<p>Phòng ngủ chung cư chật, bàn trang điểm mua sẵn thường chiếm chỗ mà vẫn thiếu ngăn để đồ, gương thì tối và không có ổ cắm cho máy sấy.</p>
<p>VND Home làm <strong>bàn trang điểm (bàn phấn) gỗ MDF theo kích thước phòng</strong>: treo tường, liền tủ áo hoặc đặt góc, có ngăn kéo chia ô cho mỹ phẩm, gương đèn LED và ổ cắm chừa sẵn.</p>
<ul class="checks"><li>Bàn trang điểm liền tủ quần áo</li><li>Bàn phấn treo tường cho phòng nhỏ</li><li>Bàn trang điểm kết hợp bàn làm việc</li><li>Gương đèn LED, ngăn kéo chia ô</li></ul>
<p>Xem ý tưởng trong bài <a href="/kien-thuc/mau-phong-ngu-master-dep/">mẫu phòng ngủ master</a> và <a href="/kien-thuc/gia-ban-trang-diem-go-mdf/">giá bàn trang điểm gỗ MDF</a>.</p>"""
    pts = [("ruler", "Đúng chỗ, đúng tầm", "Cao, sâu theo người dùng và ghế ngồi."),
           ("shield", "Ray giảm chấn", "Ngăn kéo đóng êm, chia ô mỹ phẩm."),
           ("cube", "Đồng bộ phòng ngủ", "Cùng màu tủ áo, giường, đầu giường.")]
    return svc_page("/ban-trang-diem-hai-phong/", "Bàn trang điểm", "Bàn trang điểm Hải Phòng",
        "Bàn trang điểm, bàn phấn gỗ MDF tại Hải Phòng", "Bàn phấn liền tủ áo, treo tường hoặc đặt góc, gương đèn LED, ngăn kéo chia ô. Đo tận nơi, 3D miễn phí.",
        "ban-phan", "Bàn trang điểm gỗ với gương tròn cạnh giường", "Bàn phấn vừa phòng nhỏ, đủ chỗ cho đồ", intro, pts, None, faq,
        "Bàn trang điểm Hải Phòng – Bàn phấn gỗ MDF liền tủ áo, gương đèn | VND Home",
        "Đóng bàn trang điểm, bàn phấn gỗ MDF tại Hải Phòng: liền tủ áo, treo tường, gương đèn LED, ngăn kéo chia ô. Đo tận nơi, 3D miễn phí. Gọi 0785 552 222.",
        "Đóng bàn trang điểm gỗ MDF", related=rel("ta", "gn", "cc", "bg"))

def ban_lam_viec():
    faq = [("Bàn làm việc tại nhà nên sâu bao nhiêu?", "Sâu 550 – 650 mm nếu dùng màn hình rời, 450 – 500 mm nếu chỉ dùng laptop. Cao 720 – 750 mm cho người lớn."),
           ("Bàn học cho bé có làm nâng được chiều cao không?", "Bàn gỗ đóng cố định nên chọn chiều cao theo tuổi, kèm ghế chỉnh cao. Kệ sách phía trên có thể đổi vị trí đợt khi bé lớn."),
           ("Giá bàn làm việc gỗ MDF thế nào?", "Báo giá theo bóc tách sau khi đo: chiều dài bàn, giá sách, ngăn kéo, hộc tủ, máng dây. Gửi kích thước góc phòng qua Zalo để được báo giá sơ bộ.")]
    intro = """<p>Làm việc ở nhà trên bàn ăn hay mép giường thì đau lưng và rối dây điện. Bàn làm sẵn thường không vừa góc phòng, thiếu chỗ cho tài liệu.</p>
<p>VND Home đóng <strong>bàn làm việc, bàn học gỗ MDF theo góc phòng</strong>: bàn chữ L, bàn liền giá sách, bàn treo tường gấp gọn, có máng đi dây và lỗ luồn dây khoan sẵn bằng CNC.</p>
<ul class="checks"><li>Bàn làm việc liền giá sách, tủ hồ sơ</li><li>Bàn học cho bé, bàn học đôi</li><li>Bàn góc chữ L cho phòng nhỏ</li><li>Bàn làm việc kết hợp bàn trang điểm</li></ul>"""
    pts = [("ruler", "Theo góc phòng", "Tận dụng hốc cửa sổ, góc chết."),
           ("cnc", "Đi dây gọn", "Lỗ luồn dây, máng dây khoan sẵn tại xưởng."),
           ("doc", "Nhiều chỗ chứa", "Giá sách, ngăn kéo, hộc tủ theo nhu cầu.")]
    return svc_page("/ban-lam-viec-hai-phong/", "Bàn làm việc, bàn học", "Bàn làm việc Hải Phòng",
        "Bàn làm việc, bàn học gỗ MDF đóng theo góc phòng tại Hải Phòng", "Bàn liền giá sách, bàn chữ L, bàn học cho bé, đi dây gọn. Đo tận nơi, 3D miễn phí, sản xuất tại xưởng.",
        "ban-1", "Bàn làm việc gắn tường cạnh tủ áo trắng kịch trần", "Góc làm việc gọn, đúng tầm người dùng", intro, pts, None, faq,
        "Bàn làm việc, bàn học gỗ MDF Hải Phòng – Đóng theo góc phòng | VND Home",
        "Đóng bàn làm việc, bàn học gỗ MDF tại Hải Phòng: liền giá sách, bàn chữ L, bàn học cho bé, đi dây gọn. Đo tận nơi, 3D miễn phí. Gọi 0785 552 222.",
        "Đóng bàn làm việc gỗ MDF", related=rel("vp", "ta", "btd", "cc"))

def phong_tho():
    faq = [("Chung cư có nên làm kệ thờ treo không?", "Kệ thờ treo hoặc tủ thờ áp tường là cách phổ biến ở chung cư vì gọn. Nên đặt ở vị trí trang nghiêm, không đối diện nhà vệ sinh, phía trên không là lối đi; chủ nhà có thể hỏi thêm người có chuyên môn phong thủy."),
           ("Làm phòng thờ bằng MDF có bền không?", "MDF phủ Melamine hoặc Laminate vân gỗ, đợt dày, khung chịu lực tốt cho bát hương, đồ thờ thông thường. Khu thắp hương nên có tấm chống nóng phía trên."),
           ("Giá tủ thờ, kệ thờ gỗ MDF?", "Báo giá theo bóc tách sau khi đo: kích thước, số tầng, hộc tủ, đèn, vách ốp sau lưng. Gửi ảnh vị trí và kích thước qua Zalo để được báo giá sơ bộ.")]
    intro = """<p>Nhà chung cư, nhà ống ở Hải Phòng thường không đủ chỗ cho một phòng thờ riêng như nhà đất, nhưng gia đình vẫn muốn ban thờ trang nghiêm, sạch sẽ, có chỗ cất đồ lễ.</p>
<p>VND Home làm <strong>kệ thờ treo, tủ thờ, vách ốp phòng thờ bằng gỗ MDF vân gỗ</strong> theo đúng kích thước vị trí đặt: có hộc kéo cất đồ lễ, đèn hắt nhẹ, tấm chống nóng khu thắp hương.</p>
<ul class="checks"><li>Kệ thờ treo tường cho chung cư</li><li>Tủ thờ có hộc kéo, cánh mở</li><li>Vách ốp phòng thờ tầng tum nhà phố</li><li>Kệ thờ Thần Tài, ông Địa cho cửa hàng</li></ul>
<p>Chỉ cần một chiếc bàn thờ treo tường hoặc bàn thờ đứng? Xem <a href="/ban-tho-go-mdf-hai-phong/">bàn thờ gỗ MDF</a> và kích thước hay dùng.</p>"""
    pts = [("ruler", "Đúng vị trí đặt", "Đo theo tường, cửa sổ, trần."),
           ("shield", "Chắc chắn", "Đợt dày, khung và bát treo chịu lực."),
           ("leaf", "Vân gỗ ấm", "Melamine, Laminate vân gỗ trang nghiêm.")]
    return svc_page("/phong-tho-go-mdf-hai-phong/", "Phòng thờ, tủ thờ", "Phòng thờ Hải Phòng",
        "Kệ thờ, tủ thờ, phòng thờ gỗ MDF tại Hải Phòng", "Kệ thờ treo chung cư, tủ thờ có hộc kéo, vách ốp phòng thờ tầng tum. Làm theo kích thước thực tế, vân gỗ ấm, chắc chắn.",
        "tho-1", "Tủ thờ gỗ hiện đại liền tường trong căn hộ", "Trang nghiêm mà vẫn gọn trong nhà hiện đại", intro, pts, None, faq,
        "Phòng thờ, kệ thờ, tủ thờ gỗ MDF Hải Phòng – Chung cư, nhà phố | VND Home",
        "Làm kệ thờ treo, tủ thờ, vách ốp phòng thờ gỗ MDF tại Hải Phòng cho chung cư và nhà phố. Đo tận nơi, 3D miễn phí, sản xuất tại xưởng. Gọi 0785 552 222.",
        "Làm kệ thờ, tủ thờ gỗ MDF", related=rel("bt", "np", "cc", "kt", "bg"))

def van_phong():
    faq = [("Làm nội thất văn phòng bao lâu?", "Tùy khối lượng; văn phòng nhỏ vài chục chỗ ngồi thường xong trong khoảng 1 – 3 tuần từ khi chốt thiết kế. Có thể lắp ngoài giờ hoặc cuối tuần để không ảnh hưởng công việc."),
           ("Có xuất hóa đơn VAT không?", f"Có. VND Home là thương hiệu của {LEGAL}, mã số doanh nghiệp {MST}, xuất hóa đơn cho doanh nghiệp theo hợp đồng."),
           ("Làm những hạng mục văn phòng nào?", "Bàn làm việc cụm, bàn giám đốc, tủ hồ sơ, quầy lễ tân, vách ốp có logo, kệ trưng bày, tủ pantry. Ghế, vách kính, trần được đặt kèm theo nhu cầu.")]
    intro = """<p>Văn phòng mới thuê thường phải xong nhanh để vào làm, đồng bộ màu thương hiệu, và chi phí nằm trong ngân sách đã duyệt. Mua bàn ghế rời từ nhiều nơi thì lệch màu, không vừa mặt bằng.</p>
<p>VND Home làm <strong>nội thất văn phòng gỗ MDF tại Hải Phòng</strong>: bàn cụm, bàn giám đốc, tủ hồ sơ, quầy lễ tân, vách logo, theo đúng mặt bằng. Báo giá bóc tách từng hạng mục để kế toán dễ duyệt, có hóa đơn VAT.</p>
<ul class="checks"><li>Bàn làm việc cụm 2, 4, 6 chỗ có máng dây</li><li>Bàn giám đốc, bàn họp, tủ hồ sơ</li><li>Quầy lễ tân, vách logo, kệ trưng bày</li><li>Tủ pantry, tủ locker cho nhân viên</li></ul>"""
    pts = [("doc", "Báo giá bóc tách, có VAT", "Từng hạng mục, dễ duyệt chi."),
           ("clock", "Lắp ngoài giờ", "Hàng cắt sẵn, lắp buổi tối hoặc cuối tuần."),
           ("cube", "3D theo màu thương hiệu", "Duyệt phối cảnh trước khi sản xuất.")]
    return svc_page("/noi-that-van-phong-hai-phong/", "Nội thất văn phòng", "Nội thất văn phòng Hải Phòng",
        "Nội thất văn phòng gỗ MDF tại Hải Phòng", "Bàn làm việc cụm, bàn giám đốc, tủ hồ sơ, quầy lễ tân theo mặt bằng. Báo giá bóc tách, có hóa đơn VAT, lắp ngoài giờ.",
        "vp-1", "Phòng làm việc vách kính, kệ gỗ đèn hắt", "Văn phòng gọn, đồng bộ, đúng ngân sách", intro, pts, None, faq,
        "Nội thất văn phòng Hải Phòng – Bàn, tủ hồ sơ, quầy lễ tân gỗ MDF | VND Home",
        "Làm nội thất văn phòng tại Hải Phòng: bàn làm việc cụm, bàn giám đốc, tủ hồ sơ, quầy lễ tân gỗ MDF. Báo giá bóc tách, hóa đơn VAT, lắp ngoài giờ. Gọi 0785 552 222.",
        "Thi công nội thất văn phòng", related=rel("blv", "kts", "np", "bg"))

def homestay():
    faq = [("Làm nội thất homestay ở Hạ Long bao lâu?", "Căn hộ cho thuê 1 – 2 phòng ngủ dự kiến 7 – 15 ngày làm việc từ khi chốt thiết kế và đặt cọc. Nhiều căn cùng mẫu thì sản xuất hàng loạt nên nhanh hơn mỗi căn."),
           ("Nhà gần biển dùng ván gì?", "Nên dùng MDF chống ẩm lõi xanh cho bếp, nhà tắm, tủ sát tường ngoài; phụ kiện chống gỉ; dán cạnh kín cả cạnh khuất vì hơi muối và nồm ẩm."),
           ("Làm nhiều căn có giá tốt hơn không?", "Nhiều căn cùng thiết kế thì bóc tách một lần, xếp tấm tối ưu trên máy CNC, ít hao hụt ván, nên giá mỗi căn hợp lý hơn. Báo giá cụ thể theo số căn."),
           ("Xưởng ở Hải Phòng có đi Hạ Long thường xuyên không?", "Có. Từ xưởng ở Kiến Thụy đến Hạ Long khoảng 75 – 85 km, đi cao tốc khoảng 1 giờ 15 phút; đo và lắp đi theo tuyến.")]
    intro = """<p>Căn hộ cho thuê, homestay, condotel ở Hạ Long cần vào khai thác càng sớm càng tốt. Nội thất phải bền với khách thay liên tục, chịu được hơi muối và nồm ẩm, mà chi phí vẫn phải hồi vốn được.</p>
<p>VND Home làm <strong>nội thất homestay, căn hộ cho thuê tại Hạ Long, Quảng Ninh và Hải Phòng</strong>: thiết kế một bộ mẫu chụp ảnh đẹp để đăng Airbnb, Booking; dùng MDF chống ẩm, bề mặt Laminate chống trầy ở chỗ dùng nhiều; nhiều căn cùng mẫu thì cắt CNC hàng loạt.</p>
<ul class="checks"><li>Giường, tủ áo, kệ tivi, bàn làm việc nhỏ</li><li>Bếp nhỏ chữ I cho căn studio</li><li>Tủ lavabo, tủ đồ dùng một lần</li><li>Đầu giường ốp, vách trang trí lên ảnh đẹp</li></ul>"""
    pts = [("leaf", "Chịu khí hậu biển", "MDF chống ẩm, phụ kiện chống gỉ."),
           ("shield", "Bề mặt chống trầy", "Laminate ở mặt bàn, cánh dùng nhiều."),
           ("cnc", "Nhiều căn cùng mẫu", "Bóc tách một lần, cắt CNC hàng loạt."),
           ("truck", "Đi Hạ Long theo tuyến", "Khoảng 1 giờ 15 phút từ xưởng.")]
    return svc_page("/noi-that-homestay-ha-long/", "Homestay, căn hộ cho thuê", "Nội thất homestay Hạ Long",
        "Nội thất homestay, căn hộ cho thuê tại Hạ Long và Hải Phòng", "Bền với khách thay liên tục, chịu hơi muối biển, chụp ảnh đẹp để đăng cho thuê. Nhiều căn cùng mẫu cắt CNC hàng loạt.",
        "ngu-4", "Phòng căn hộ dịch vụ: giường gỗ, sofa, kệ tivi đồng bộ", "Vào khai thác nhanh, bền, dễ hồi vốn", intro, pts, MAT_TABLE, faq,
        "Nội thất homestay Hạ Long, căn hộ cho thuê – Xưởng MDF Hải Phòng | VND Home",
        "Làm nội thất homestay, căn hộ cho thuê, condotel tại Hạ Long, Quảng Ninh và Hải Phòng: MDF chống ẩm, bề mặt chống trầy, nhiều căn cùng mẫu cắt CNC. Gọi 0785 552 222.",
        "Nội thất homestay và căn hộ cho thuê", related=rel("cc", "gn", "ta", "tb"))

def hop_tac():
    path = "/hop-tac-kien-truc-su/"
    faq = [("Xưởng có nhận gia công theo bản vẽ của kiến trúc sư không?", "Có. VND Home nhận gia công nội thất MDF theo hồ sơ thiết kế của kiến trúc sư, nhà thiết kế, công ty thiết kế: bản vẽ 2D, file 3D hoặc bản vẽ chi tiết triển khai."),
           ("Gửi file định dạng gì?", "PDF, DWG/DXF (AutoCAD), file SketchUp hoặc ảnh phối cảnh kèm kích thước. Xưởng tự bóc tách ra danh sách tấm và chương trình CNC."),
           ("Xưởng có làm việc trực tiếp với chủ nhà thay nhà thiết kế không?", "Không, nếu nhà thiết kế không muốn. Xưởng làm việc qua đầu mối do nhà thiết kế chỉ định và không tự liên hệ chủ đầu tư ngoài thỏa thuận."),
           ("Có nhận cắt CNC theo file riêng lẻ không?", "Có nhận gia công cắt, khoan theo file khi khối lượng phù hợp. Gửi file và khối lượng qua Zalo để được báo giá."),
           ("Đơn giá gia công nội thất cho nhà thiết kế tính thế nào?", "Tính theo bóc tách từ hồ sơ: số tấm ván theo loại và bề mặt, mét dán cạnh, phụ kiện, công lắp và vận chuyển. Có thể quy đổi ra đơn giá theo mét dài hoặc m² mặt đứng để anh chị báo lại cho chủ nhà."),
           ("Hợp tác thanh toán thế nào?", "Thỏa thuận theo từng dự án và ghi trong hợp đồng hợp tác: báo giá xưởng cho nhà thiết kế, tiến độ, nghiệm thu và bảo hành.")]
    body = f'''{page_hero([("Hợp tác kiến trúc sư", path)], "Dành cho kiến trúc sư, nhà thiết kế", "Xưởng gia công nội thất cho kiến trúc sư, nhà thiết kế tại Hải Phòng", "Anh chị lo thiết kế và khách hàng, VND Home lo sản xuất đúng bản vẽ: bóc tách, cắt CNC, dán cạnh, lắp đặt và bảo hành. Làm việc qua đầu mối của anh chị.", "thiet-ke", "Bản vẽ kỹ thuật trên bàn làm việc")}
<section class="sec"><div class="wrap grid2"><div><p class="kick">Nỗi lo quen thuộc</p><h2>Thiết kế đẹp, ra thi công lại khác bản vẽ</h2>
<p class="lead">Nhà thiết kế nào cũng từng gặp: xưởng tự ý đổi chi tiết, sai kích thước, màu ván lệch mẫu, chậm tiến độ, rồi chủ nhà quay ra trách người thiết kế. Có xưởng còn tự liên hệ chủ nhà để báo giá riêng.</p>
<ul class="checks"><li>Làm đúng bản vẽ, mọi thay đổi phải được nhà thiết kế duyệt</li><li>Bóc tách từ file của anh chị, cắt bằng CNC nên sai số nhỏ</li><li>Giữ bảo mật khách hàng: chỉ làm việc qua đầu mối anh chị chỉ định</li><li>Báo giá xưởng gửi riêng cho nhà thiết kế</li></ul></div>
<div>{feats([("doc","Nhận nhiều định dạng","PDF, DWG/DXF, SketchUp, phối cảnh kèm kích thước."),("cnc","CNC 4 đầu","Bàn 2500 × 1300 mm, khoan lỗ bản lề, rãnh hậu sẵn."),("ruler","Đo kiểm hiện trạng","Xưởng đo lại công trình trước khi cắt nếu cần."),("shield","Bảo hành 24 tháng","Kết cấu và phụ kiện, xưởng ở Hải Phòng hỗ trợ nhanh.")], one=True)}</div></div></section>
<section class="sec paper"><div class="wrap"><div class="head"><p class="kick">Quy trình hợp tác</p><h2>Sáu bước từ bản vẽ đến bàn giao</h2></div>
<ol class="steps" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr))">
<li><h3>Gửi hồ sơ</h3><p>Bản vẽ, file 3D, danh sách vật liệu qua Zalo hoặc email.</p></li>
<li><h3>Bóc tách, báo giá xưởng</h3><p>Danh sách tấm, dán cạnh, phụ kiện, công lắp; gửi riêng nhà thiết kế.</p></li>
<li><h3>Đo kiểm công trình</h3><p>Đối chiếu bản vẽ với hiện trạng, báo lại chỗ lệch trước khi cắt.</p></li>
<li><h3>Duyệt mẫu ván, phụ kiện</h3><p>Mẫu màu thật, hãng ván theo chỉ định.</p></li>
<li><h3>Sản xuất tại xưởng</h3><p>Cắt CNC, dán cạnh, cập nhật tiến độ bằng ảnh.</p></li>
<li><h3>Lắp đặt, nghiệm thu</h3><p>Theo lịch của nhà thiết kế, biên bản nghiệm thu rõ ràng.</p></li>
</ol></div></section>
<section class="sec"><div class="wrap"><div class="head"><p class="kick">Phạm vi nhận</p><h2>Xưởng nhận gia công những gì?</h2></div>
<div class="areas"><a href="/noi-that-chung-cu-hai-phong/"><b>Nội thất chung cư, nhà phố</b><span>Trọn căn theo hồ sơ thiết kế</span></a><a href="/tu-bep-hai-phong/"><b>Tủ bếp, tủ áo, vách ốp</b><span>MDF thường, chống ẩm; Melamine, Laminate, Acrylic</span></a><a href="/noi-that-van-phong-hai-phong/"><b>Văn phòng, showroom</b><span>Bàn cụm, quầy lễ tân, kệ trưng bày</span></a><a href="/noi-that-homestay-ha-long/"><b>Homestay, khách sạn nhỏ</b><span>Nhiều phòng cùng mẫu, cắt hàng loạt</span></a><a href="/gia-cong-noi-that-cho-nha-thau/"><b>Thầu phụ cho nhà thầu</b><span>Đồ gỗ theo hồ sơ công trình, có VAT</span></a><a href="/xuong-noi-that-hai-phong/"><b>Cắt CNC theo file</b><span>Theo khối lượng, báo giá riêng</span></a><a href="/khu-vuc-phuc-vu/"><b>Trong bán kính 300 km</b><span>Hải Phòng, Quảng Ninh, Hà Nội và lân cận</span></a></div></div></section>
{faq_html(faq)}{cta("Gửi bản vẽ, nhận báo giá xưởng", "Gửi hồ sơ thiết kế qua Zalo 0785 552 222. Xưởng bóc tách và gửi báo giá riêng cho anh chị, không liên hệ khách hàng của anh chị.")}'''
    desc = "Xưởng gia công nội thất gỗ MDF cho kiến trúc sư, nhà thiết kế, công ty thiết kế tại Hải Phòng: làm đúng bản vẽ, cắt CNC, báo giá xưởng riêng, bảo mật khách hàng. Gọi 0785 552 222."
    sch = [service_schema("Gia công nội thất theo bản vẽ cho kiến trúc sư, nhà thiết kế", path, desc)]
    sch[0]["audience"] = {"@type": "BusinessAudience", "audienceType": "Kiến trúc sư, nhà thiết kế nội thất, công ty thiết kế"}
    return {"path": path, "title": "Xưởng gia công nội thất cho kiến trúc sư, nhà thiết kế Hải Phòng | VND Home",
            "desc": desc, "body": body, "faq": faq, "img": "thiet-ke", "crumbs": [("Hợp tác kiến trúc sư", path)], "schema": sch}

# ---------- khu vực trong Hải Phòng ----------
HP_NOTE = "Từ 1/7/2025 Hải Phòng bỏ cấp quận, huyện; tên khu vực dưới đây dùng theo cách gọi quen thuộc để anh chị dễ tìm."

def _hp_area(slug, name, h1, lead, img, alt, dist, local, faq, title, desc):
    why = [("ruler", "Đo trong ngày", "Gần xưởng nên hẹn đo nhanh, đo lại dễ."),
           ("cube", "3D miễn phí", "Duyệt 3D và báo giá qua Zalo."),
           ("truck", "Chở thẳng từ xưởng", "Không qua kho trung gian.")]
    return area_page(slug, name, h1, lead, img, alt, dist, local + f'<p class="small mut">{HP_NOTE}</p>', why, faq, title, desc)

def thuy_nguyen():
    return _hp_area("noi-that-thuy-nguyen", "Thủy Nguyên", "Nội thất Thủy Nguyên: tủ bếp, tủ áo, nội thất nhà phố và chung cư từ xưởng Hải Phòng",
      "VND Home đo tận nơi, dựng 3D miễn phí và lắp đặt nội thất gỗ MDF cho nhà phố, biệt thự, chung cư khu đô thị mới ở Thủy Nguyên.",
      "nha-1", "Nhà phố với cầu thang ốp gỗ và bếp sau cửa lùa",
      "Từ xưởng ở Kiến Thụy đến trung tâm Thủy Nguyên khoảng 30 – 35 km, đi khoảng 50 phút qua các cầu vượt sông Cấm. Lịch đo và lắp xếp theo tuyến trong tuần.",
      """<p>Thủy Nguyên đang có nhiều khu đô thị, nhà phố liền kề và biệt thự mới bàn giao thô. Đây là lúc chủ nhà cần một xưởng đo một lần đủ, làm đồng bộ từ tầng 1 lên tầng tum.</p>
<ul class="checks"><li>Nhà liền kề, biệt thự: tủ bếp, tủ giày, tủ áo, phòng thờ tầng tum</li><li>Chung cư: nội thất trọn gói theo căn</li><li>Nhà ở kết hợp kinh doanh: quầy, kệ trưng bày</li></ul>""",
      [("VND Home có làm nội thất ở Thủy Nguyên không?", "Có. Thủy Nguyên là khu vực phục vụ thường xuyên, cùng bảng giá và bảo hành như các khu vực khác của Hải Phòng."),
       ("Nhà liền kề nhiều tầng làm bao lâu?", "Tùy khối lượng; xưởng báo tiến độ cụ thể trong hợp đồng sau khi chốt 3D."),
       ("Có tính phí vận chuyển không?", "Chi phí vận chuyển, nếu có, ghi rõ trong báo giá trước khi ký.")],
      "Nội thất Thủy Nguyên – Tủ bếp, tủ áo, nội thất nhà phố MDF | VND Home",
      "Làm nội thất gỗ MDF tại Thủy Nguyên, Hải Phòng: tủ bếp, tủ quần áo, nhà liền kề, biệt thự, chung cư. Đo tận nơi, 3D miễn phí, từ xưởng Hải Phòng. Gọi 0785 552 222.")

def kien_an():
    return _hp_area("noi-that-kien-an", "Kiến An", "Nội thất Kiến An: đóng tủ bếp, tủ áo, nội thất nhà ống gần xưởng",
      "Kiến An chỉ cách xưởng VND Home ở Kiến Thụy một quãng ngắn: đo nhanh, lắp nhanh, bảo hành nhanh cho nhà ống và chung cư khu Kiến An.",
      "khach-2", "Phòng khách liền phòng ăn, tủ rượu kính có đèn",
      "Từ xưởng ở Kiến Hưng, Kiến Thụy đến trung tâm Kiến An khoảng 10 – 15 km, đi khoảng 20 – 25 phút.",
      """<p>Nhà ở Kiến An phần lớn là nhà ống nhiều tầng, ngang hẹp. Đồ cần chia module nhỏ để đưa lên cầu thang, tận dụng gầm cầu thang và hốc tường.</p>
<ul class="checks"><li>Tủ bếp chữ I, chữ L cho nhà ống</li><li>Tủ giày, tủ gầm cầu thang</li><li>Tủ áo, giường, bàn học cho từng tầng</li></ul>""",
      [("Xưởng có gần Kiến An không?", "Có, xưởng ở Kiến Hưng, Kiến Thụy, cách trung tâm Kiến An khoảng 10 – 15 km. Anh chị có thể đến xưởng xem mẫu ván trong giờ mở cửa 8:00 – 17:30."),
       ("Có đo trong ngày được không?", "Thường hẹn được trong 1 – 2 ngày tùy lịch đo; gọi 0785 552 222 để hẹn."),
       ("Giá ở Kiến An có khác không?", "Cùng bảng giá với các khu vực Hải Phòng.")],
      "Nội thất Kiến An Hải Phòng – Tủ bếp, tủ áo, nhà ống gần xưởng | VND Home",
      "Làm nội thất gỗ MDF tại Kiến An, Hải Phòng: tủ bếp, tủ quần áo, tủ giày, nội thất nhà ống. Xưởng chỉ cách khoảng 10 – 15 km, đo nhanh, 3D miễn phí. Gọi 0785 552 222.")

def kien_thuy():
    return _hp_area("noi-that-kien-thuy", "Kiến Thụy", "Nội thất Kiến Thụy: xưởng nội thất MDF ngay tại địa phương",
      "Xưởng VND Home đặt tại Kiến Hưng, Kiến Thụy. Anh chị đến tận xưởng xem máy CNC, mẫu ván, rồi hẹn thợ đến đo nhà.",
      "thiet-ke", "Bản vẽ kỹ thuật trên bàn làm việc",
      "Xưởng nằm ngay tại Kiến Thụy; các xã, thị trấn quanh Kiến Thụy, Đồ Sơn, Dương Kinh đều trong khoảng 5 – 20 km.",
      """<p>Ở Kiến Thụy, anh chị không cần đặt nội thất ở nội thành rồi chờ xe chở về. Xưởng ở ngay địa phương: xem tận mắt máy móc, vật liệu, đo và lắp trong thời gian ngắn, bảo hành gần nhà.</p>
<ul class="checks"><li>Nhà ở nông thôn mới, nhà phố, nhà vườn</li><li>Tủ bếp, tủ áo, giường, phòng thờ</li><li>Nội thất cửa hàng, văn phòng nhỏ</li></ul>
<p>Xem <a href="/xuong-noi-that-hai-phong/">xưởng sản xuất</a> và <a href="/lien-he/">chỉ đường đến xưởng</a>.</p>""",
      [("Xưởng VND Home ở đâu tại Kiến Thụy?", f"Ở {ADDR}, mở cửa {HOURS}. Gọi {PHONE} trước khi đến để có người đón."),
       ("Có đến xưởng xem mẫu được không?", "Được. Gọi trước để hẹn giờ, xưởng cho xem mẫu ván, bề mặt, phụ kiện."),
       ("Đo nhà ở Kiến Thụy có mất phí không?", "Không. Đo và dựng 3D miễn phí.")],
      "Nội thất Kiến Thụy – Xưởng nội thất MDF tại Kiến Hưng, Hải Phòng | VND Home",
      "Xưởng nội thất gỗ MDF ngay tại Kiến Hưng, Kiến Thụy, Hải Phòng: tủ bếp, tủ áo, giường, phòng thờ. Đến xưởng xem mẫu, đo tận nơi, 3D miễn phí. Gọi 0785 552 222.")

def an_duong():
    return _hp_area("noi-that-an-duong", "An Dương", "Nội thất An Dương: tủ bếp, tủ áo, nội thất chung cư và nhà phố",
      "VND Home làm nội thất gỗ MDF cho nhà phố, khu đô thị và chung cư ở An Dương: đo tận nơi, 3D miễn phí, sản xuất tại xưởng Hải Phòng.",
      "khach-3", "Phòng khách sofa nỉ kem, vách tivi có kệ đèn LED",
      "Từ xưởng ở Kiến Thụy đến An Dương khoảng 20 – 25 km, đi khoảng 35 – 40 phút.",
      """<p>An Dương có nhiều khu đô thị mới và nhà ở cho công nhân, chuyên gia làm việc tại các khu công nghiệp. Nhiều chủ nhà làm căn hộ cho thuê cần nội thất bền, gọn, giá hợp lý.</p>
<ul class="checks"><li>Nội thất chung cư, nhà phố khu đô thị mới</li><li>Căn hộ, phòng cho thuê nhiều phòng cùng mẫu</li><li>Tủ bếp, tủ áo, giường, kệ tivi</li></ul>
<p>Làm nhiều phòng cho thuê? Xem <a href="/noi-that-homestay-ha-long/">nội thất căn hộ cho thuê</a>.</p>""",
      [("VND Home có làm nội thất ở An Dương không?", "Có, trong khu vực phục vụ thường xuyên của xưởng."),
       ("Làm nhiều phòng trọ, căn hộ cho thuê có giá tốt không?", "Nhiều phòng cùng mẫu thì bóc tách một lần, cắt CNC hàng loạt nên giá mỗi phòng hợp lý hơn."),
       ("Bao lâu thì lắp xong?", "Căn hộ 2 phòng ngủ dự kiến 7 – 15 ngày làm việc từ khi chốt thiết kế và đặt cọc.")],
      "Nội thất An Dương Hải Phòng – Tủ bếp, tủ áo, chung cư, nhà phố | VND Home",
      "Làm nội thất gỗ MDF tại An Dương, Hải Phòng: tủ bếp, tủ quần áo, chung cư, nhà phố, căn hộ cho thuê. Đo tận nơi, 3D miễn phí, từ xưởng Hải Phòng. Gọi 0785 552 222.")

ALL = [hop_tac, tu_giay, ban_trang_diem, ban_lam_viec, phong_tho, van_phong, homestay, thuy_nguyen, kien_an, kien_thuy, an_duong]
