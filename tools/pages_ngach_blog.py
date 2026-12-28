# -*- coding: utf-8 -*-
# Bài từ khóa ngách "mẫu" và "giá" theo cấu trúc: nỗi đau -> giải pháp -> quy trình -> hành động (17/12/2026)
from vnd import *
from pages_blog import art

def act(title, text):
    return f'''<div class="note" style="margin-top:2em"><p style="margin:0 0 .4em;font:600 20px/1.3 var(--serif)">{title}</p><p style="margin:0 0 14px">{text}</p>
<p style="margin:0;display:flex;flex-wrap:wrap;gap:10px"><a class="btn b-or" href="{ZALO}" rel="nofollow noopener" target="_blank">{ic("chat",18)}Nhắn Zalo {PHONE}</a><a class="btn b-ln" style="color:var(--ink);border-color:var(--ink)" href="tel:{TEL}">{ic("phone",18)}Gọi ngay</a></p></div>'''

def fig(img, cap):
    return f'<figure style="margin:1.4em 0"><div class="rad" style="aspect-ratio:4/3">{pic(img, cap, "(max-width: 800px) 100vw, 760px")}</div><figcaption class="small mut" style="margin-top:8px">{cap} (ảnh minh họa phong cách)</figcaption></figure>'

QUY_TRINH = """<ol><li><b>Gửi ảnh, kích thước qua Zalo</b>: xưởng tư vấn sơ bộ và giá ước tính.</li>
<li><b>Đo tận nơi miễn phí</b>: ghi đủ tường, trần, dầm, ổ điện.</li>
<li><b>Dựng 3D đúng phòng nhà mình</b>: đổi màu, đổi cách chia khoang đến khi ưng.</li>
<li><b>Báo giá bóc tách</b>: từng tấm ván, phụ kiện, công lắp; chốt rồi mới đặt cọc.</li>
<li><b>Cắt CNC tại xưởng, lắp đặt, nghiệm thu</b>: bảo hành 24 tháng.</li></ol>"""

# ---------------- nhóm GIÁ ----------------
def bao_gia_tu_ao():
    body = f"""<h2 id="van-de">Vì sao hỏi giá tủ quần áo mỗi nơi một kiểu?</h2>
<p>Anh chị hỏi ba nơi thì nhận ba câu trả lời: nơi báo theo m², nơi báo theo bộ, nơi báo "trọn gói" mà không ghi ván gì. Đến lúc làm lại phát sinh: thêm ngăn kéo, thêm gương, đổi bản lề. Nỗi sợ lớn nhất khi đóng tủ quần áo không phải là giá cao, mà là <strong>không biết mình đang trả tiền cho cái gì</strong>.</p>
<h2 id="cach-tinh">Cách tính giá đóng tủ quần áo gỗ MDF theo m² mặt đứng</h2>
<p>Cách minh bạch nhất là tính theo <strong>m² mặt đứng</strong>: chiều rộng × chiều cao mặt tủ. Giá tham khảo tại xưởng VND Home năm 2026: <strong>từ 1.750.000 đ/m²</strong> cho thân MDF chống ẩm, cánh phủ Melamine, bản lề giảm chấn (chưa VAT).</p>
<div class="tw"><table class="tbl"><thead><tr><th>Kích thước tủ (rộng × cao)</th><th>m² mặt đứng</th><th>Giá tham khảo</th></tr></thead><tbody>
<tr><td>1,6 m × 2,4 m (phòng nhỏ)</td><td>3,84 m²</td><td>≈ 6.720.000 đ</td></tr>
<tr><td>2,0 m × 2,6 m</td><td>5,20 m²</td><td>≈ 9.100.000 đ</td></tr>
<tr><td>2,4 m × 2,7 m (kịch trần phòng master)</td><td>6,48 m²</td><td>≈ 11.340.000 đ</td></tr></tbody></table></div>
<p class="small mut">Ví dụ để ước tính nhanh. Giá chính thức theo báo giá bóc tách sau khi đo.</p>
<h2 id="lam-gia-thay-doi">Những thứ làm giá tủ áo thay đổi</h2>
<ul><li><b>Bề mặt cánh</b>: Melamine giá tốt; Laminate cứng hơn; Acrylic bóng gương cao nhất.</li><li><b>Cánh lùa</b>: cần ray và cánh dày hơn nên khác giá cánh mở. Xem <a href="/kien-thuc/tu-quan-ao-canh-lua-hay-canh-mo/">cánh lùa hay cánh mở</a>.</li><li><b>Phụ kiện</b>: ngăn kéo ray giảm chấn, khay chia, gương, đèn LED cảm biến, mỗi thứ một dòng.</li><li><b>Tủ góc chữ L, tủ theo dầm</b>: nhiều chi tiết cắt hơn.</li></ul>
<h2 id="giai-phap">Cách không bị phát sinh</h2>
<p>Yêu cầu báo giá ghi rõ: loại ván và độ dày thân, cánh, hậu; mã màu bề mặt; số bản lề, ray; phụ kiện kèm theo. VND Home bóc tách từ chính bản 3D nên báo giá liệt kê đến từng tấm ván. Giá chỉ đổi khi anh chị đổi thiết kế.</p>
<h2 id="quy-trinh">Quy trình đóng tủ quần áo tại VND Home</h2>{QUY_TRINH}
{act("Muốn biết tủ nhà mình hết bao nhiêu?", "Nhắn Zalo chiều rộng, chiều cao chỗ đặt tủ và ảnh căn phòng. Xưởng gửi giá ước tính trong ngày, đo và dựng 3D miễn phí.")}"""
    faq = [("Giá đóng tủ quần áo gỗ MDF bao nhiêu 1m²?", "Tại VND Home giá tham khảo năm 2026 từ 1.750.000 đ/m² mặt đứng (thân MDF chống ẩm, cánh Melamine, bản lề giảm chấn, chưa VAT)."),
           ("Tủ quần áo 2 m rộng hết bao nhiêu tiền?", "Tủ rộng 2,0 m cao 2,6 m là 5,2 m² mặt đứng, khoảng 9.100.000 đ theo giá tham khảo; giá chính thức theo báo giá sau khi đo."),
           ("Báo giá tủ quần áo có gồm lắp đặt không?", "Chi phí vận chuyển, lắp đặt được ghi rõ trong báo giá trước khi ký hợp đồng.")]
    return art("bao-gia-tu-quan-ao-go-mdf", "Báo giá tủ quần áo gỗ MDF 2026: giá đóng tủ theo m², ví dụ cụ thể | VND Home",
               "Báo giá tủ quần áo gỗ MDF 2026: tự tính giá đóng tủ trong 1 phút",
               "Giá đóng tủ quần áo gỗ MDF 2026 tại Hải Phòng: từ 1.750.000 đ/m² mặt đứng, ví dụ tủ 1,6 m, 2 m, 2,4 m, yếu tố làm giá thay đổi và cách không bị phát sinh.",
               "tu-go", "Tủ quần áo hai cánh vân gỗ ấm", "Cách tính theo m² mặt đứng, ví dụ giá cho từng cỡ tủ và những dòng cần có trong báo giá để không bị phát sinh.", body, faq)

def bao_gia_giuong():
    body = f"""<h2 id="van-de">Giường rẻ thì ọp ẹp, giường đẹp thì không vừa phòng</h2>
<p>Giường mua sẵn giá rẻ hay kêu cót két sau vài tháng; giường đẹp ở showroom thì to quá phòng chung cư, đầu giường không hợp màu tủ áo. Còn hỏi giá đóng giường gỗ thì mỗi nơi báo một kiểu, không rõ phản dày bao nhiêu, có ngăn kéo hay không.</p>
<h2 id="gia">Báo giá giường ngủ gỗ MDF 2026</h2>
<p>Giá tham khảo tại xưởng VND Home: <strong>từ 4.500.000 đ/chiếc</strong> cho giường 1m6 – 1m8, phản MDF 17 mm, đầu giường ốp MDF (chưa VAT).</p>
<div class="tw"><table class="tbl"><thead><tr><th>Tùy chọn</th><th>Ảnh hưởng tới giá</th></tr></thead><tbody>
<tr><td>Giường cơ bản 1m6 – 1m8, đầu giường ốp MDF</td><td>Từ 4.500.000 đ</td></tr>
<tr><td>Ngăn kéo dưới gầm (ray giảm chấn)</td><td>Báo thêm theo số ngăn</td></tr>
<tr><td>Đầu giường bọc nệm, ốp vách kịch trần</td><td>Báo thêm theo m²</td></tr>
<tr><td>Tab đầu giường liền khối, đèn LED</td><td>Báo thêm từng món</td></tr></tbody></table></div>
<h2 id="chon">Chọn giường thế nào cho bền</h2>
<ul><li>Phản dày 17 mm, có thanh đỡ và chân đỡ giữa.</li><li>Giường hộp ngăn kéo hợp phòng nhỏ thiếu chỗ chứa đồ.</li><li>Đầu giường cao 1,0 – 1,2 m tựa lưng thoải mái; cao hơn thì nên ốp thành vách.</li><li>Cùng màu với tủ áo, bàn trang điểm để phòng gọn mắt. Xem <a href="/kien-thuc/mau-giuong-ngu-dep/">mẫu giường ngủ đẹp</a>.</li></ul>
<h2 id="quy-trinh">Quy trình đóng giường tại VND Home</h2>{QUY_TRINH}
{act("Nhận báo giá giường cho phòng nhà mình", "Nhắn Zalo kích thước phòng, cỡ đệm và ảnh hiện trạng. Xưởng tư vấn kiểu giường, gửi giá và bản 3D miễn phí.")}"""
    faq = [("Giá giường ngủ gỗ MDF bao nhiêu?", "Từ 4.500.000 đ/chiếc cho giường 1m6 – 1m8 có đầu giường ốp MDF tại VND Home (giá tham khảo 2026, chưa VAT)."),
           ("Giường có ngăn kéo đắt hơn bao nhiêu?", "Tùy số ngăn và loại ray; báo thêm thành dòng riêng trong báo giá."),
           ("Giường MDF dùng được bao lâu?", "Phản 17 mm, khung và chân đỡ giữa đủ chắc cho sử dụng hằng ngày; bảo hành 24 tháng kết cấu và phụ kiện.")]
    return art("bao-gia-giuong-ngu-go-mdf", "Báo giá giường ngủ gỗ MDF 2026: từ 4,5 triệu, chọn sao cho bền | VND Home",
               "Báo giá giường ngủ gỗ MDF 2026 và cách chọn giường không ọp ẹp",
               "Báo giá giường ngủ gỗ MDF 2026 tại Hải Phòng: từ 4.500.000 đ/chiếc giường 1m6 – 1m8, giá ngăn kéo, đầu giường bọc, cách chọn giường bền.",
               "ngu-2", "Phòng ngủ với giường đầu bọc xám", "Giá giường 1m6 – 1m8, các tùy chọn làm thay đổi giá và cách chọn giường chắc chắn, hợp phòng.", body, faq)

def gia_ban_phan():
    body = f"""<h2 id="van-de">Mua bàn phấn rồi mới thấy chật và thiếu chỗ</h2>
<p>Nhiều chị em mua bàn trang điểm làm sẵn rồi mới thấy: chiếm mất lối đi, gương tối, không có ổ cắm cho máy sấy, mỹ phẩm vẫn bày đầy mặt bàn vì ngăn kéo quá nông. Hỏi giá đóng bàn phấn theo yêu cầu thì không biết so sánh thế nào.</p>
<h2 id="gia-tinh-the-nao">Giá bàn trang điểm gỗ MDF tính theo gì?</h2>
<p>Bàn phấn đóng theo yêu cầu không có một giá cố định, vì mỗi bàn khác nhau ở năm yếu tố:</p>
<ul><li><b>Kích thước</b>: rộng 0,8 m hay 1,2 m, có giá kệ phía trên hay không.</li><li><b>Kiểu</b>: treo tường, đặt góc, hay liền tủ áo (tiết kiệm nhất về diện tích).</li><li><b>Ngăn kéo</b>: số ngăn, ray giảm chấn, khay chia ô mỹ phẩm.</li><li><b>Gương và đèn</b>: gương thường, gương đèn LED, đèn hắt.</li><li><b>Bề mặt</b>: Melamine, Laminate, Acrylic.</li></ul>
<p>Vì vậy VND Home báo giá bàn trang điểm theo <strong>bóc tách sau khi đo</strong>: liệt kê từng tấm ván, ray, gương, đèn. Muốn có giá nhanh, gửi kích thước chỗ đặt và ảnh mẫu bàn anh chị thích qua Zalo để nhận giá ước tính.</p>
<h2 id="giai-phap">Giải pháp cho phòng nhỏ: bàn phấn liền tủ áo</h2>
<p>Đặt hốc bàn phấn giữa hai khoang tủ áo: dùng chung vách, chung màu, không tốn thêm lối đi. Kích thước gợi ý: mặt bàn cao 720 – 760 mm, sâu 400 – 450 mm, gương rộng bằng mặt bàn. Xem thêm <a href="/ban-trang-diem-hai-phong/">bàn trang điểm theo yêu cầu</a>.</p>
<h2 id="quy-trinh">Quy trình đóng bàn trang điểm</h2>{QUY_TRINH}
{act("Gửi ảnh góc phòng, nhận giá bàn phấn", "Nhắn Zalo ảnh vị trí muốn đặt bàn, kích thước và mẫu anh chị thích. Xưởng gửi giá ước tính và bản 3D miễn phí.")}"""
    faq = [("Giá bàn phấn gỗ MDF bao nhiêu?", "Báo giá theo bóc tách sau khi đo vì phụ thuộc kích thước, số ngăn kéo, gương đèn LED, có liền tủ áo hay không. Gửi kích thước qua Zalo 0785 552 222 để nhận giá ước tính."),
           ("Bàn trang điểm chuẩn cao bao nhiêu?", "Mặt bàn cao 720 – 760 mm, sâu 400 – 450 mm, rộng từ 800 mm."),
           ("Có làm bàn phấn kiêm bàn làm việc không?", "Có, chỉ cần mặt bàn sâu hơn (khoảng 500 mm) và chừa ổ cắm cho laptop.")]
    return art("gia-ban-trang-diem-go-mdf", "Giá bàn trang điểm, bàn phấn gỗ MDF: tính theo gì, mẫu cho phòng nhỏ | VND Home",
               "Giá bàn trang điểm gỗ MDF tính theo gì? Giải pháp cho phòng nhỏ",
               "Giá bàn trang điểm, bàn phấn gỗ MDF đóng theo yêu cầu tại Hải Phòng: 5 yếu tố quyết định giá, kích thước chuẩn, mẫu bàn phấn liền tủ áo cho phòng nhỏ.",
               "ngu-5", "Phòng ngủ sáng màu nội thất gỗ", "Năm yếu tố quyết định giá bàn phấn đóng theo yêu cầu, kích thước chuẩn và kiểu bàn liền tủ áo cho phòng nhỏ.", body, faq)

def xuong_gia_re():
    body = f"""<h2 id="van-de">"Giá rẻ" mà phải làm lại thì thành đắt</h2>
<p>Ai cũng muốn tìm xưởng nội thất giá rẻ ở Hải Phòng. Nhưng không ít người nhận bài học đắt: báo giá thấp, đến khi làm thì đổi sang ván thường cho tủ bếp, bản lề không giảm chấn, dán cạnh hở, một mùa nồm là cánh tủ phồng. Tiền sửa còn hơn tiền chênh lúc đầu.</p>
<h2 id="re-that">Rẻ thật đến từ đâu?</h2>
<ul class="checks"><li><b>Mua thẳng tại xưởng</b>: không qua showroom, không qua trung gian.</li><li><b>Cắt CNC, xếp tấm tối ưu</b>: phần mềm xếp chi tiết lên khổ ván 1220 × 2440 mm, ít hao hụt.</li><li><b>Dùng đúng ván đúng chỗ</b>: MDF chống ẩm cho bếp, nhà tắm; MDF thường cho phòng khô, không cần dùng ván đắt khắp nhà.</li><li><b>Làm đồng bộ một lần</b>: một chuyến đo, một chuyến chở, một đội lắp.</li></ul>
<h2 id="re-gia">Dấu hiệu "rẻ giả"</h2>
<ul><li>Báo giá trọn gói không ghi loại ván, độ dày, bề mặt, hãng phụ kiện.</li><li>Không có bản 3D, chỉ đưa ảnh mẫu trên mạng.</li><li>Không có xưởng để đến xem, không có pháp nhân xuất hóa đơn.</li><li>Đòi đặt cọc cao trước khi có thiết kế.</li></ul>
<p>Đọc thêm <a href="/kien-thuc/kinh-nghiem-chon-xuong-noi-that/">8 điều kiểm tra khi chọn xưởng</a>.</p>
<h2 id="giai-phap">Giá xưởng ở VND Home</h2>
<p>Giá tham khảo 2026 (chưa VAT): tủ quần áo từ 1.750.000 đ/m² mặt đứng, kệ tivi từ 1.250.000 đ/mét dài, giường từ 4.500.000 đ/chiếc. Tủ bếp, vách ốp báo theo bóc tách. Xem <a href="/bang-gia-noi-that/">bảng giá đầy đủ</a>.</p>
<h2 id="quy-trinh">Quy trình làm việc</h2>{QUY_TRINH}
{act("Muốn tiết kiệm mà không phải làm lại?", "Nhắn Zalo ảnh và kích thước căn nhà. Xưởng tư vấn chỗ nào nên dùng ván tốt, chỗ nào tiết kiệm được, gửi báo giá bóc tách miễn phí.")}"""
    faq = [("Xưởng nội thất giá rẻ ở Hải Phòng nên chọn thế nào?", "Chọn nơi có xưởng thật, báo giá ghi rõ ván, bề mặt, phụ kiện, có bản 3D trước khi cọc và có pháp nhân xuất hóa đơn. Giá rẻ bền vững đến từ mua thẳng tại xưởng và cắt CNC ít hao hụt."),
           ("Tiết kiệm chi phí nội thất bằng cách nào?", "Dùng MDF chống ẩm cho bếp và nhà tắm, MDF thường cho phòng khô; làm đồng bộ một lần; chọn cánh Melamine thay Acrylic ở chỗ ít nhìn thấy."),
           ("Xưởng VND Home ở đâu?", "Ở Kiến Hưng, Kiến Thụy, Hải Phòng; mở cửa 8:00 – 17:30. Gọi 0785 552 222.")]
    return art("xuong-noi-that-gia-re-hai-phong", "Xưởng nội thất giá rẻ Hải Phòng: rẻ thật và rẻ giả khác nhau thế nào | VND Home",
               "Xưởng nội thất giá rẻ Hải Phòng: rẻ thật đến từ đâu, rẻ giả nhận ra thế nào?",
               "Tìm xưởng nội thất giá rẻ tại Hải Phòng: giá rẻ thật đến từ mua tận xưởng, cắt CNC ít hao hụt; dấu hiệu báo giá rẻ giả; giá tham khảo 2026.",
               "bep-1", "Bếp chữ L cánh xám bóng", "Giá rẻ thật đến từ mua thẳng tại xưởng và cắt CNC ít hao hụt. Đây là cách nhận ra báo giá rẻ giả trước khi đặt cọc.", body, faq)

# ---------------- nhóm MẪU ----------------
def mau_tu_ao():
    body = f"""<h2 id="van-de">Xem cả trăm mẫu tủ áo mà vẫn chưa chọn được</h2>
<p>Lướt mạng thấy mẫu nào cũng đẹp, nhưng đến khi đặt thì băn khoăn: mẫu này có hợp phòng nhà mình không, có đủ chỗ treo đồ không, màu này về nhà có bị tối không. Ảnh mẫu đẹp nhất cũng không cho biết tủ có vừa cái dầm trần nhà anh chị.</p>
<h2 id="mau">6 mẫu tủ quần áo hiện đại dễ ứng dụng</h2>
<h3>1. Tủ kịch trần cánh trơn, tay nắm âm</h3><p>Mặt tủ phẳng liền một khối, không lộ tay nắm. Hợp phòng nhỏ vì nhìn như một bức tường, không rối mắt.</p>
{fig("tu-go", "Tủ quần áo vân gỗ ấm, ngăn kéo dưới")}
<h3>2. Tủ cánh kính khung nhôm, đèn LED</h3><p>Phần trên cánh kính để trưng túi, áo vest; phần dưới cánh gỗ che đồ. Đèn LED cảm biến bật khi mở cánh.</p>
<h3>3. Tủ cánh lùa cho phòng hẹp</h3><p>Không tốn lối mở cánh, hợp phòng có giường sát tủ. Xem <a href="/kien-thuc/tu-quan-ao-canh-lua-hay-canh-mo/">cánh lùa hay cánh mở</a>.</p>
<h3>4. Tủ áo liền bàn trang điểm</h3><p>Hốc bàn phấn giữa hai khoang tủ, tiết kiệm diện tích cho phòng master chung cư.</p>
<h3>5. Tủ góc chữ L</h3><p>Tận dụng góc phòng, chứa được gấp rưỡi tủ thẳng cùng chiều dài tường.</p>
<h3>6. Tủ hai màu: trắng và vân gỗ</h3><p>Thân trắng cho phòng sáng, điểm xuyết cánh vân gỗ cho ấm. Kiểu phối màu an toàn, khó lỗi mốt.</p>
{fig("ngu-3", "Phòng ngủ tông tối, tủ và đầu giường đồng bộ")}
<h2 id="giai-phap">Cách chọn mẫu đúng cho phòng nhà mình</h2>
<ul class="checks"><li>Phòng dưới 12 m²: cánh trơn, màu sáng, kịch trần, tay nắm âm</li><li>Hai vợ chồng: chia khoang riêng, mỗi người ít nhất 0,8 – 1 m treo đồ</li><li>Nhiều váy, áo dài: khoang treo dài cao 1,4 – 1,6 m</li><li>Không chọn mẫu qua ảnh: xem trên bản 3D đúng kích thước phòng</li></ul>
<p>Giá tham khảo: tủ quần áo MDF từ 1.750.000 đ/m² mặt đứng. Xem <a href="/kien-thuc/bao-gia-tu-quan-ao-go-mdf/">cách tự tính giá tủ áo</a>.</p>
<h2 id="quy-trinh">Từ mẫu trên mạng đến tủ trong nhà</h2>{QUY_TRINH}
{act("Thích mẫu nào, gửi ngay cho xưởng", "Gửi ảnh mẫu tủ anh chị thích kèm ảnh phòng qua Zalo. Xưởng dựng 3D mẫu đó đúng kích thước phòng nhà mình, miễn phí.")}"""
    faq = [("Mẫu tủ quần áo nào hợp phòng nhỏ?", "Tủ kịch trần cánh trơn màu sáng, tay nắm âm, hoặc cánh lùa nếu phòng hẹp lối đi."),
           ("Có làm theo mẫu tủ trên mạng được không?", "Được. Gửi ảnh mẫu qua Zalo, xưởng dựng 3D theo kích thước phòng thực tế để anh chị xem trước khi làm."),
           ("Tủ áo hiện đại nên chọn màu gì?", "Trắng, kem, xám nhạt cho phòng nhỏ; vân gỗ sồi, óc chó cho cảm giác ấm. Có thể phối hai màu thân và cánh.")]
    return art("mau-tu-quan-ao-dep-hien-dai", "Mẫu tủ quần áo đẹp, hiện đại 2026: 6 kiểu và cách chọn cho phòng nhà mình | VND Home",
               "6 mẫu tủ quần áo đẹp, hiện đại và cách chọn đúng cho phòng nhà mình",
               "Mẫu tủ quần áo đẹp, hiện đại 2026: tủ kịch trần, cánh kính, cánh lùa, liền bàn trang điểm, tủ góc chữ L. Cách chọn mẫu theo diện tích phòng và giá tham khảo.",
               "tu-go", "Tủ quần áo vân gỗ ấm", "Sáu kiểu tủ áo dễ ứng dụng cho chung cư và nhà phố, kèm cách chọn mẫu theo diện tích phòng thay vì chọn theo ảnh.", body, faq)

def mau_master():
    body = f"""<h2 id="van-de">Phòng master rộng nhất nhà mà vẫn thấy bừa</h2>
<p>Phòng ngủ master thường có giường to, tủ áo cho hai người, bàn trang điểm, có khi thêm góc làm việc. Đồ mua mỗi nơi một món, mỗi món một màu, nên phòng rộng mà vẫn rối. Vợ muốn bàn phấn, chồng muốn chỗ để laptop, ai cũng thiếu chỗ cất đồ.</p>
<h2 id="mau">Mẫu phòng ngủ master gợi ý</h2>
<h3>Master tông ấm: vân gỗ và vải bọc</h3><p>Vách đầu giường ốp gỗ kịch trần, giường đầu bọc nệm, đèn hắt vàng. Cảm giác như khách sạn.</p>
{fig("ngu-3", "Phòng master tông tối, đầu giường bọc")}
<h3>Master hiện đại tối giản: trắng, kem, xám</h3><p>Tủ áo cánh trơn kịch trần liền bàn trang điểm, giường thấp, ít chi tiết. Hợp căn hộ chung cư.</p>
{fig("ngu-1", "Phòng ngủ có vách ốp tối màu")}
<h3>Master có góc làm việc</h3><p>Bàn làm việc nối dài từ bàn trang điểm hoặc đặt cạnh cửa sổ; giá sách treo phía trên.</p>
<h2 id="giai-phap">Công thức một phòng master gọn và sang</h2>
<ul class="checks"><li>Một vật liệu chủ đạo cho tủ, giường, vách: cả phòng liền mạch</li><li>Tủ áo kịch trần chia khoang riêng cho vợ và chồng</li><li>Bàn trang điểm liền tủ áo, gương đèn LED</li><li>Vách đầu giường làm điểm nhấn, chừa ổ cắm hai bên tab</li><li>Đèn hắt trần, đèn đầu giường riêng từng bên</li></ul>
<p>Gợi ý ngân sách: tủ áo từ 1.750.000 đ/m² mặt đứng, giường từ 4.500.000 đ/chiếc; vách ốp, bàn trang điểm báo theo bóc tách. Xem <a href="/bang-gia-noi-that/">bảng giá</a>.</p>
<h2 id="quy-trinh">Làm phòng master với VND Home</h2>{QUY_TRINH}
{act("Muốn xem phòng master nhà mình trên 3D?", "Gửi mặt bằng hoặc ảnh phòng qua Zalo. Xưởng đo và dựng 3D cả phòng master, kèm báo giá từng món, miễn phí.")}"""
    faq = [("Phòng ngủ master gồm những đồ gì?", "Thường gồm giường lớn, tủ áo kịch trần, bàn trang điểm, tab đầu giường, có thể thêm vách ốp đầu giường và góc làm việc."),
           ("Phòng master nên chọn màu gì?", "Tông ấm (vân gỗ, nâu, kem) cho cảm giác thư giãn; tông sáng (trắng, xám nhạt) cho căn hộ nhỏ, ít nắng."),
           ("Làm nội thất phòng master mất bao lâu?", "Thường 5 – 10 ngày làm việc từ khi chốt 3D và đặt cọc, tùy khối lượng.")]
    return art("mau-phong-ngu-master-dep", "Mẫu phòng ngủ master đẹp: 3 phong cách và công thức bố trí | VND Home",
               "Mẫu phòng ngủ master đẹp: 3 phong cách và công thức để phòng gọn, sang",
               "Mẫu phòng ngủ master đẹp cho chung cư, nhà phố: tông ấm vân gỗ, hiện đại tối giản, có góc làm việc. Công thức bố trí tủ áo, giường, bàn trang điểm và gợi ý ngân sách.",
               "ngu-3", "Phòng master tông tối", "Ba phong cách phòng master dễ làm bằng gỗ MDF và công thức bố trí để phòng rộng không bị bừa.", body, faq)

def mau_ngu_hien_dai():
    body = f"""<h2 id="van-de">"Hiện đại" mà làm xong lại thấy lạnh, trống</h2>
<p>Nhiều người chọn phong cách hiện đại vì thấy gọn, nhưng làm xong phòng toàn màu trắng, thiếu điểm nhấn, nhìn như phòng khách sạn bình dân. Ngược lại, có phòng nhồi quá nhiều chi tiết lại thành rối.</p>
<h2 id="dac-diem">Phòng ngủ hiện đại đẹp có gì?</h2>
<ul><li><b>Đường nét thẳng, mặt phẳng</b>: cánh trơn, tay nắm âm hoặc nẹp nhôm mảnh.</li><li><b>Hai đến ba màu</b>: một màu nền sáng, một màu gỗ ấm, một màu nhấn (xám than, xanh rêu).</li><li><b>Ánh sáng nhiều lớp</b>: đèn trần, đèn hắt, đèn đầu giường.</li><li><b>Đồ ít mà đủ chỗ cất</b>: tủ kịch trần, giường ngăn kéo.</li></ul>
{fig("ngu-4", "Phòng ngủ hiện đại tối giản có cây xanh")}
<h2 id="mau">Ba mẫu phòng ngủ hiện đại dễ làm</h2>
<h3>Trắng – gỗ sồi</h3><p>Tủ trắng, giường và tab vân sồi. An toàn, sáng, hợp phòng nhỏ.</p>
<h3>Xám – óc chó</h3><p>Cánh tủ xám nhạt, vách đầu giường vân óc chó, đèn hắt vàng. Sang hơn, hợp phòng master.</p>
<h3>Kem – xanh rêu</h3><p>Nền kem, một mảng vách hoặc cánh tủ xanh rêu làm điểm nhấn. Trẻ trung.</p>
{fig("ngu-2", "Phòng ngủ giường đầu bọc xám, tab gỗ sáng")}
<h2 id="giai-phap">Để phòng hiện đại không bị lạnh</h2>
<ul class="checks"><li>Luôn có ít nhất một vật liệu vân gỗ</li><li>Đèn ánh vàng ấm 3000K ở đầu giường</li><li>Vải: rèm, đầu giường bọc để mềm phòng</li><li>Xem màu trên bản 3D trước khi chốt</li></ul>
<p>Xem thêm <a href="/kien-thuc/phong-cach-noi-that-hien-dai/">phong cách nội thất hiện đại</a> và <a href="/kien-thuc/noi-that-phong-ngu-nho-chung-cu/">phòng ngủ nhỏ chung cư</a>.</p>
<h2 id="quy-trinh">Làm phòng ngủ hiện đại với VND Home</h2>{QUY_TRINH}
{act("Chọn phối màu phòng ngủ trên 3D", "Nhắn Zalo ảnh phòng và mẫu anh chị thích. Xưởng dựng 3D với 2 – 3 phương án màu để anh chị so sánh, miễn phí.")}"""
    faq = [("Phòng ngủ hiện đại nên dùng màu gì?", "Một màu nền sáng (trắng, kem), một màu gỗ ấm (sồi, óc chó) và một màu nhấn (xám than, xanh rêu)."),
           ("Phòng ngủ hiện đại có hợp phòng nhỏ không?", "Rất hợp, vì đường nét gọn, cánh trơn và màu sáng làm phòng trông rộng hơn."),
           ("Làm phòng ngủ hiện đại bằng gỗ MDF được không?", "Được. MDF phủ Melamine, Laminate có nhiều màu trơn và vân gỗ, cắt CNC cho mặt phẳng, cạnh thẳng đúng tinh thần hiện đại.")]
    return art("mau-phong-ngu-hien-dai", "Mẫu phòng ngủ hiện đại đẹp: 3 cách phối màu không bị lạnh | VND Home",
               "Mẫu phòng ngủ hiện đại đẹp: 3 cách phối màu để phòng gọn mà không lạnh",
               "Mẫu phòng ngủ hiện đại đẹp cho chung cư, nhà phố: đặc điểm phong cách hiện đại, 3 cách phối màu trắng – sồi, xám – óc chó, kem – xanh rêu, mẹo để phòng không bị lạnh.",
               "ngu-4", "Phòng ngủ hiện đại tối giản", "Đặc điểm của phòng ngủ hiện đại đẹp, ba cách phối màu dễ làm bằng gỗ MDF và mẹo để phòng gọn mà vẫn ấm.", body, faq)

def mau_giuong():
    body = f"""<h2 id="van-de">Giường đẹp trên ảnh, về phòng lại vướng</h2>
<p>Giường là món to nhất phòng ngủ. Chọn sai kích thước thì kẹt lối đi, không mở được cánh tủ; chọn đầu giường quá cao, quá cầu kỳ thì phòng nặng nề. Còn giường không có chỗ chứa đồ thì chăn màn trái mùa không biết để đâu.</p>
<h2 id="mau">5 mẫu giường ngủ đẹp, dễ ứng dụng</h2>
<h3>1. Giường đầu bọc nệm</h3><p>Tựa lưng êm, hợp người hay đọc sách trên giường. Màu xám, be dễ phối.</p>
{fig("ngu-2", "Giường đầu bọc xám, tab đầu giường gỗ sáng")}
<h3>2. Giường hộp có ngăn kéo</h3><p>Hai hoặc bốn ngăn kéo dưới gầm, cứu tinh cho phòng chung cư thiếu chỗ cất đồ.</p>
<h3>3. Giường thấp kiểu Nhật</h3><p>Phản thấp, đầu giường mảnh. Phòng trông cao và thoáng hơn.</p>
<h3>4. Giường liền vách ốp đầu giường kịch trần</h3><p>Vách gỗ chạy hết tường, tab đầu giường treo, đèn hắt. Kiểu khách sạn cho phòng master.</p>
<h3>5. Giường tầng, giường có bàn học cho trẻ em</h3><p>Tận dụng chiều cao phòng, có lan can và cầu thang chắc chắn.</p>
<h2 id="giai-phap">Chọn giường theo phòng</h2>
<div class="tw"><table class="tbl"><thead><tr><th>Phòng</th><th>Cỡ giường nên chọn</th><th>Kiểu nên chọn</th></tr></thead><tbody>
<tr><td>Dưới 10 m²</td><td>1m4 – 1m6</td><td>Giường hộp ngăn kéo, đầu giường thấp</td></tr>
<tr><td>10 – 14 m²</td><td>1m6 – 1m8</td><td>Đầu giường bọc hoặc ốp</td></tr>
<tr><td>Master trên 14 m²</td><td>1m8 – 2m</td><td>Vách ốp kịch trần, tab treo</td></tr></tbody></table></div>
<p>Chừa lối đi ít nhất 60 cm quanh giường. Giá tham khảo giường MDF 1m6 – 1m8 từ 4.500.000 đ/chiếc. Xem <a href="/kien-thuc/bao-gia-giuong-ngu-go-mdf/">báo giá giường ngủ</a>.</p>
<h2 id="quy-trinh">Đóng giường theo mẫu anh chị thích</h2>{QUY_TRINH}
{act("Gửi mẫu giường, xưởng làm vừa phòng nhà mình", "Nhắn Zalo ảnh mẫu giường và kích thước phòng. Xưởng dựng 3D cả phòng để anh chị thấy giường đặt vào có vướng không.")}"""
    faq = [("Giường ngủ đẹp cho phòng nhỏ là kiểu nào?", "Giường hộp có ngăn kéo, đầu giường thấp, màu sáng; cỡ 1m4 – 1m6 với phòng dưới 10 m²."),
           ("Có đóng giường theo mẫu trên mạng không?", "Có. Gửi ảnh mẫu qua Zalo, xưởng chỉnh kích thước theo đệm và phòng nhà anh chị."),
           ("Giường tầng cho bé có an toàn không?", "Giường tầng cần lan can cao, cầu thang bậc rộng, bắt vít tường; xưởng thiết kế theo chiều cao trần và tuổi của bé.")]
    return art("mau-giuong-ngu-dep", "Mẫu giường ngủ đẹp: 5 kiểu và cách chọn cỡ giường theo phòng | VND Home",
               "5 mẫu giường ngủ đẹp và cách chọn cỡ giường không vướng phòng",
               "Mẫu giường ngủ đẹp 2026: giường đầu bọc, giường hộp ngăn kéo, giường thấp kiểu Nhật, giường liền vách ốp, giường tầng. Bảng chọn cỡ giường theo diện tích phòng.",
               "ngu-2", "Giường đầu bọc xám", "Năm kiểu giường dễ ứng dụng và bảng chọn cỡ giường theo diện tích phòng để không bị vướng lối đi.", body, faq)

def mau_be_gai():
    body = f"""<h2 id="van-de">Phòng bé gái đẹp lúc 5 tuổi, đến 10 tuổi phải làm lại</h2>
<p>Bố mẹ thường chọn phòng toàn màu hồng, giường hình lâu đài, giấy dán hoạt hình. Vài năm sau bé lớn, đòi đổi, cả bộ nội thất phải bỏ. Phòng trẻ em còn cần an toàn: góc bo tròn, tủ bắt chặt tường, ván ít phát thải.</p>
<h2 id="giai-phap">Nguyên tắc phòng bé gái "lớn cùng con"</h2>
<ul class="checks"><li><b>Nội thất màu trung tính</b> (trắng, kem, gỗ sáng), màu hồng, tím, mint đưa vào rèm, chăn, giấy dán: dễ đổi khi bé lớn</li><li><b>Giường đơn 1m2</b> hoặc giường tầng nếu có hai bé; tránh kiểu dáng quá trẻ con</li><li><b>Bàn học dài liền giá sách</b>, đủ chỗ khi bé lên cấp hai</li><li><b>Tủ áo có thanh treo hạ thấp</b> để bé tự lấy đồ, sau nâng lên được</li><li><b>An toàn</b>: bo góc, ray giảm chấn chống kẹp tay, tủ bắt vít tường, ván đạt chuẩn phát thải thấp</li></ul>
<h2 id="mau">Ba mẫu phòng ngủ bé gái</h2>
<h3>Trắng – hồng phấn</h3><p>Nội thất trắng, đầu giường bọc hồng phấn có thể thay vỏ, đèn ngủ mềm.</p>
{fig("ngu-5", "Phòng ngủ sáng màu nội thất gỗ")}
<h3>Gỗ sáng – xanh mint</h3><p>Ấm và tươi, hợp cả bé lớn. Mảng tường xanh mint sau giường.</p>
<h3>Giường tầng cho hai chị em</h3><p>Tầng dưới kéo ra, có ngăn kéo; tận dụng diện tích cho bàn học đôi.</p>
<h2 id="quy-trinh">Làm phòng cho bé với VND Home</h2>{QUY_TRINH}
{act("Dựng 3D phòng bé trước khi làm", "Nhắn Zalo ảnh phòng, tuổi của bé và màu bé thích. Xưởng dựng 3D phương án dùng được nhiều năm, miễn phí.")}"""
    faq = [("Phòng ngủ bé gái nên chọn màu gì?", "Nội thất màu trung tính như trắng, kem, gỗ sáng; màu bé thích (hồng, tím, mint) đưa vào rèm, chăn, mảng tường để dễ đổi khi bé lớn."),
           ("Nội thất phòng trẻ em cần lưu ý an toàn gì?", "Bo góc, ray giảm chấn chống kẹp tay, tủ cao bắt vít vào tường, ván đạt chuẩn phát thải thấp và không có cạnh sắc."),
           ("Có làm giường tầng cho hai bé không?", "Có, giường tầng có lan can, cầu thang chắc chắn, thiết kế theo chiều cao trần.")]
    return art("mau-phong-ngu-be-gai", "Mẫu phòng ngủ bé gái đẹp, an toàn, dùng được nhiều năm | VND Home",
               "Mẫu phòng ngủ bé gái đẹp, an toàn và không phải làm lại khi con lớn",
               "Mẫu phòng ngủ bé gái: nguyên tắc chọn màu lớn cùng con, giường, bàn học, tủ áo an toàn, 3 mẫu phối màu trắng – hồng phấn, gỗ – mint, giường tầng hai chị em.",
               "ngu-5", "Phòng ngủ sáng màu cho bé", "Nguyên tắc làm phòng bé gái vừa đẹp vừa an toàn, dùng được từ mẫu giáo đến cấp hai mà không phải làm lại.", body, faq)

def phong_cach_hien_dai():
    body = f"""<h2 id="van-de">Ai cũng nói "làm hiện đại", nhưng hiện đại là gì?</h2>
<p>Đến khi làm việc với thợ, chủ nhà nói "làm hiện đại", thợ hiểu một kiểu, nhà thiết kế hiểu một kiểu. Kết quả là phòng khách hiện đại, phòng ngủ tân cổ điển, bếp lại kiểu khác. Không có ngôn ngữ chung thì rất khó ra một căn nhà đồng bộ.</p>
<h2 id="dac-diem">5 đặc điểm nhận diện phong cách nội thất hiện đại</h2>
<ol><li><b>Đường thẳng, mặt phẳng</b>: ít phào chỉ, ít hoa văn.</li><li><b>Màu trung tính làm nền</b>: trắng, kem, xám; thêm một màu gỗ và một màu nhấn.</li><li><b>Công năng trước</b>: tủ kịch trần, đồ âm tường, cất đồ kín.</li><li><b>Vật liệu công nghiệp</b>: gỗ MDF phủ Melamine, Laminate, Acrylic; kính, kim loại mảnh.</li><li><b>Ánh sáng</b>: đèn âm trần, đèn hắt, LED trong tủ.</li></ol>
{fig("khach-5", "Phòng khách vách tivi đá trắng, tủ kệ âm tường")}
<h2 id="bien-the">Các nhánh của phong cách hiện đại</h2>
<ul><li><b>Tối giản (Minimalism)</b>: ít đồ nhất, màu trắng, mặt trơn.</li><li><b>Bắc Âu (Scandinavian)</b>: gỗ sáng, trắng, vải, cây xanh.</li><li><b>Japandi</b>: gỗ tự nhiên, đường nét mộc, màu đất.</li><li><b>Hiện đại sang trọng</b>: Acrylic bóng, vân đá, nẹp kim loại vàng.</li></ul>
{fig("khach-2", "Phòng khách sáng, vật liệu gỗ")}
<h2 id="giai-phap">Vì sao gỗ MDF hợp phong cách hiện đại?</h2>
<p>MDF có bề mặt phẳng mịn, phủ được hàng trăm màu trơn và vân gỗ, cắt CNC cho cạnh thẳng tắp: đúng thứ phong cách hiện đại cần. Giá lại hợp lý hơn gỗ tự nhiên nhiều. Xem <a href="/kien-thuc/go-mdf-chong-am-la-gi/">MDF chống ẩm là gì</a> và <a href="/kien-thuc/mau-phong-ngu-hien-dai/">mẫu phòng ngủ hiện đại</a>.</p>
<h2 id="quy-trinh">Làm cả căn theo một phong cách</h2>{QUY_TRINH}
{act("Muốn cả căn nhà một phong cách?", "Gửi mặt bằng và vài ảnh phong cách anh chị thích qua Zalo. Xưởng dựng 3D cả căn đồng bộ, kèm báo giá từng phòng, miễn phí.")}"""
    faq = [("Phong cách nội thất hiện đại là gì?", "Là phong cách dùng đường nét thẳng, mặt phẳng, màu trung tính, đề cao công năng và ánh sáng; ít phào chỉ, hoa văn."),
           ("Phong cách hiện đại khác tối giản thế nào?", "Tối giản là một nhánh của hiện đại, tiết chế tối đa số đồ và màu sắc. Hiện đại nói chung cho phép thêm vân gỗ, màu nhấn, chi tiết kim loại."),
           ("Làm nội thất hiện đại bằng gỗ công nghiệp có đẹp không?", "Đẹp, vì MDF phủ Melamine, Laminate, Acrylic cho mặt phẳng, nhiều màu, cạnh thẳng, đúng tinh thần hiện đại và giá hợp lý.")]
    return art("phong-cach-noi-that-hien-dai", "Phong cách nội thất hiện đại là gì? 5 đặc điểm và cách làm bằng gỗ MDF | VND Home",
               "Phong cách nội thất hiện đại: 5 đặc điểm nhận diện và cách làm đồng bộ cả căn",
               "Phong cách nội thất hiện đại là gì: 5 đặc điểm, các nhánh tối giản, Bắc Âu, Japandi, hiện đại sang trọng; vì sao gỗ MDF hợp phong cách hiện đại; cách làm đồng bộ cả căn.",
               "khach-5", "Phòng khách hiện đại vách tivi", "Năm đặc điểm để nói cùng một ngôn ngữ với thợ, các nhánh phổ biến và cách làm cả căn nhà đồng bộ một phong cách.", body, faq)

# ---------------- B2B ----------------
def kts_tim_xuong():
    body = f"""<h2 id="van-de">Mất khách vì xưởng, không phải vì thiết kế</h2>
<p>Với kiến trúc sư và nhà thiết kế nội thất, rủi ro lớn nhất nằm ở khâu thi công: xưởng làm sai bản vẽ, tự đổi chi tiết cho dễ làm, màu ván lệch mẫu, chậm tiến độ. Chủ nhà không phân biệt được lỗi của ai, họ chỉ nhớ "thiết kế của anh làm ra không giống". Tệ hơn, có xưởng tự liên hệ chủ nhà để báo giá riêng.</p>
<h2 id="tieu-chi">7 điều kiểm tra trước khi giao bản vẽ cho xưởng</h2>
<ol><li><b>Xưởng có tự bóc tách được từ file không?</b> Nhận DWG, SketchUp, PDF và ra được danh sách tấm, không bắt anh chị vẽ lại.</li><li><b>Máy cắt gì?</b> CNC cho sai số nhỏ và lỗ khoan đúng vị trí; cưa bàn thủ công khó giữ chuẩn.</li><li><b>Có đo kiểm hiện trạng trước khi cắt?</b> Bản vẽ đúng nhưng tường lệch vẫn hở.</li><li><b>Mọi thay đổi có qua anh chị duyệt?</b> Cần ghi vào hợp đồng hợp tác.</li><li><b>Cam kết bảo mật khách hàng</b>: làm việc qua đầu mối nhà thiết kế.</li><li><b>Có mẫu ván, phụ kiện thật để duyệt</b>, đúng hãng chỉ định.</li><li><b>Pháp nhân, hóa đơn, bảo hành</b> rõ ràng.</li></ol>
<h2 id="giai-phap">VND Home làm việc với nhà thiết kế thế nào</h2>
<p>Xưởng ở Kiến Thụy, Hải Phòng, có máy CNC router 4 đầu, bàn 2500 × 1300 mm. Nhận hồ sơ thiết kế, bóc tách, gửi báo giá xưởng riêng cho nhà thiết kế, đo kiểm công trình, sản xuất và lắp theo lịch của anh chị. Pháp nhân: {LEGAL}, mã số doanh nghiệp {MST}.</p>
<h2 id="quy-trinh">Quy trình hợp tác</h2>
<ol><li>Gửi hồ sơ qua Zalo hoặc email.</li><li>Xưởng bóc tách, gửi báo giá xưởng cho nhà thiết kế.</li><li>Đo kiểm hiện trạng, báo chỗ lệch.</li><li>Duyệt mẫu ván, phụ kiện.</li><li>Sản xuất, cập nhật tiến độ bằng ảnh.</li><li>Lắp đặt, nghiệm thu, bảo hành 24 tháng.</li></ol>
<p>Chi tiết ở trang <a href="/hop-tac-kien-truc-su/">hợp tác cho kiến trúc sư, nhà thiết kế</a>.</p>
{act("Gửi thử một bản vẽ", "Gửi một hạng mục bất kỳ (tủ bếp, tủ áo, vách) qua Zalo. Xưởng bóc tách và gửi báo giá xưởng để anh chị đánh giá trước khi hợp tác lâu dài.")}"""
    faq = [("Kiến trúc sư ở Hải Phòng tìm xưởng gia công nội thất ở đâu?", "Có thể liên hệ xưởng VND Home ở Kiến Thụy, Hải Phòng: nhận gia công nội thất MDF theo bản vẽ, cắt CNC, báo giá xưởng riêng cho nhà thiết kế. Gọi 0785 552 222."),
           ("Xưởng có giữ bí mật khách của nhà thiết kế không?", "Có. VND Home làm việc qua đầu mối nhà thiết kế chỉ định, không tự liên hệ chủ đầu tư ngoài thỏa thuận."),
           ("Nhận file bản vẽ định dạng nào?", "PDF, DWG/DXF, SketchUp hoặc phối cảnh kèm kích thước.")]
    return art("kien-truc-su-tim-xuong-gia-cong-noi-that", "Kiến trúc sư tìm xưởng gia công nội thất Hải Phòng: 7 điều cần kiểm tra | VND Home",
               "Kiến trúc sư, nhà thiết kế tìm xưởng gia công nội thất: 7 điều kiểm tra để không mất khách",
               "Kinh nghiệm cho kiến trúc sư, nhà thiết kế ở Hải Phòng khi tìm xưởng gia công nội thất hợp tác thi công: 7 tiêu chí, cách giữ đúng bản vẽ, bảo mật khách hàng.",
               "thiet-ke", "Bản vẽ kỹ thuật trên bàn", "Bảy tiêu chí chọn xưởng hợp tác để công trình ra đúng bản vẽ, đúng tiến độ và khách hàng vẫn là của anh chị.", body, faq)

def mau_tu_giay():
    body = f"""<h2 id="van-de">Cửa nhà lúc nào cũng ngổn ngang giày dép</h2>
<p>Nhà bốn người đã có hơn hai chục đôi giày dép, chưa kể ủng, dép đi mưa, giày thể thao của con. Tủ giày mua sẵn chỉ cao ngang hông, chứa được mười đôi là đầy, phần còn lại nằm la liệt ở cửa. Mở cửa ra là khách nhìn thấy ngay, mùa nồm lại thêm mùi ẩm. Ở chung cư Hải Phòng, sảnh vào thường chỉ rộng 1 – 1,2 m nên càng khó đặt tủ to.</p>
<h2 id="mau">5 mẫu tủ giày đẹp cho chung cư và nhà phố</h2>
<h3>1. Tủ giày âm tường kịch trần</h3><p>Chạy từ sàn lên trần, sâu 350 mm, chứa 30 – 50 đôi tùy chiều rộng. Cánh trơn cùng màu tường nên sảnh nhìn rộng hơn. Xem <a href="/san-pham/tu-giay/tu-giay-am-tuong/">tủ giày âm tường</a>.</p>
<h3>2. Tủ giày có ghế ngồi</h3><p>Giữa tủ để một hốc ngồi cao 450 mm để xỏ giày, phía trên có móc treo áo khoác, túi xách. Hợp nhà có người già và trẻ nhỏ. Xem <a href="/san-pham/tu-giay/tu-giay-co-ghe-ngoi/">tủ giày có ghế ngồi</a>.</p>
<h3>3. Tủ giày cánh lật mỏng</h3><p>Chỉ sâu 170 – 240 mm, giày đứng nghiêng trong ngăn lật. Đây là cứu tinh cho hành lang hẹp. Xem <a href="/san-pham/tu-giay/tu-giay-canh-lat/">tủ giày cánh lật</a>.</p>
<h3>4. Tủ giày kết hợp gương toàn thân</h3><p>Một cánh tủ gắn gương soi, ra khỏi nhà chỉnh trang ngay ở cửa, sảnh hẹp cũng thoáng hơn.</p>
<h3>5. Tủ giày treo, hở chân</h3><p>Tủ treo cách sàn 150 – 200 mm, phía dưới để dép đi hằng ngày, có thể gắn đèn hắt dưới gầm. Lau sàn dễ, nhìn nhẹ nhàng.</p>
{fig("ke-1", "Tủ treo vân gỗ sồi gọn gàng")}
<h2 id="kich-thuoc">Kích thước tủ giày nên nhớ</h2>
<div class="tw"><table class="tbl"><thead><tr><th>Kiểu</th><th>Độ sâu</th><th>Khoảng cách đợt</th></tr></thead><tbody>
<tr><td>Đợt phẳng</td><td>350 – 400 mm</td><td>150 – 180 mm (giày thường), 350 – 450 mm (bốt, ủng)</td></tr>
<tr><td>Đợt nghiêng</td><td>300 – 350 mm</td><td>180 – 200 mm</td></tr>
<tr><td>Cánh lật mỏng</td><td>170 – 240 mm</td><td>Theo bộ ngăn lật</td></tr></tbody></table></div>
<h2 id="giai-phap">Để tủ giày không bị ẩm mốc, hôi mùi</h2>
<ul class="checks"><li>Dùng MDF chống ẩm lõi xanh, dán cạnh kín, nhất là tấm đáy sát sàn</li><li>Chừa khe thoáng ở chân và nóc, hoặc khoét lỗ thoáng, cánh nan</li><li>Đợt có khe hở phía sau cho không khí lưu thông</li><li>Có một khoang riêng cho giày ướt, ủng đi mưa</li><li>Đặt sẵn ổ điện nếu muốn gắn máy sấy giày, đèn cảm biến</li></ul>
<p>Hải Phòng nồm ẩm và gần biển nên những chi tiết này quan trọng hơn ở nhiều nơi khác. Xem thêm <a href="/kien-thuc/go-mdf-chong-am-la-gi/">MDF chống ẩm là gì</a>.</p>
<h2 id="quy-trinh">Đóng tủ giày theo đúng sảnh nhà mình</h2>{QUY_TRINH}
<p>Tủ giày báo giá theo bóc tách sau khi đo, vì phụ thuộc kích thước, số cánh, ghế ngồi, gương và phụ kiện. Xem <a href="/tu-giay-hai-phong/">tủ giày Hải Phòng</a>.</p>
{act("Gửi ảnh sảnh nhà, nhận mẫu tủ giày vừa khít", "Nhắn Zalo ảnh sảnh vào và chiều rộng, chiều cao chỗ đặt tủ. Xưởng gợi ý mẫu hợp nhất, dựng 3D và gửi giá ước tính miễn phí.")}"""
    faq = [("Tủ giày nên sâu bao nhiêu?", "Tủ đợt phẳng sâu 350 – 400 mm, đợt nghiêng 300 – 350 mm, tủ cánh lật mỏng chỉ 170 – 240 mm cho hành lang hẹp."),
           ("Mẫu tủ giày nào hợp sảnh chung cư nhỏ?", "Tủ giày âm tường kịch trần cánh trơn, tủ cánh lật mỏng, hoặc tủ treo hở chân; thêm gương ở cánh để sảnh trông rộng hơn."),
           ("Làm sao để tủ giày không hôi?", "Dùng MDF chống ẩm, chừa khe thoáng ở chân và nóc, đợt có khe hở phía sau, và để một khoang riêng cho giày ướt."),
           ("Giá đóng tủ giày gỗ MDF thế nào?", "Báo giá theo bóc tách sau khi đo. Gửi kích thước và ảnh sảnh qua Zalo 0785 552 222 để nhận giá ước tính.")]
    return art("mau-tu-giay-dep-chung-cu", "Mẫu tủ giày đẹp cho chung cư: 5 kiểu, kích thước, chống ẩm | VND Home",
               "5 mẫu tủ giày đẹp cho chung cư, nhà phố và cách để tủ không ẩm mốc",
               "Mẫu tủ giày đẹp cho chung cư và nhà phố: âm tường kịch trần, có ghế ngồi, cánh lật mỏng, kèm gương, treo hở chân. Kích thước chuẩn và cách chống ẩm, chống mùi.",
               "ke-1", "Tủ treo vân gỗ sồi", "Năm kiểu tủ giày hợp sảnh hẹp, bảng kích thước chuẩn và cách để tủ không ẩm mốc trong mùa nồm Hải Phòng.", body, faq)

ARTICLES = [mau_tu_giay, bao_gia_tu_ao, bao_gia_giuong, gia_ban_phan, xuong_gia_re, mau_tu_ao, mau_master, mau_ngu_hien_dai, mau_giuong, mau_be_gai, phong_cach_hien_dai, kts_tim_xuong]

# ---------------- bổ sung 27/12/2026: câu khách hay gõ về giá và bảo hành ----------------
def kfig(slug, cap):
    return f'<figure style="margin:1.4em 0"><div class="rad" style="aspect-ratio:4/3">{kpic(slug, cap, "(max-width: 800px) 100vw, 760px")}</div><figcaption class="small mut" style="margin-top:8px">{cap} (mẫu tham khảo)</figcaption></figure>'

def bao_gia_ke_tivi():
    rows = [("43 inch", "1,4 m", "≈ 1.750.000 đ"), ("55 inch", "1,8 m", "≈ 2.250.000 đ"),
            ("65 inch", "2,0 m", "≈ 2.500.000 đ"), ("75 inch", "2,4 m", "≈ 3.000.000 đ")]
    tr = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in rows)
    body = f"""<h2 id="van-de">Hỏi giá kệ tivi mà không biết so sánh thế nào</h2>
<p>Kệ tivi làm sẵn thường dài hơn hoặc ngắn hơn bức tường, màu không hợp sàn và tủ. Hỏi giá đóng kệ thì nơi báo theo cái, nơi báo theo mét, không rõ có ngăn kéo hay ray gì. Cách dễ so sánh nhất là tính theo <strong>mét dài</strong>.</p>
<h2 id="gia">Giá kệ tivi gỗ MDF bao nhiêu 1 mét?</h2>
<p>Giá tham khảo tại xưởng VND Home năm 2026: <strong>từ 1.250.000 đ/mét dài</strong> cho kệ thấp có ngăn kéo, ray bi giảm chấn, phối màu theo phòng (chưa VAT). Ví dụ kệ dài 2,4 m × 1.250.000 đ = 3.000.000 đ.</p>
{kfig("vach-tivi-lam-go", "Vách tivi lam gỗ kèm kệ thấp")}
<h2 id="theo-co-tivi">Giá kệ tivi theo cỡ tivi</h2>
<p>Kệ nên dài hơn tivi để cân đối. Bảng dưới lấy chiều dài kệ gợi ý trong bài <a href="/kien-thuc/kich-thuoc-vach-tivi-ke-tivi/">kích thước vách tivi, kệ tivi</a> nhân với giá tham khảo:</p>
<div class="tw"><table class="tbl" style="min-width:0"><thead><tr><th>Cỡ tivi</th><th>Dài kệ</th><th>Giá tham khảo</th></tr></thead><tbody>{tr}</tbody></table></div>
<p class="small mut">Ví dụ để ước tính nhanh, chưa VAT. Giá chính thức theo báo giá bóc tách sau khi đo.</p>
<h2 id="vach-tivi">Vách tivi tính giá thế nào?</h2>
<p>Vách tivi ốp cả mảng tường (lam gỗ, kèm tủ kệ trang trí) khác nhau nhiều về diện tích và kiểu ốp, nên VND Home báo theo <strong>bóc tách sau khi đo</strong>, không dùng một đơn giá chung. Xem các mẫu <a href="/san-pham/ke-tivi-vach-op/vach-tivi-lam-go/">vách tivi lam gỗ</a> và <a href="/san-pham/ke-tivi-vach-op/vach-tivi-kem-tu-ke/">vách tivi kèm tủ kệ</a>.</p>
<h2 id="lam-gia-thay-doi">Những thứ làm giá kệ tivi thay đổi</h2>
<ul><li><b>Chiều dài và số ngăn kéo</b>: kệ dài, nhiều ngăn thì nhiều ván và ray hơn.</li><li><b>Kiểu</b>: kệ đặt sàn hay treo tường, có kèm tủ cao hai bên hay không.</li><li><b>Bề mặt</b>: Melamine giá tốt; Laminate, Acrylic cao hơn.</li><li><b>Phụ kiện</b>: đèn LED hắt, tay nắm, khe đi dây.</li></ul>
<h2 id="quy-trinh">Quy trình đóng kệ tivi tại VND Home</h2>{QUY_TRINH}
{act("Muốn biết kệ tivi nhà mình hết bao nhiêu?", "Nhắn Zalo chiều dài bức tường, cỡ tivi và ảnh phòng khách. Xưởng gửi giá ước tính, đo và dựng 3D miễn phí.")}"""
    faq = [("Giá kệ tivi gỗ MDF bao nhiêu 1 mét?", "Tại VND Home giá tham khảo năm 2026 từ 1.250.000 đ/mét dài cho kệ thấp có ngăn kéo, ray bi giảm chấn (chưa VAT)."),
           ("Kệ tivi dài 2,4 m hết bao nhiêu tiền?", "Khoảng 3.000.000 đ theo giá tham khảo 1.250.000 đ/mét dài; giá chính thức theo báo giá sau khi đo."),
           ("Tivi 55 inch nên làm kệ dài bao nhiêu?", "Khoảng 1,8 m, giá tham khảo khoảng 2.250.000 đ."),
           ("Vách tivi có tính theo mét dài không?", "Không. Vách tivi ốp cả mảng tường được báo theo bóc tách sau khi đo.")]
    return art("bao-gia-ke-tivi-go-mdf", "Giá kệ tivi gỗ MDF 2026: bao nhiêu 1 mét, ví dụ theo cỡ tivi | VND Home",
               "Giá kệ tivi gỗ MDF 2026: bao nhiêu 1 mét, tự tính theo cỡ tivi",
               "Giá kệ tivi gỗ MDF 2026 tại Hải Phòng: từ 1.250.000 đ/mét dài, bảng giá theo tivi 43, 55, 65, 75 inch, cách tính giá vách tivi và yếu tố làm giá thay đổi.",
               "sp:ke-tivi-treo-tuong", "Kệ tivi treo tường gỗ MDF", "Giá theo mét dài, bảng giá kệ theo cỡ tivi và cách báo giá vách tivi tại xưởng VND Home.", body, faq, "27/12/2026")

def gia_ban_tho():
    body = f"""<h2 id="van-de">Đóng bàn thờ cần đúng kích thước, nên khó có một giá chung</h2>
<p>Bàn thờ treo tường, bàn thờ đứng hay tủ thờ liền tường khác nhau về kích thước, số tầng, số ngăn và cách gắn tường. Vì vậy hỏi "bàn thờ bao nhiêu tiền" thì cần biết kiểu bàn, kích thước và vị trí đặt trước.</p>
<h2 id="gia-tinh-the-nao">Giá bàn thờ gỗ MDF tính theo gì?</h2>
<ul><li><b>Kiểu</b>: treo tường (gọn, hợp chung cư), tủ thờ đứng, tủ thờ liền mảng tủ.</li><li><b>Kích thước</b>: các cỡ hay dùng có trong bài <a href="/kien-thuc/kich-thuoc-ban-tho-treo-tuong/">kích thước bàn thờ treo tường, bàn thờ đứng</a>.</li><li><b>Tầng, ngăn, cánh</b>: có ngăn kéo đựng đồ thờ, cánh tủ phía dưới hay không.</li><li><b>Bề mặt và phụ kiện</b>: màu vân gỗ, đèn hắt, giá treo chắc vào tường.</li></ul>
<p>VND Home báo giá bàn thờ theo <strong>bóc tách sau khi đo</strong>: ghi từng tấm ván, phụ kiện và công lắp, gửi miễn phí. Muốn có giá nhanh, nhắn Zalo ảnh vị trí đặt, chiều rộng bức tường và mẫu anh chị thích.</p>
{kfig("tu-tho-dung", "Tủ thờ đứng gỗ MDF")}
<h2 id="chon">Chọn kiểu bàn thờ cho chung cư</h2>
<ul><li><b>Bàn thờ treo tường</b>: tiết kiệm diện tích, hợp phòng khách hoặc phòng riêng nhỏ. Xem <a href="/san-pham/ban-tho/ban-tho-treo-tuong/">mẫu bàn thờ treo tường</a>.</li><li><b>Tủ thờ đứng</b>: có chỗ cất đồ thờ phía dưới. Xem <a href="/san-pham/ban-tho/tu-tho-dung/">mẫu tủ thờ đứng</a>.</li><li><b>Tủ thờ liền tường</b>: làm liền với mảng tủ, gọn và đồng bộ. Xem <a href="/san-pham/ban-tho/tu-tho-lien-tuong/">mẫu tủ thờ liền tường</a>.</li></ul>
<p>Thêm ý tưởng ở bài <a href="/kien-thuc/mau-ban-tho-chung-cu/">mẫu bàn thờ chung cư đẹp</a>.</p>
<h2 id="quy-trinh">Quy trình đóng bàn thờ tại VND Home</h2>{QUY_TRINH}
{act("Nhận giá bàn thờ cho nhà mình", "Nhắn Zalo ảnh vị trí đặt bàn thờ và chiều rộng bức tường. Xưởng tư vấn kiểu bàn, kích thước và gửi giá ước tính miễn phí.")}"""
    faq = [("Bàn thờ treo tường gỗ MDF giá bao nhiêu?", "Giá theo kích thước, số tầng, ngăn kéo và bề mặt nên VND Home báo theo bóc tách sau khi đo, gửi miễn phí. Nhắn Zalo ảnh vị trí và chiều rộng tường để nhận giá ước tính."),
           ("Tủ thờ đứng tính giá theo gì?", "Theo kích thước tủ, số ngăn, cánh và phụ kiện; báo giá ghi rõ từng tấm ván và công lắp."),
           ("Đóng bàn thờ gỗ MDF có cần đo tận nơi không?", "Nên đo tận nơi để chọn kích thước hợp bức tường và gắn chắc; VND Home đo và dựng 3D miễn phí.")]
    return art("gia-ban-tho-go-mdf", "Giá bàn thờ treo tường, tủ thờ gỗ MDF: tính theo gì? | VND Home",
               "Giá bàn thờ treo tường, tủ thờ gỗ MDF tính theo gì?",
               "Giá bàn thờ treo tường, tủ thờ đứng, tủ thờ liền tường gỗ MDF tại Hải Phòng: tính theo kiểu, kích thước, ngăn kéo và bề mặt; cách nhận báo giá nhanh.",
               "sp:ban-tho-treo-tuong", "Bàn thờ treo tường gỗ MDF", "Những yếu tố quyết định giá bàn thờ gỗ MDF và cách nhận giá đúng cho vị trí nhà mình.", body, faq, "27/12/2026")

def bao_hanh_bao_quan():
    body = f"""<h2 id="bao-hanh">Nội thất gỗ MDF ở VND Home bảo hành bao lâu?</h2>
<p>VND Home bảo hành <strong>24 tháng kết cấu và phụ kiện</strong> (bản lề, ray, tay nắm) cho đồ đóng tại xưởng. Điều kiện bảo hành và cách liên hệ ghi trong hợp đồng.</p>
<h2 id="vi-sao-hong">Vì sao tủ gỗ MDF hay hỏng?</h2>
<p>Phần lớn hỏng hóc đến từ nước và độ ẩm: <a href="/kien-thuc/go-mdf-chong-am-la-gi/">MDF chống ẩm</a> chịu hơi ẩm tốt hơn MDF thường nhưng không phải ván chịu nước. Cạnh ván hở, tủ đặt sát sàn ướt, tủ áp tường ngoài thấm là nguyên nhân thường gặp, nhất là mùa nồm ở Hải Phòng.</p>
<h2 id="xuong-lam-gi">Xưởng làm gì để tủ bền</h2>
<ul><li>Dùng MDF chống ẩm lõi xanh cho tủ bếp dưới, tủ lavabo, tủ sát tường ngoài.</li><li>Dán cạnh kín cả cạnh khuất, chân tủ nhựa cách sàn.</li><li>Bản lề, ray, tay nắm loại chống gỉ.</li><li>Tủ áo áp tường ngoài chừa khe thoáng phía sau.</li></ul>
<h2 id="bao-quan">Cách bảo quản tủ gỗ MDF tại nhà</h2>
<ul><li>Lau bằng khăn ẩm vắt thật kỹ rồi lau lại bằng khăn khô; không dội nước, không để nước đọng trên mặt tủ.</li><li>Không dùng chất tẩy mạnh hay miếng cọ nhám trên bề mặt Melamine, Acrylic.</li><li>Khu chậu rửa, máy giặt: lau khô ngay khi nước bắn ra.</li><li>Mùa nồm: đóng cửa khi trời nồm, dùng máy hút ẩm nếu có, không mở toang cửa sổ.</li><li>Bản lề lệch, cánh xệ: chỉnh vít bản lề; nếu còn trong 24 tháng, nhắn VND Home để thợ đến chỉnh.</li></ul>
<p>Xem thêm <a href="/kien-thuc/lam-noi-that-o-hai-phong-can-biet/">7 điều cần biết khi làm nội thất ở Hải Phòng</a> và <a href="/kien-thuc/tu-lavabo-tu-may-giat-chong-am/">tủ lavabo, tủ máy giặt chống ẩm</a>.</p>
{act("Tủ nhà anh chị cần xem lại?", "Nhắn Zalo ảnh chỗ bị hỏng và thời gian đã dùng. VND Home tư vấn cách xử lý và hẹn thợ nếu cần.")}"""
    faq = [("Nội thất gỗ MDF bảo hành bao lâu?", "VND Home bảo hành 24 tháng kết cấu và phụ kiện cho đồ đóng tại xưởng; điều kiện ghi trong hợp đồng."),
           ("Tủ gỗ MDF có chịu nước không?", "Không. MDF chống ẩm chịu hơi ẩm tốt hơn MDF thường nhưng không phải ván chịu nước; cần dán cạnh kín và tránh để nước đọng."),
           ("Vệ sinh tủ gỗ MDF thế nào?", "Lau bằng khăn ẩm vắt kỹ rồi lau khô, không dội nước, không dùng chất tẩy mạnh."),
           ("Mùa nồm có làm hỏng tủ gỗ MDF không?", "Hơi ẩm kéo dài có thể làm cạnh hở bị nở. Tủ dán cạnh kín, dùng MDF chống ẩm ở chỗ ẩm và đóng cửa khi trời nồm sẽ hạn chế điều này.")]
    return art("bao-hanh-bao-quan-noi-that-go-mdf", "Nội thất gỗ MDF bảo hành bao lâu? Cách bảo quản tủ bền mùa nồm | VND Home",
               "Nội thất gỗ MDF bảo hành bao lâu và cách bảo quản cho bền",
               "Nội thất gỗ MDF tại VND Home bảo hành 24 tháng kết cấu và phụ kiện. Vì sao tủ MDF hay hỏng, xưởng làm gì để tủ bền và cách bảo quản tại nhà mùa nồm Hải Phòng.",
               "sp:tu-lavabo-chong-am", "Tủ lavabo gỗ MDF chống ẩm", "Thời gian bảo hành, nguyên nhân tủ gỗ MDF hay hỏng và cách lau chùi, giữ tủ bền ở Hải Phòng.", body, faq, "27/12/2026")

ARTICLES += [bao_gia_ke_tivi, gia_ban_tho, bao_hanh_bao_quan]

# ---------------- bổ sung 28/12/2026: giá tủ giày, giá bàn làm việc và bàn học ----------------
def gia_tu_giay():
    body = f"""<h2 id="van-de">Tủ giày đóng theo sảnh nên mỗi nhà một giá</h2>
<p>Sảnh chung cư, tiền sảnh nhà phố hay hành lang hẹp có kích thước rất khác nhau. Tủ giày đóng tại xưởng làm vừa khít chỗ đặt, chia ngăn theo giày dép của nhà, nên giá phụ thuộc kích thước và kiểu tủ chứ không có một giá chung cho mọi nhà.</p>
<h2 id="gia-tinh-the-nao">Giá tủ giày gỗ MDF tính theo gì?</h2>
<ul><li><b>Kiểu tủ</b>: tủ âm tường kịch trần, tủ có ghế ngồi hay tủ cánh lật mỏng.</li><li><b>Kích thước</b>: chiều dài, chiều cao (cao sát trần hay ngang hông) và độ sâu.</li><li><b>Ngăn và phụ kiện</b>: ngăn phẳng hay nghiêng, ngăn kéo, móc treo áo, gương, đèn cảm biến.</li><li><b>Vật liệu</b>: tủ ở sảnh hay gần cửa ra vào nên dùng MDF chống ẩm, phủ Melamine hoặc Laminate.</li></ul>
<p>VND Home báo giá tủ giày theo <strong>bóc tách sau khi đo</strong>: ghi từng tấm ván, phụ kiện và công lắp, gửi miễn phí. Muốn có giá nhanh, nhắn Zalo ảnh sảnh, chiều rộng và chiều cao chỗ đặt tủ.</p>
{kfig("tu-giay-am-tuong", "Tủ giày âm tường kịch trần")}
<h2 id="chon">Chọn kiểu tủ giày theo chỗ đặt</h2>
<ul><li><b>Sảnh căn hộ, nhà đông người</b>: tủ âm tường kịch trần, sâu khoảng 30 – 40 cm, chứa được giày dép cả nhà cùng ô, mũ bảo hiểm. Xem <a href="/san-pham/tu-giay/tu-giay-am-tuong/">mẫu tủ giày âm tường</a>.</li><li><b>Nhà có người lớn tuổi, trẻ nhỏ</b>: tủ có ghế ngồi cao khoảng 42 – 48 cm để ngồi mang giày. Xem <a href="/san-pham/tu-giay/tu-giay-co-ghe-ngoi/">mẫu tủ giày có ghế ngồi</a>.</li><li><b>Hành lang rất hẹp</b>: tủ cánh lật chỉ sâu khoảng 17 – 25 cm, bắt cố định vào tường. Xem <a href="/san-pham/tu-giay/tu-giay-canh-lat/">mẫu tủ giày cánh lật</a>.</li></ul>
<p>Thêm ý tưởng ở bài <a href="/kien-thuc/mau-tu-giay-dep-chung-cu/">mẫu tủ giày đẹp cho chung cư</a>.</p>
<h2 id="khong-mui">Để tủ giày không bị mùi</h2>
<p>Tủ giày cần khe hoặc lỗ thoáng. Không cất giày còn ướt vào tủ ngay; có thể đặt túi than hoạt tính trong tủ.</p>
<h2 id="quy-trinh">Quy trình đóng tủ giày tại VND Home</h2>{QUY_TRINH}
{act("Nhận giá tủ giày cho nhà mình", "Nhắn Zalo ảnh sảnh và kích thước chỗ đặt tủ. Xưởng tư vấn kiểu tủ và gửi giá ước tính miễn phí.")}"""
    faq = [("Tủ giày gỗ MDF giá bao nhiêu?", "Giá theo kiểu tủ, kích thước, số ngăn và phụ kiện nên VND Home báo theo bóc tách sau khi đo, gửi miễn phí. Nhắn Zalo ảnh sảnh và kích thước để nhận giá ước tính."),
           ("Sảnh hẹp nên làm tủ giày loại nào?", "Tủ âm tường chỉ sâu khoảng 30 – 40 cm; nếu hẹp hơn nữa có thể chọn tủ cánh lật sâu khoảng 17 – 25 cm."),
           ("Tủ giày có bị mùi không?", "Cần khe thoáng và không để giày ướt vào tủ ngay. Có thể đặt túi than hoạt tính trong tủ.")]
    return art("gia-tu-giay-go-mdf", "Giá tủ giày gỗ MDF: tính theo gì, chọn kiểu nào cho sảnh nhà mình | VND Home",
               "Giá tủ giày gỗ MDF tính theo gì, chọn kiểu nào cho sảnh nhà mình?",
               "Giá tủ giày gỗ MDF tại Hải Phòng tính theo kiểu tủ, kích thước, ngăn và phụ kiện. Cách chọn tủ âm tường, tủ có ghế ngồi, tủ cánh lật và cách nhận báo giá nhanh.",
               "sp:tu-giay-co-ghe-ngoi", "Tủ giày có ghế ngồi gỗ MDF", "Những yếu tố quyết định giá tủ giày gỗ MDF và cách chọn kiểu tủ hợp sảnh nhà mình.", body, faq, "28/12/2026")

def gia_ban_lam_viec():
    body = f"""<h2 id="van-de">Bàn đóng theo góc nhà nên giá theo kích thước</h2>
<p>Bàn làm việc, bàn học đóng tại xưởng làm vừa mảng tường, có giá sách, ngăn kéo và chỗ đi dây máy tính theo nhu cầu. Vì vậy giá phụ thuộc chiều dài bàn và phần giá sách, tủ hồ sơ đi kèm.</p>
<h2 id="gia-tinh-the-nao">Giá bàn làm việc gỗ MDF tính theo gì?</h2>
<ul><li><b>Kích thước bàn</b>: chiều dài, độ sâu (thường khoảng 50 – 60 cm), cao mặt bàn khoảng 72 – 75 cm.</li><li><b>Phần đi kèm</b>: giá sách phía trên hoặc bên cạnh, ngăn kéo, tủ hồ sơ có khóa.</li><li><b>Kiểu bàn</b>: bàn liền giá sách, bàn học cho bé, bàn gắn tường cố định hoặc gập.</li><li><b>Phụ kiện</b>: lỗ đi dây, khay dây dưới mặt bàn, đèn dưới giá sách, bản lề gập.</li></ul>
<p>VND Home báo giá bàn theo <strong>bóc tách sau khi đo</strong>: ghi từng tấm ván, phụ kiện và công lắp, gửi miễn phí. Muốn có giá nhanh, nhắn Zalo ảnh góc đặt bàn, chiều dài bức tường và số người dùng.</p>
{kfig("ban-hoc-tre-em", "Bàn học cho bé kèm giá sách")}
<h2 id="chon">Chọn kiểu bàn theo người dùng</h2>
<ul><li><b>Làm việc tại nhà, nhiều sách, hồ sơ</b>: bàn liền giá sách, mỗi người nên có khoảng 80 – 100 cm mặt bàn. Xem <a href="/san-pham/ban-lam-viec/ban-lam-viec-lien-gia-sach/">mẫu bàn làm việc liền giá sách</a>.</li><li><b>Phòng bé</b>: bàn học cạnh bo tròn, dùng kèm ghế chỉnh độ cao để bé dùng được nhiều năm. Xem <a href="/san-pham/ban-lam-viec/ban-hoc-tre-em/">mẫu bàn học cho bé</a>.</li><li><b>Phòng nhỏ, căn hộ studio</b>: bàn gắn tường rộng khoảng 60 – 120 cm, sâu khoảng 40 – 50 cm, có thể làm gập. Xem <a href="/san-pham/ban-lam-viec/ban-lam-viec-gan-tuong/">mẫu bàn gắn tường</a>.</li></ul>
<h2 id="quy-trinh">Quy trình đóng bàn làm việc tại VND Home</h2>{QUY_TRINH}
{act("Nhận giá bàn làm việc, bàn học", "Nhắn Zalo ảnh góc đặt bàn và chiều dài bức tường. Xưởng tư vấn kiểu bàn và gửi giá ước tính miễn phí.")}"""
    faq = [("Bàn làm việc gỗ MDF giá bao nhiêu?", "Giá theo kích thước bàn, giá sách, ngăn kéo và phụ kiện nên VND Home báo theo bóc tách sau khi đo, gửi miễn phí."),
           ("Bàn học cho bé giá bao nhiêu?", "Tùy kích thước bàn, giá sách và ngăn kéo; nhắn Zalo ảnh phòng bé và chiều dài tường để nhận giá ước tính."),
           ("Bàn làm việc nên sâu bao nhiêu?", "Khoảng 50 – 60 cm đủ cho máy tính và bàn phím; dùng hai màn hình nên sâu hơn."),
           ("Bàn gắn tường gập có chắc không?", "Chắc nếu dùng bản lề và chân chống gập phù hợp, bắt vào tường gạch.")]
    return art("gia-ban-lam-viec-ban-hoc-go-mdf", "Giá bàn làm việc, bàn học gỗ MDF: tính theo gì, chọn kiểu nào | VND Home",
               "Giá bàn làm việc, bàn học gỗ MDF tính theo gì, chọn kiểu nào?",
               "Giá bàn làm việc, bàn học cho bé gỗ MDF tại Hải Phòng tính theo kích thước, giá sách, ngăn kéo và phụ kiện. Cách chọn bàn liền giá sách, bàn học, bàn gắn tường.",
               "sp:ban-lam-viec-lien-gia-sach", "Bàn làm việc liền giá sách gỗ MDF", "Những yếu tố quyết định giá bàn làm việc, bàn học gỗ MDF và cách chọn kiểu bàn hợp góc nhà mình.", body, faq, "28/12/2026")

ARTICLES += [gia_tu_giay, gia_ban_lam_viec]

def mau_be_trai():
    body = f"""<h2 id="van-de">Phòng con trai: đồ chơi khắp sàn, vài năm là phải làm lại</h2>
<p>Bé trai hiếu động, đồ chơi, xe, bóng, đồ lego bày khắp phòng. Bố mẹ hay chọn giường hình ô tô, giấy dán siêu nhân cho vui mắt, nhưng chỉ ba bốn năm sau con đã chê "trẻ con" và đòi đổi. Phòng trẻ em ở chung cư lại thường nhỏ, chỉ 8 – 10 m², vừa phải ngủ, học, chơi và cất đồ.</p>
<h2 id="giai-phap">Nguyên tắc phòng bé trai "lớn cùng con"</h2>
<ul class="checks"><li><b>Nội thất màu trung tính</b>: trắng, xám nhạt, gỗ sáng. Màu xanh dương, xanh rêu, cam đưa vào rèm, chăn, một mảng tường để dễ đổi</li><li><b>Chỗ cất đồ chơi ở tầm tay bé</b>: hộc kéo thấp, kệ mở, hộp có bánh xe dưới gầm giường</li><li><b>Bàn học dài liền giá sách</b>, đủ chỗ cho máy tính khi con lên cấp hai</li><li><b>Sàn trống ở giữa phòng</b> để chơi: đẩy giường, tủ sát tường</li><li><b>An toàn</b>: bo góc, ray giảm chấn chống kẹp tay, tủ và giá sách bắt vít vào tường, ván đạt chuẩn phát thải thấp</li></ul>
<h2 id="mau">4 mẫu phòng ngủ bé trai dễ làm bằng gỗ MDF</h2>
<h3>1. Trắng – xanh dương</h3><p>Tủ, giường trắng, một mảng tường xanh dương sau giường. Sáng, mát, hợp phòng nhỏ.</p>
{fig("ngu-4", "Phòng ngủ tối giản nhiều ánh sáng")}
<h3>2. Gỗ sáng – xanh rêu</h3><p>Ấm và "người lớn" hơn, dùng được đến tuổi thiếu niên. Đầu giường ốp gỗ, rèm xanh rêu.</p>
<h3>3. Giường tầng cho hai anh em</h3><p>Tầng dưới có ngăn kéo, cầu thang bậc kiêm hộc tủ, lan can cao. Dành được nửa phòng cho bàn học đôi.</p>
<h3>4. Giường cao, gầm là góc học hoặc góc chơi</h3><p>Hợp phòng trần cao từ 2,7 m: giường ở trên, phía dưới là bàn học hoặc "căn cứ bí mật" cho bé.</p>
{fig("ban-1", "Kệ và bàn gỗ sáng màu gắn tường")}
<h2 id="kich-thuoc">Kích thước nên nhớ cho phòng trẻ em</h2>
<div class="tw"><table class="tbl"><thead><tr><th>Món</th><th>Gợi ý</th></tr></thead><tbody>
<tr><td>Giường đơn</td><td>1m – 1m2 × 2m; giường tầng cần trần từ khoảng 2,6 m</td></tr>
<tr><td>Bàn học</td><td>Sâu 500 – 600 mm, dài từ 1 m; ghế chỉnh cao theo tuổi</td></tr>
<tr><td>Thanh treo đồ</td><td>Hạ thấp khoảng 1 m cho bé tự lấy, sau nâng lên</td></tr>
<tr><td>Lối đi</td><td>Ít nhất 60 cm quanh giường và trước tủ</td></tr></tbody></table></div>
<p>Có cả con gái? Xem <a href="/kien-thuc/mau-phong-ngu-be-gai/">mẫu phòng ngủ bé gái</a> và <a href="/ban-lam-viec-hai-phong/">bàn học theo góc phòng</a>.</p>
<h2 id="quy-trinh">Làm phòng cho bé với VND Home</h2>{QUY_TRINH}
<p>Nội thất phòng trẻ em báo giá theo bóc tách sau khi đo; giường MDF 1m6 – 1m8 tham khảo từ 4.500.000 đ/chiếc, tủ áo từ 1.750.000 đ/m² mặt đứng. Xem <a href="/bang-gia-noi-that/">bảng giá</a>.</p>
{act("Dựng 3D phòng con trai trước khi làm", "Nhắn Zalo ảnh phòng, kích thước, tuổi của bé và màu bé thích. Xưởng dựng 3D phương án dùng được nhiều năm, miễn phí.")}"""
    faq = [("Phòng ngủ bé trai nên chọn màu gì?", "Nội thất màu trung tính (trắng, xám nhạt, gỗ sáng); màu bé thích như xanh dương, xanh rêu, cam đưa vào rèm, chăn, một mảng tường để dễ đổi khi bé lớn."),
           ("Phòng trẻ em nhỏ 8 – 10 m² bố trí thế nào?", "Giường và tủ sát tường, giường có ngăn kéo hoặc giường cao có bàn học phía dưới, chừa khoảng trống giữa phòng để bé chơi."),
           ("Giường tầng cho hai bé cần lưu ý gì?", "Lan can cao, cầu thang bậc rộng chắc chắn, bắt vít tường, trần cao từ khoảng 2,6 m để bé tầng trên ngồi dậy không chạm trần.")]
    return art("mau-phong-ngu-be-trai", "Mẫu phòng ngủ bé trai đẹp, an toàn, dùng được nhiều năm | VND Home",
               "Mẫu phòng ngủ bé trai: đẹp, an toàn, đủ chỗ chơi và không phải làm lại khi con lớn",
               "Mẫu phòng ngủ bé trai cho chung cư, nhà phố: nguyên tắc chọn màu lớn cùng con, chỗ cất đồ chơi, giường tầng, giường cao có bàn học, kích thước chuẩn và lưu ý an toàn.",
               "ngu-4", "Phòng ngủ tối giản cho bé", "Nguyên tắc làm phòng con trai vừa đủ chỗ chơi, học, cất đồ, an toàn và dùng được từ mẫu giáo đến cấp hai.", body, faq)

ARTICLES = [mau_be_trai] + ARTICLES
