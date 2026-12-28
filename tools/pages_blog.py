# -*- coding: utf-8 -*-
from vnd import *

ARTS = []

def art(slug, title, h1, desc, img, alt, lead, body, faq, ngay="16/12/2026"):
    path = f"/kien-thuc/{slug}/"
    sp = img.startswith("sp:")
    hero = kpic(img[3:], alt, "(max-width: 800px) 100vw, 760px", eager=True) if sp else pic(img, alt, "(max-width: 800px) 100vw, 760px", eager=True)
    if sp:
        km = KMETA[img[3:]][KHERO.get(img[3:], 0)]; iu = DOMAIN + f'/img/sp/{km["f"]}-{km["w"]}.webp'
    toc = re.findall(r'<h2 id="([^"]+)">([^<]+)</h2>', body)
    toc_html = '<nav class="note" aria-label="Mục lục"><b>Trong bài</b><ul style="margin:.4em 0 0">' + "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in toc) + "</ul></nav>" if toc else ""
    page_body = f'''<section class="phero"><div class="wrap">{crumbs_html([("Kiến thức", "/kien-thuc/"), (h1 if len(h1) < 60 else h1[:57] + "…", path)])}<p class="kick">Kiến thức nội thất</p><h1 style="max-width:13.882em">{h1}</h1><p class="lead">{lead}</p><p class="small mut">VND Home · Cập nhật {ngay}</p></div></section>
<section class="sec" style="padding-top:40px"><div class="wrap"><div class="prose"><div class="rad" style="aspect-ratio:16/9;margin-bottom:28px">{hero}</div>{toc_html}{body}</div></div></section>
{faq_html(faq, "Hỏi nhanh")}{cta()}'''
    article = {"@type": "Article", "@id": DOMAIN + path + "#bai-viet", "headline": h1, "description": desc, "inLanguage": "vi-VN",
               "datePublished": TODAY, "dateModified": TODAY, "author": {"@id": ORG_ID}, "publisher": {"@id": ORG_ID},
               "image": iu if sp else DOMAIN + f"/img/{img}-800.webp", "mainEntityOfPage": DOMAIN + path}
    p = {"path": path, "title": title, "desc": desc, "body": page_body, "faq": faq, "img": None if sp else img, "ogtype": "article",
         **({"og": (iu, km["w"], km["h"], alt), "imgs": [(iu, alt)]} if sp else {}),
         "crumbs": [("Kiến thức", "/kien-thuc/"), (h1, path)], "schema": [article]}
    ARTS.append((path, h1, desc, img))
    return p

def mdf():
    body = '''<h2 id="mdf-la-gi">MDF là gì?</h2>
<p>MDF (Medium Density Fiberboard) là ván sợi mật độ trung bình: gỗ rừng trồng được nghiền thành sợi, trộn keo rồi ép nóng thành tấm. Bề mặt MDF phẳng, mịn, không có mắt gỗ, nên rất hợp để phủ các lớp trang trí như Melamine, Laminate, Acrylic và để máy CNC cắt, khoan chính xác.</p>
<p>Khổ ván phổ biến là 1220 × 2440 mm; độ dày thường dùng 17 – 18 mm cho thân và cánh tủ, 8 – 9 mm cho tấm hậu.</p>
<h2 id="chong-am">MDF chống ẩm lõi xanh khác gì MDF thường?</h2>
<p>MDF chống ẩm được trộn thêm phụ gia chống hút nước trong quá trình ép, lõi thường nhuộm màu xanh để dễ phân biệt. Ván chống ẩm hút nước và trương nở ít hơn MDF thường khi gặp hơi ẩm, nhưng <strong>không phải ván chịu nước</strong>: nếu ngâm nước lâu hoặc để hở cạnh, ván vẫn có thể hỏng.</p>
<div class="tw"><table class="tbl"><thead><tr><th></th><th>MDF thường</th><th>MDF chống ẩm lõi xanh</th></tr></thead><tbody>
<tr><td>Khả năng chịu ẩm</td><td>Thấp</td><td>Tốt hơn rõ rệt</td></tr><tr><td>Giá</td><td>Thấp hơn</td><td>Cao hơn</td></tr>
<tr><td>Nên dùng</td><td>Phòng ngủ, phòng khách khô ráo</td><td>Tủ bếp dưới, tủ lavabo, tường hay ẩm, nhà tầng 1, vùng ven biển</td></tr></tbody></table></div>
<h2 id="be-mat">Các lớp bề mặt: Melamine, Laminate, Acrylic</h2>
<ul><li><strong>Melamine</strong>: lớp giấy trang trí tẩm keo ép thẳng lên ván. Nhiều màu đơn sắc và vân gỗ, chống trầy khá, giá tốt. Dùng cho thân tủ, tủ áo, kệ.</li>
<li><strong>Laminate (HPL)</strong>: tấm nhựa nhiều lớp ép cao áp, dày và cứng hơn Melamine, chịu nhiệt, va đập tốt. Hợp cho cánh tủ bếp, mặt bàn.</li>
<li><strong>Acrylic</strong>: bề mặt bóng gương, màu sâu, dễ lau chùi, giá cao hơn. Hợp cánh tủ bếp hiện đại.</li></ul>
<h2 id="dan-canh">Dán cạnh: chi tiết quyết định độ bền</h2>
<p>Nước và hơi ẩm thường ngấm vào ván qua cạnh cắt. Vì vậy mọi cạnh lộ cần được dán chỉ nhựa (PVC hoặc ABS) kín, và tủ bếp nên kê chân nhựa để đáy tủ không chạm nước lau sàn. Tại xưởng VND Home, ván được cắt bằng máy CNC và dán cạnh bằng máy, nên mép dán đều và kín.</p>
<h2 id="chon-dung">Chọn ván đúng cho từng vị trí</h2>
<ul class="checks"><li>Tủ bếp dưới, tủ lavabo: MDF chống ẩm lõi xanh, chân nhựa, dán cạnh kín</li><li>Tủ bếp trên: MDF chống ẩm hoặc MDF thường nếu bếp thoáng</li><li>Tủ áo, giường, kệ tivi phòng khô: MDF thường để tiết kiệm; tủ sát tường ngoài hay ẩm thì dùng MDF chống ẩm</li></ul>
<p>Muốn xem cụ thể ván nào dùng cho căn nhà của mình, anh chị xem <a href="/tu-bep-hai-phong/">tủ bếp MDF chống ẩm</a> hoặc <a href="/lien-he/">hẹn lịch đo</a> để được tư vấn tại chỗ.</p>'''
    faq = [("MDF chống ẩm có chịu nước không?", "Không. MDF chống ẩm chịu hơi ẩm tốt hơn MDF thường nhưng không phải ván chịu nước; cần dán cạnh kín và tránh ngâm nước."),
           ("Làm sao phân biệt MDF chống ẩm?", "Lõi ván chống ẩm thường có màu xanh; khi nhận báo giá, hãy yêu cầu ghi rõ loại ván cho từng hạng mục."),
           ("MDF có bền bằng gỗ tự nhiên không?", "Ở điều kiện dùng trong nhà, MDF phủ bề mặt tốt và dán cạnh kín có độ bền cao, ít cong vênh, nứt nẻ hơn nhiều loại gỗ tự nhiên rẻ tiền.")]
    return art("go-mdf-chong-am-la-gi", "Gỗ MDF chống ẩm là gì? Phân biệt MDF thường, lõi xanh và bề mặt", "Gỗ MDF chống ẩm là gì, dùng ở đâu cho đúng?",
               "MDF chống ẩm lõi xanh khác MDF thường thế nào, các bề mặt Melamine, Laminate, Acrylic, vì sao dán cạnh quan trọng và chọn ván cho bếp, phòng ngủ.",
               "ke-1", "Tủ treo vân gỗ sồi trong phòng tắm", "Hiểu đúng về MDF thường, MDF chống ẩm lõi xanh và các lớp bề mặt để chọn ván hợp từng vị trí trong nhà.", body, faq)

def chi_phi():
    body = '''<h2 id="nguyen-tac">Chi phí được tính từ những gì?</h2>
<p>Không có một con số chung cho “căn hộ 2 phòng ngủ”, vì mỗi căn khác nhau về số hạng mục, kích thước, loại ván và phụ kiện. Cách đáng tin nhất là cộng từng hạng mục theo đúng đơn vị tính của nó:</p>
<ul><li><strong>Tủ quần áo</strong>: theo m² mặt đứng (rộng × cao).</li><li><strong>Kệ tivi</strong>: theo mét dài.</li><li><strong>Giường</strong>: theo chiếc.</li><li><strong>Tủ bếp, vách ốp, tủ giày</strong>: theo bóc tách thực tế sau khi đo.</li></ul>
<h2 id="vi-du">Ví dụ cách tính với giá tham khảo</h2>
<p>Giả sử căn hộ có 2 tủ áo kịch trần rộng 2,4 m, cao 2,6 m; 2 giường 1m6 – 1m8; 1 kệ tivi dài 2,4 m. Theo <a href="/bang-gia-noi-that/">giá tham khảo của VND Home</a> (chưa VAT):</p>
<div class="tw"><table class="tbl"><thead><tr><th>Hạng mục</th><th>Khối lượng</th><th>Đơn giá từ</th><th>Thành tiền từ</th></tr></thead><tbody>
<tr><td>Tủ quần áo × 2</td><td>2 × 6,24 m² = 12,48 m²</td><td>1.750.000 đ/m²</td><td>21.840.000 đ</td></tr>
<tr><td>Giường × 2</td><td>2 chiếc</td><td>4.500.000 đ/chiếc</td><td>9.000.000 đ</td></tr>
<tr><td>Kệ tivi</td><td>2,4 m</td><td>1.250.000 đ/m</td><td>3.000.000 đ</td></tr>
<tr><td colspan="3"><b>Cộng ba hạng mục</b></td><td><b>33.840.000 đ</b></td></tr></tbody></table></div>
<p>Tủ bếp, tủ giày, vách ốp, bàn trang điểm, tủ lavabo được cộng thêm theo báo giá bóc tách sau khi đo. Đây chỉ là ví dụ cách tính, không phải báo giá; giá thật phụ thuộc kích thước, ván, bề mặt và phụ kiện của căn nhà anh chị.</p>
<h2 id="lam-tang-giam">Điều gì làm chi phí tăng hoặc giảm?</h2>
<ul><li>Ván MDF chống ẩm đắt hơn MDF thường; chỉ dùng ở chỗ cần thiết là cách tiết kiệm hợp lý.</li><li>Bề mặt Acrylic, Laminate đắt hơn Melamine.</li><li>Phụ kiện: ray âm, giá bát nâng hạ, đèn LED cảm biến tăng chi phí đáng kể.</li><li>Kịch trần, góc chữ L, chữ U nhiều ván hơn tủ thẳng.</li><li>Đá, kính, nhôm kính, đồ da đặt ngoài theo kích thước tủ.</li></ul>
<h2 id="tiet-kiem">Năm cách tiết kiệm mà không giảm chất lượng</h2>
<ol><li>Dùng MDF chống ẩm cho bếp, nhà tắm; MDF thường cho phòng khô.</li><li>Giữ Melamine cho thân tủ, chỉ nâng cấp bề mặt ở cánh nhìn thấy.</li><li>Chốt 3D kỹ trước khi ký để không phát sinh vì đổi thiết kế.</li><li>Làm trọn gói một lần để dùng chung chuyến đo, chuyến chở và lắp.</li><li>Đặt thẳng tại xưởng để không trả thêm qua trung gian.</li></ol>
<p>Muốn có con số chính xác cho căn hộ của mình, anh chị <a href="/lien-he/">hẹn lịch đo</a>; VND Home gửi bản 3D và báo giá bóc tách miễn phí.</p>'''
    faq = [("Làm nội thất chung cư 2 phòng ngủ hết bao nhiêu tiền?", "Tùy số hạng mục và vật liệu. Ví dụ hai tủ áo 2,4 × 2,6 m, hai giường và một kệ tivi 2,4 m theo giá tham khảo của VND Home từ khoảng 33,8 triệu đồng (chưa VAT), chưa gồm tủ bếp và các hạng mục khác."),
           ("Có cần trả tiền thiết kế không?", "Không, VND Home đo và thiết kế 3D miễn phí, chỉ đặt cọc khi đồng ý báo giá."),
           ("Thanh toán mấy đợt?", "Ba đợt: 50% khi ký hợp đồng, 40% khi giao hàng, 10% sau nghiệm thu.")]
    return art("chi-phi-noi-that-chung-cu-2-phong-ngu", "Chi phí nội thất chung cư 2 phòng ngủ: cách tính và ví dụ 2026 | VND Home", "Chi phí nội thất chung cư 2 phòng ngủ tính thế nào?",
               "Cách tự tính chi phí nội thất chung cư 2 phòng ngủ theo m² mặt đứng, mét dài, từng hạng mục, kèm ví dụ với giá tham khảo 2026 và cách tiết kiệm.",
               "khach-2", "Phòng khách căn hộ có sofa da và cây xanh", "Cách tự ước tính theo từng hạng mục, kèm ví dụ cụ thể với giá tham khảo tại xưởng VND Home năm 2026.", body, faq)

def tu_bep_guide():
    body = '''<h2 id="kich-thuoc">Kích thước tủ bếp chuẩn</h2>
<div class="tw"><table class="tbl"><thead><tr><th>Bộ phận</th><th>Kích thước thường dùng</th></tr></thead><tbody>
<tr><td>Chiều cao mặt đá tủ dưới</td><td>810 – 860 mm (theo chiều cao người nấu chính)</td></tr>
<tr><td>Chiều sâu tủ dưới</td><td>khoảng 600 mm</td></tr><tr><td>Chiều sâu tủ trên</td><td>320 – 350 mm</td></tr>
<tr><td>Khoảng cách mặt đá đến đáy tủ trên</td><td>650 – 750 mm</td></tr><tr><td>Lối đi giữa hai dãy tủ (chữ U, song song)</td><td>tối thiểu khoảng 1.000 mm</td></tr></tbody></table></div>
<h2 id="tam-giac">Tam giác làm việc</h2>
<p>Ba điểm dùng nhiều nhất trong bếp là tủ lạnh, chậu rửa và bếp nấu. Nối ba điểm thành tam giác; tổng ba cạnh vừa phải thì đi lại ít, nấu nhanh. Chậu rửa nên nằm giữa tủ lạnh và bếp, có mặt đá trống hai bên để sơ chế.</p>
<h2 id="chu-i">Tủ bếp chữ I</h2>
<p>Một dãy thẳng dọc một bức tường. Hợp căn hộ nhỏ, nhà ống hẹp, bếp dài từ khoảng 2,4 m. Ưu điểm: gọn, giá thấp nhất. Nhược điểm: ít mặt bằng sơ chế; nên thêm tủ cao để chứa đồ.</p>
<h2 id="chu-l">Tủ bếp chữ L</h2>
<p>Hai dãy vuông góc ở góc phòng, phổ biến nhất trong căn hộ chung cư. Tận dụng góc, có nhiều mặt đá, dễ đặt tam giác làm việc. Góc chết của chữ L nên dùng phụ kiện góc liên hoàn hoặc mâm xoay để lấy đồ dễ.</p>
<h2 id="chu-u">Tủ bếp chữ U và bếp đảo</h2>
<p>Chữ U chạy ba mặt tường, nhiều chỗ chứa nhất, hợp bếp rộng và người nấu nhiều; cần lối đi giữa đủ rộng. Bếp đảo cần diện tích lớn hơn, thường kết hợp chữ I hoặc chữ L và làm thêm chỗ ăn nhanh.</p>
<h2 id="vat-lieu">Vật liệu nên chọn</h2>
<p>Tủ dưới dùng <a href="/kien-thuc/go-mdf-chong-am-la-gi/">MDF chống ẩm lõi xanh</a>, dán cạnh kín, chân nhựa cách sàn; khu chậu có tấm lót. Cánh tủ có thể dùng Laminate hoặc Acrylic để bền và dễ lau.</p>
<h2 id="truoc-khi-dong">Kiểm tra trước khi đóng tủ</h2>
<ul class="checks"><li>Vị trí đường nước cấp, thoát và ổ điện cho bếp, hút mùi, máy rửa bát, lò</li><li>Kích thước tủ lạnh, chậu, bếp đã chọn mua</li><li>Ống thoát khói của máy hút mùi</li><li>Tường đã ốp gạch hay để ốp kính sau</li></ul>
<p>Xem thêm dịch vụ <a href="/tu-bep-hai-phong/">đóng tủ bếp tại Hải Phòng</a> của VND Home.</p>'''
    faq = [("Bếp chung cư nhỏ nên làm tủ chữ gì?", "Bếp dưới khoảng 2,4 m chiều dài nên làm chữ I kèm tủ cao; nếu có góc vuông đủ 1,6 m mỗi cạnh thì chữ L cho nhiều mặt bằng hơn."),
           ("Tủ bếp trên cao bao nhiêu?", "Thường cao 700 – 900 mm hoặc làm kịch trần; khoảng cách từ mặt đá đến đáy tủ trên 650 – 750 mm."),
           ("Có nên làm bếp đảo trong chung cư?", "Chỉ khi bếp rộng, lối đi quanh đảo còn tối thiểu khoảng 900 – 1.000 mm.")]
    return art("chon-tu-bep-chu-i-chu-l-chu-u", "Chọn tủ bếp chữ I, chữ L hay chữ U? Kích thước chuẩn cho căn hộ | VND Home", "Chọn tủ bếp chữ I, chữ L hay chữ U cho căn hộ?",
               "Kích thước tủ bếp chuẩn, tam giác làm việc, ưu nhược điểm tủ bếp chữ I, L, U, bếp đảo và những điều cần kiểm tra trước khi đóng tủ.",
               "bep-1", "Bếp chữ L cánh xám bóng, mặt đá vân trắng", "Kích thước chuẩn, tam giác làm việc và cách chọn kiểu tủ bếp theo diện tích bếp.", body, faq)

def kinh_nghiem():
    body = '''<h2 id="thoi-diem">Làm nội thất vào lúc nào?</h2>
<p>Thời điểm tốt nhất để thợ đo là khi căn hộ đã xong trần, sơn bả, ốp lát và đã cố định vị trí điện nước, điều hòa. Đo sớm hơn, số đo dễ lệch khi phần thô thay đổi; đo muộn quá thì phải chờ lâu mới vào ở.</p>
<h2 id="chuan-bi">Chuẩn bị trước khi gọi đơn vị nội thất</h2>
<ul class="checks"><li>Bản vẽ mặt bằng căn hộ (chủ đầu tư thường cấp) hoặc ảnh chụp từng phòng</li><li>Danh sách đồ dùng sẽ mua: tủ lạnh, máy giặt, tivi, đệm (kích thước)</li><li>Phong cách và màu sắc muốn có, vài ảnh tham khảo</li><li>Ngân sách dự kiến và ngày muốn vào ở</li></ul>
<h2 id="do-dac">Những thứ phải đo, không được bỏ sót</h2>
<p>Ngoài chiều dài, chiều cao tường, thợ đo cần ghi: độ lệch tường, vị trí ổ điện, công tắc, đường nước, ống thoát, cục điều hòa, cột, dầm, hộp kỹ thuật, cửa sổ và chiều mở cửa. Ở VND Home, phiếu đo thiếu những dữ liệu này thì chưa được chuyển sang thiết kế.</p>
<h2 id="3d-bao-gia">Đọc 3D và báo giá thế nào cho đúng</h2>
<ul><li>Báo giá phải ghi loại ván (MDF thường hay chống ẩm), độ dày, bề mặt, hãng phụ kiện cho từng hạng mục.</li><li>Kích thước trong báo giá khớp với bản 3D.</li><li>Hạng mục đặt ngoài (đá, kính) ghi thành dòng riêng.</li><li>Lịch thanh toán và ngày bàn giao ghi trong hợp đồng.</li></ul>
<h2 id="nghiem-thu">Nghiệm thu: kiểm tra gì?</h2>
<ul class="checks"><li>Kích thước, màu đúng bản 3D đã chốt</li><li>Cánh tủ thẳng, khe đều, đóng êm</li><li>Ngăn kéo chạy êm, không kẹt</li><li>Cạnh dán kín, không bong</li><li>Vệ sinh sạch sau thi công</li></ul>
<p>Xem thêm <a href="/noi-that-chung-cu-hai-phong/">nội thất chung cư trọn gói</a> và <a href="/quy-trinh/">quy trình 8 bước</a> của VND Home.</p>'''
    faq = [("Có nên làm nội thất trước khi nhận nhà?", "Nên chờ nhận nhà và hoàn thiện phần thô xong mới đo, để số đo chính xác."),
           ("Làm nội thất chung cư cần xin phép ban quản lý không?", "Thường phải đăng ký thi công với ban quản lý tòa nhà; giờ thi công theo quy định từng tòa."),
           ("Bao lâu thì vào ở được?", "Căn hộ 2 phòng ngủ dự kiến 7 – 15 ngày làm việc kể từ khi chốt thiết kế và đặt cọc.")]
    return art("kinh-nghiem-lam-noi-that-chung-cu", "Kinh nghiệm làm nội thất chung cư: chuẩn bị, đo đạc, nghiệm thu | VND Home", "Kinh nghiệm làm nội thất chung cư từ A đến Z",
               "Kinh nghiệm làm nội thất chung cư: khi nào nên đo, chuẩn bị gì, những gì phải đo, cách đọc 3D, báo giá và checklist nghiệm thu.",
               "ngu-4", "Phòng ngủ căn hộ nhiều cây xanh", "Khi nào nên đo, chuẩn bị gì, đọc báo giá thế nào và nghiệm thu ra sao để không phải sửa đi sửa lại.", body, faq)

def blog_hub():
    items = "".join(f'<a class="card" href="{p}">{kpic(img[3:], t, "(max-width: 560px) 100vw, 380px") if img.startswith("sp:") else pic(img, t, "(max-width: 560px) 100vw, 380px")}<div class="tx"><h3>{t}</h3><p>{d}</p><span class="more">Đọc bài {ic("arrow",16)}</span></div></a>' for p, t, d, img in ARTS)
    body = f'''<section class="phero"><div class="wrap">{crumbs_html([("Kiến thức", "/kien-thuc/")])}<p class="kick">Kiến thức nội thất</p><h1>Kiến thức làm nội thất gỗ MDF</h1><p class="lead">Viết từ kinh nghiệm xưởng: chọn ván, tính chi phí, chọn kiểu tủ bếp, chuẩn bị và nghiệm thu nội thất chung cư.</p></div></section>
<section class="sec"><div class="wrap"><div class="head"><h2>Bài viết từ xưởng VND Home</h2></div><div class="grid3">{items.replace('loading="lazy"', 'loading="eager" fetchpriority="high"', 1)}</div></div></section>{cta()}'''
    return {"path": "/kien-thuc/", "title": "Kiến thức nội thất gỗ MDF – Chọn ván, tính chi phí, tủ bếp | VND Home",
            "desc": "Kiến thức làm nội thất gỗ MDF từ xưởng VND Home Hải Phòng: MDF chống ẩm, chi phí nội thất chung cư, chọn tủ bếp chữ I, L, U, kinh nghiệm nghiệm thu.",
            "body": body, "crumbs": [("Kiến thức", "/kien-thuc/")], "ptype": "CollectionPage"}

def lien_he():
    form_js = """<script>document.getElementById('f').addEventListener('submit',function(e){e.preventDefault();var f=e.target,t='Yêu cầu tư vấn nội thất\\nHọ tên: '+f.ten.value+'\\nĐiện thoại: '+f.sdt.value+'\\nKhu vực: '+f.kv.value+'\\nHạng mục: '+f.hm.value+'\\nGhi chú: '+f.gc.value;var b=e.submitter&&e.submitter.value;if(b==='mail'){location.href='mailto:""" + EMAIL + """?subject='+encodeURIComponent('Yêu cầu tư vấn nội thất – '+f.ten.value)+'&body='+encodeURIComponent(t);return}(navigator.clipboard?navigator.clipboard.writeText(t):Promise.resolve()).finally(function(){document.getElementById('ok').hidden=false;window.open('""" + ZALO + """','_blank')})});</script>"""
    body = f'''{page_hero([("Liên hệ", "/lien-he/")], "Liên hệ VND Home", "Liên hệ xưởng nội thất VND Home Hải Phòng", "Gọi hoặc nhắn Zalo để hẹn lịch đo và nhận thiết kế 3D miễn phí. Gửi kèm ảnh hiện trạng hoặc bản vẽ mặt bằng để được tư vấn nhanh hơn.", "khach-4", "Phòng khách sáng màu", btn=False)}
<section class="sec"><div class="wrap grid2"><div><h2>Thông tin liên hệ</h2><div class="contact">
<a href="tel:{TEL}">{ic("phone",24)}<span><b>Điện thoại, Zalo: {PHONE}</b>Tư vấn và đặt lịch đo</span></a>
<a href="{ZALO}" rel="nofollow noopener" target="_blank">{ic("chat",24)}<span><b>Nhắn Zalo</b>Gửi ảnh hiện trạng, bản vẽ mặt bằng</span></a>
<div>{ic("clock",24)}<span><b>Giờ mở cửa</b>{HOURS} hằng ngày</span></div>
<a href="mailto:{EMAIL}">{ic("mail",24)}<span><b>Email</b>{EMAIL}</span></a>
{f'<a href="{MAPS}" rel="noopener" target="_blank">{ic("pin",24)}<span><b>Xưởng – bấm để chỉ đường</b>{ADDR}</span></a>' if MAPS else f'<div>{ic("pin",24)}<span><b>Xưởng</b>{ADDR}</span></div>'}
<a href="{FB}" rel="noopener me" target="_blank">{ic("fb",24)}<span><b>Facebook</b>facebook.com/vndnoithat</span></a>
<a href="{TIKTOK}" rel="noopener me" target="_blank">{ic("tt",24)}<span><b>TikTok</b>@vndnoithat – video xưởng và công trình</span></a>
<div>{ic("truck",24)}<span><b>Khu vực phục vụ</b>Bán kính khoảng 300 km quanh Hải Phòng. <a href="/khu-vuc-phuc-vu/" style="display:inline;padding:0;border:0">Xem danh sách</a></span></div>
</div><div class="rad" style="margin-top:18px;aspect-ratio:4/3;border:1px solid var(--line)"><iframe title="Bản đồ xưởng VND Home" src="https://www.google.com/maps?q=VND+Home+-+X%C6%B0%E1%BB%9Fng+N%E1%BB%99i+Th%E1%BA%A5t+G%E1%BB%97+MDF,+Ki%E1%BA%BFn+H%C6%B0ng,+Ki%E1%BA%BFn+Th%E1%BB%A5y,+H%E1%BA%A3i+Ph%C3%B2ng&output=embed" width="600" height="450" style="border:0;width:100%;height:100%" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div><div class="btns" style="margin-top:14px"><a class="btn b-or" href="{MAPS}" rel="noopener" target="_blank">{ic("map",18)}Chỉ đường đến xưởng</a></div>
<p class="small mut" style="margin-top:18px">VND Home là thương hiệu của {LEGAL}, mã số doanh nghiệp {MST}, trụ sở đăng ký: {LEGAL_ADDR}.</p></div>
<div><h2>Gửi yêu cầu tư vấn</h2><form id="f" class="form"><label>Họ tên<input name="ten" required autocomplete="name"></label><label>Số điện thoại<input name="sdt" type="tel" required pattern="0[0-9 ]{{9,12}}" autocomplete="tel" inputmode="tel"></label>
<label>Khu vực công trình<input name="kv" placeholder="Ví dụ: chung cư ở Hạ Long, nhà phố ở Thái Bình"></label>
<label>Hạng mục<select name="hm"><option>Trọn gói căn hộ</option><option>Tủ bếp</option><option>Tủ quần áo</option><option>Giường</option><option>Kệ tivi, vách ốp</option><option>Tủ giày</option><option>Khác</option></select></label>
<label>Ghi chú<textarea name="gc" placeholder="Diện tích, phong cách, ngân sách, thời gian muốn vào ở"></textarea></label>
<div class="btns" style="margin-top:4px"><button class="btn b-or" type="submit" value="zalo">{ic("chat",18)}Gửi qua Zalo</button><button class="btn b-ln" type="submit" value="mail">{ic("mail",18)}Gửi qua email</button></div>
<p id="ok" class="note" hidden>Đã chép nội dung. Trong cửa sổ Zalo vừa mở, bấm giữ ô nhắn tin và chọn Dán để gửi.</p></form></div></div></section>{cta()}'''
    return {"path": "/lien-he/", "title": "Liên hệ VND Home – Xưởng nội thất Hải Phòng | 0785 552 222",
            "desc": f"Liên hệ xưởng nội thất VND Home: điện thoại, Zalo 0785 552 222, email {EMAIL}, địa chỉ {ADDR}. Hẹn lịch đo, nhận 3D miễn phí.",
            "body": body, "img": "khach-4", "crumbs": [("Liên hệ", "/lien-he/")], "ptype": "ContactPage", "js": form_js}

def p404():
    body = f'''<section class="sec"><div class="wrap" style="text-align:center;max-width:640px"><p class="kick">Lỗi 404</p><h1>Không tìm thấy trang</h1><p class="lead" style="margin:0 auto">Trang anh chị tìm có thể đã đổi địa chỉ. Xem các trang chính dưới đây hoặc gọi {PHONE}.</p><div class="btns" style="justify-content:center"><a class="btn b-or" href="/">Về trang chủ</a><a class="btn b-ln" href="/bang-gia-noi-that/">Xem bảng giá</a></div></div></section>'''
    return {"path": "/404.html", "title": "Không tìm thấy trang | VND Home", "desc": "Trang không tồn tại.", "body": body, "robots": "noindex,follow", "nocanon": True}


def tu_ao_guide():
    body = """<h2 id="canh-mo-canh-lua">Cánh mở hay cánh lùa?</h2>
<div class="tw"><table class="tbl"><thead><tr><th></th><th>Cánh mở</th><th>Cánh lùa</th></tr></thead><tbody>
<tr><td>Khoảng trống trước tủ</td><td>Cần khoảng 50 – 60 cm để mở cánh</td><td>Gần như không cần, hợp phòng hẹp</td></tr>
<tr><td>Nhìn bên trong</td><td>Thấy toàn bộ tủ khi mở hết cánh</td><td>Mỗi lần chỉ thấy một nửa</td></tr>
<tr><td>Độ kín, chống bụi</td><td>Kín hơn</td><td>Có khe ray</td></tr>
<tr><td>Giá</td><td>Thường thấp hơn</td><td>Cao hơn do ray và cánh lớn</td></tr></tbody></table></div>
<p>Phòng ngủ chung cư nhỏ, giường đặt sát tủ thì cánh lùa tiện hơn. Phòng rộng, muốn bền và giá tốt thì cánh mở là lựa chọn an toàn.</p>
<h2 id="kich-thuoc">Kích thước tủ quần áo thường dùng</h2>
<ul><li>Chiều sâu thân tủ: 55 – 60 cm để móc áo không chạm cánh.</li><li>Khoang treo dài (váy, áo khoác): cao khoảng 140 – 160 cm.</li><li>Khoang treo ngắn (sơ mi, áo vest): cao khoảng 90 – 100 cm.</li><li>Ngăn kéo: cao 15 – 25 cm; ngăn để chăn màn trên cùng.</li><li>Chiều rộng một cánh mở: 40 – 50 cm cho cánh không xệ.</li></ul>
<h2 id="kich-tran">Có nên làm tủ kịch trần?</h2>
<p>Nên, nếu trần phẳng. Tủ kịch trần không có khe hở bám bụi trên nóc, thêm ngăn chứa chăn màn trái mùa và trông gọn như một phần của tường. Nếu có dầm, tủ được cắt theo dầm khi đo.</p>
<h2 id="chia-khoang">Chia khoang theo người dùng</h2>
<p>Trước khi thiết kế, hãy đếm số áo treo dài, áo treo ngắn, quần gấp, đồ lót, phụ kiện của từng người. Tủ cho hai vợ chồng thường chia hai nửa; tủ cho trẻ em nên hạ thanh treo và chừa chỗ thay đổi khi trẻ lớn.</p>
<h2 id="cach-tinh-gia">Cách tính giá tủ quần áo</h2>
<p>Giá tính theo m² mặt đứng = chiều rộng × chiều cao. Tủ rộng 2,4 m, cao 2,6 m là 6,24 m²; với giá tham khảo từ 1.750.000 đ/m² của VND Home, tủ có giá từ khoảng 10,9 triệu đồng (chưa VAT). Gương, đèn LED, ngăn kéo thêm được báo giá từng món. Xem <a href="/tu-quan-ao-hai-phong/">tủ quần áo tại Hải Phòng</a> và <a href="/bang-gia-noi-that/">bảng giá</a>.</p>"""
    faq = [("Tủ quần áo sâu bao nhiêu là đủ?", "Khoảng 55 – 60 cm để móc áo treo ngang không chạm cánh."),
           ("Tủ cánh lùa có bền không?", "Bền nếu dùng ray tốt và cánh không quá lớn; cánh lùa cao kịch trần nên chia đố hoặc dùng ray chịu tải."),
           ("Tủ quần áo 2,4 m giá bao nhiêu?", "Tủ rộng 2,4 m cao 2,6 m (6,24 m² mặt đứng) theo giá tham khảo của VND Home từ khoảng 10,9 triệu đồng, chưa VAT.")]
    return art("tu-quan-ao-canh-lua-hay-canh-mo", "Tủ quần áo cánh lùa hay cánh mở? Kích thước chuẩn và cách tính giá | VND Home", "Tủ quần áo cánh lùa hay cánh mở, kích thước bao nhiêu?",
               "So sánh tủ quần áo cánh lùa và cánh mở, kích thước chuẩn từng khoang, có nên làm kịch trần và cách tính giá theo m² mặt đứng.",
               "ngu-3", "Phòng ngủ tông xám với giường bọc nệm trắng", "So sánh hai kiểu cánh, kích thước chuẩn từng khoang và cách tự tính giá theo m² mặt đứng.", body, faq)

def bep_gia():
    body = """<h2 id="tinh-theo-gi">Giá tủ bếp được tính theo gì?</h2>
<p>Có hai cách phổ biến: tính theo mét dài (tủ trên, tủ dưới) và tính theo bóc tách thực tế. VND Home báo giá tủ bếp theo <strong>bóc tách</strong>: từ bản 3D đã chốt, phần mềm tính đúng số tấm ván, số mét dán cạnh, bản lề, ray, phụ kiện và công thợ. Cách này phản ánh đúng chi phí của chính căn bếp, không bị đội giá ở bếp nhiều góc hoặc nhiều ngăn kéo.</p>
<h2 id="cac-dong">Một báo giá tủ bếp đầy đủ gồm những dòng nào?</h2>
<ul class="checks"><li>Thân tủ dưới: MDF chống ẩm lõi xanh, độ dày, bề mặt</li><li>Thân tủ trên: loại ván, bề mặt</li><li>Cánh tủ: Melamine, Laminate hoặc Acrylic, màu</li><li>Phụ kiện: bản lề, ray ngăn kéo, giá bát, thùng gạo, phụ kiện góc</li><li>Chân nhựa, tấm lót chậu, nẹp, chỉ chân tủ</li><li>Đá mặt bếp, kính ốp bếp (đặt ngoài theo kích thước)</li><li>Vận chuyển, lắp đặt</li></ul>
<h2 id="tang-giam">Điều gì làm giá tủ bếp chênh nhau?</h2>
<p>Cùng một chiều dài, tủ bếp có thể chênh nhau nhiều vì: ván chống ẩm hay thường, cánh Acrylic hay Melamine, số ngăn kéo, phụ kiện nhập hay phổ thông, tủ trên kịch trần hay không, có đá và kính hay chưa. Khi so sánh báo giá, hãy so từng dòng thay vì chỉ nhìn tổng.</p>
<h2 id="so-sanh">Cách so sánh báo giá giữa các đơn vị</h2>
<ol><li>Yêu cầu ghi rõ loại ván và độ dày cho thân và cánh.</li><li>Yêu cầu ghi hãng và số lượng phụ kiện.</li><li>Kiểm tra đá, kính, lắp đặt đã nằm trong giá chưa.</li><li>Đối chiếu kích thước trong báo giá với bản 3D.</li></ol>
<p>Muốn có giá chính xác cho căn bếp của mình, anh chị <a href="/lien-he/">hẹn lịch đo</a>; VND Home gửi bản 3D và báo giá bóc tách miễn phí. Xem thêm <a href="/tu-bep-hai-phong/">tủ bếp MDF chống ẩm tại Hải Phòng</a>.</p>"""
    faq = [("Tủ bếp MDF tính giá theo mét dài hay theo bóc tách?", "VND Home báo giá theo bóc tách từ bản 3D: từng tấm ván, phụ kiện, công thợ, đá, kính, nên sát với chi phí thật của căn bếp."),
           ("Báo giá tủ bếp đã gồm đá mặt bếp chưa?", "Đá và kính được ghi thành dòng riêng trong báo giá để chủ nhà thấy rõ và có thể chọn."),
           ("Bao lâu thì nhận được báo giá?", "Sau khi đo và chốt phương án 3D, báo giá bóc tách được gửi qua Zalo.")]
    return art("bao-gia-tu-bep-mdf", "Giá làm tủ bếp gỗ MDF 2026: báo giá tính theo gì, gồm những dòng nào? | VND Home", "Giá làm tủ bếp gỗ MDF: báo giá tính theo gì và gồm những dòng nào?",
               "Cách tính giá tủ bếp MDF theo bóc tách, các dòng cần có trong báo giá, yếu tố làm giá chênh và cách so sánh báo giá giữa các đơn vị.",
               "bep-2", "Bếp trắng tân cổ điển với tay nắm da", "Hiểu từng dòng trong báo giá để so sánh đúng và không bị phát sinh.", body, faq)

def phong_ngu_nho():
    body = """<h2 id="nguyen-tac">Nguyên tắc cho phòng ngủ nhỏ</h2>
<p>Phòng ngủ chung cư phổ biến 9 – 12 m². Muốn rộng hơn, đồ phải làm theo đúng kích thước và tận dụng chiều cao: tủ kịch trần, giường có ngăn kéo, bàn làm việc gắn tường.</p>
<h2 id="bo-tri">Bố trí đồ thế nào?</h2>
<ul class="checks"><li>Giường đặt sát tường dài, chừa lối đi tối thiểu khoảng 60 cm</li><li>Tủ áo cánh lùa nếu lối đi trước tủ hẹp</li><li>Giường hộp có ngăn kéo thay cho tủ chứa chăn riêng</li><li>Bàn trang điểm hoặc bàn làm việc gắn liền tủ áo</li><li>Kệ treo tường thay tab đầu giường to</li></ul>
<h2 id="mau-sac">Màu sắc và vật liệu</h2>
<p>Tông sáng (trắng, kem, vân gỗ sồi nhạt) làm phòng trông rộng hơn. Cánh tủ cùng màu tường giúp tủ “lẫn” vào tường. MDF thường phủ Melamine là đủ bền cho phòng ngủ khô ráo; tường hướng ngoài hay ẩm thì dùng MDF chống ẩm.</p>
<h2 id="dong-bo">Làm đồng bộ một lần</h2>
<p>Làm tủ áo, giường, bàn cùng một lần giúp màu ván đồng nhất và tiết kiệm chuyến đo, chuyến lắp. Xem <a href="/giuong-ngu-hai-phong/">giường ngủ</a>, <a href="/tu-quan-ao-hai-phong/">tủ quần áo</a> và <a href="/noi-that-chung-cu-hai-phong/">nội thất chung cư trọn gói</a> của VND Home.</p>"""
    faq = [("Phòng ngủ 10 m² nên đặt giường bao nhiêu?", "Giường 1m6 thường vừa, chừa được lối đi và tủ áo; giường 1m8 cần phòng rộng hơn."),
           ("Phòng nhỏ nên dùng tủ cánh lùa không?", "Nên nếu lối đi trước tủ dưới khoảng 60 cm."),
           ("Có nên dùng giường có ngăn kéo?", "Nên, ngăn kéo dưới gầm thay được một tủ chứa chăn màn.")]
    return art("noi-that-phong-ngu-nho-chung-cu", "Nội thất phòng ngủ nhỏ chung cư: bố trí, màu sắc, đồ gỗ MDF | VND Home", "Làm nội thất phòng ngủ nhỏ chung cư cho rộng và gọn",
               "Cách bố trí nội thất phòng ngủ nhỏ chung cư 9 – 12 m²: tủ áo kịch trần, giường có ngăn kéo, màu sáng, làm đồng bộ bằng gỗ MDF.",
               "ngu-5", "Phòng ngủ sáng màu với đầu giường bọc nệm", "Bố trí, màu sắc và đồ gỗ đóng theo kích thước để phòng ngủ 9 – 12 m² rộng và gọn hơn.", body, faq)


def mdf_mfc_plywood():
    body = """<h2 id="tong-quan">Ba loại gỗ công nghiệp phổ biến</h2>
<div class="tw"><table class="tbl"><thead><tr><th></th><th>MDF</th><th>MFC (ván dăm phủ Melamine)</th><th>Plywood (ván ép lớp)</th></tr></thead><tbody>
<tr><td>Cấu tạo</td><td>Sợi gỗ mịn ép keo</td><td>Dăm gỗ ép, phủ sẵn Melamine</td><td>Nhiều lớp gỗ lạng mỏng dán chéo thớ</td></tr>
<tr><td>Bề mặt cạnh</td><td>Mịn, cắt CNC, phay chỉ, sơn được</td><td>Cạnh dăm thô, chỉ dán cạnh</td><td>Thấy rõ các lớp</td></tr>
<tr><td>Bắt vít</td><td>Tốt</td><td>Trung bình, dễ toác nếu tháo lắp nhiều</td><td>Rất tốt</td></tr>
<tr><td>Chịu ẩm</td><td>Bản chống ẩm lõi xanh khá tốt</td><td>Bản chống ẩm khá</td><td>Tốt (loại keo chịu nước)</td></tr>
<tr><td>Giá</td><td>Trung bình</td><td>Thấp</td><td>Cao hơn</td></tr>
<tr><td>Hợp với</td><td>Tủ bếp, tủ áo, cánh phủ Laminate, Acrylic, sơn</td><td>Tủ văn phòng, tủ áo giá rẻ</td><td>Khung chịu lực, tủ lavabo, đồ cần chắc</td></tr></tbody></table></div>
<h2 id="vi-sao-mdf">Vì sao VND Home dùng MDF làm vật liệu chính?</h2>
<p>MDF mịn và đồng đều nên máy CNC cắt, khoan, phay chính xác; mép cắt sạch để dán cạnh kín; phủ được nhiều loại bề mặt từ Melamine đến Acrylic bóng gương. Với bếp và khu vực ẩm, xưởng dùng MDF chống ẩm lõi xanh. Xem thêm <a href="/kien-thuc/go-mdf-chong-am-la-gi/">MDF chống ẩm là gì</a>.</p>
<h2 id="khi-nao-plywood">Khi nào nên cân nhắc Plywood?</h2>
<p>Tủ lavabo sát sàn nhà tắm, khung đỡ chịu tải lớn hoặc đồ hay tháo lắp. Chi phí cao hơn, nên chỉ dùng ở chỗ thật sự cần.</p>
<h2 id="chon">Chọn nhanh theo vị trí</h2>
<ul class="checks"><li>Tủ bếp dưới, tủ lavabo: MDF chống ẩm lõi xanh (hoặc Plywood nếu sát nước)</li><li>Tủ bếp trên, tủ áo, giường, kệ tivi: MDF thường hoặc chống ẩm tùy độ ẩm phòng</li><li>Đồ văn phòng giá rẻ: MFC</li></ul>"""
    faq = [("MDF và MFC loại nào tốt hơn?", "MDF mịn, bắt vít và chịu ẩm (bản lõi xanh) tốt hơn, phủ được nhiều bề mặt; MFC rẻ hơn nhưng cạnh thô, hợp đồ văn phòng giá rẻ."),
           ("Plywood có tốt hơn MDF không?", "Plywood chắc và chịu nước tốt hơn nhưng giá cao, bề mặt kém mịn; MDF hợp hơn cho cánh tủ và đồ cần đẹp, đều màu."),
           ("Tủ bếp nên dùng MDF hay MFC?", "Nên dùng MDF chống ẩm lõi xanh cho tủ bếp dưới vì chịu ẩm và bắt vít tốt hơn.")]
    return art("so-sanh-mdf-mfc-plywood", "So sánh gỗ MDF, MFC và Plywood: loại nào cho tủ bếp, tủ áo? | VND Home", "So sánh gỗ MDF, MFC và Plywood: chọn loại nào?",
               "So sánh gỗ công nghiệp MDF, MFC và Plywood về cấu tạo, chịu ẩm, bắt vít, giá và nên dùng cho tủ bếp, tủ áo, tủ lavabo ở đâu.",
               "ban-1", "Kệ và bàn gỗ sáng màu gắn tường", "Cấu tạo, độ bền, chịu ẩm, giá và vị trí nên dùng của ba loại ván phổ biến nhất.", body, faq)

def chon_xuong():
    body = """<h2 id="xuong-hay-cong-ty">Đặt xưởng hay công ty thiết kế?</h2>
<p>Công ty thiết kế mạnh về ý tưởng nhưng thường đặt xưởng khác sản xuất. Xưởng sản xuất trực tiếp kiểm soát vật liệu, kích thước, tiến độ và giá sát chi phí hơn. Cách tốt nhất là chọn đơn vị vừa có xưởng vừa dựng được 3D theo số đo thật.</p>
<h2 id="checklist">8 điều nên kiểm tra trước khi đặt cọc</h2>
<ol><li>Có xưởng thật không: địa chỉ cụ thể, có thể đến xem máy móc.</li><li>Có pháp nhân: tên công ty, mã số doanh nghiệp tra cứu được trên Cổng thông tin quốc gia về đăng ký doanh nghiệp.</li><li>Có đo tận nơi và dựng 3D theo số đo thật, không chỉ gửi ảnh mẫu.</li><li>Báo giá ghi rõ loại ván, độ dày, bề mặt, phụ kiện từng hạng mục.</li><li>Hợp đồng ghi lịch sản xuất, lắp đặt, các đợt thanh toán.</li><li>Có chính sách bảo hành bằng văn bản.</li><li>Có công trình thật hoặc khách cũ để tham khảo.</li><li>Đánh giá trên Google Maps từ khách thật.</li></ol>
<h2 id="dau-hieu">Dấu hiệu nên cẩn thận</h2>
<ul><li>Báo giá trọn gói một con số, không tách hạng mục, không ghi vật liệu.</li><li>Đòi đặt cọc lớn trước khi có bản 3D.</li><li>Không cho xem xưởng, không có địa chỉ rõ ràng.</li><li>Giá rẻ bất thường so với mặt bằng.</li></ul>
<h2 id="vnd-home">Thông tin để anh chị kiểm tra VND Home</h2>
<p>VND Home thuộc <strong>Công ty TNHH VND Capital</strong>, mã số doanh nghiệp <strong>0202358493</strong>, trụ sở đăng ký tại Thôn Đồng Cống, xã Tiên Lãng, TP Hải Phòng; xưởng sản xuất tại Kiến Hưng, Kiến Thụy, Hải Phòng. Xưởng dùng máy CNC router 4 đầu; đo tận nơi, 3D miễn phí, báo giá bóc tách từng tấm ván. Anh chị có thể gọi 0785 552 222 để hẹn đến xem xưởng. Xem <a href="/xuong-noi-that-hai-phong/">xưởng sản xuất</a> và <a href="/quy-trinh/">quy trình 8 bước</a>.</p>"""
    faq = [("Làm sao biết xưởng nội thất có uy tín?", "Kiểm tra địa chỉ xưởng thật, mã số doanh nghiệp, báo giá ghi rõ vật liệu từng hạng mục, hợp đồng có lịch thanh toán và bảo hành, cùng đánh giá của khách thật."),
           ("Nên đặt cọc bao nhiêu?", "Chỉ đặt cọc sau khi đã chốt 3D và báo giá chi tiết; tại VND Home đợt cọc là 50% khi ký hợp đồng."),
           ("Xưởng nội thất VND Home ở đâu?", "Xưởng ở Kiến Hưng, Kiến Thụy, Hải Phòng, mở cửa 8:00 – 17:30. Gọi 0785 552 222 để hẹn.")]
    return art("kinh-nghiem-chon-xuong-noi-that", "Kinh nghiệm chọn xưởng nội thất uy tín: 8 điều cần kiểm tra | VND Home", "Kinh nghiệm chọn xưởng nội thất uy tín ở Hải Phòng",
               "8 điều cần kiểm tra trước khi đặt cọc làm nội thất: xưởng thật, pháp nhân, 3D theo số đo, báo giá chi tiết, hợp đồng, bảo hành và dấu hiệu cần cẩn thận.",
               "thiet-ke", "Bản vẽ kỹ thuật trên bàn làm việc", "Tám điều nên kiểm tra trước khi đặt cọc, và các dấu hiệu nên cẩn thận.", body, faq)

def lavabo():
    body = """<h2 id="vi-sao">Vì sao tủ nhà tắm, lô gia dễ hỏng?</h2>
<p>Nhà tắm và lô gia là nơi ẩm nhất nhà: hơi nước, nước bắn, nước lau sàn. Tủ hỏng thường bắt đầu từ cạnh ván hở và đáy tủ chạm sàn ướt.</p>
<h2 id="tu-lavabo">Làm tủ lavabo bền</h2>
<ul class="checks"><li>Dùng MDF chống ẩm lõi xanh hoặc Plywood chịu nước</li><li>Dán cạnh kín tất cả các cạnh, kể cả cạnh khuất</li><li>Tủ treo tường hoặc kê chân cao, không đặt sát sàn ướt</li><li>Khoét lỗ xi phông, ống nước chính xác, bơm keo kín mép lỗ</li><li>Bản lề, tay nắm chống gỉ</li></ul>
<h2 id="tu-may-giat">Tủ máy giặt ở lô gia</h2>
<p>Tủ máy giặt cần chừa khoảng hở cho máy rung (thường 2 – 3 cm mỗi bên), lỗ thoát khí phía sau, chỗ cho đường cấp, thoát nước và ổ điện. Nếu lô gia bị nắng mưa hắt, nên có cánh che và dùng MDF chống ẩm phủ Laminate.</p>
<h2 id="kich-thuoc">Kích thước tham khảo</h2>
<ul><li>Tủ lavabo: cao mặt chậu khoảng 80 – 85 cm, sâu 45 – 50 cm.</li><li>Tủ máy giặt cửa trước: khoang rộng theo máy cộng 4 – 6 cm, phía trên làm kệ để bột giặt.</li></ul>
<p>Xem <a href="/noi-that-chung-cu-hai-phong/">nội thất chung cư trọn gói</a> hoặc <a href="/lien-he/">hẹn lịch đo</a>.</p>"""
    faq = [("Tủ lavabo nên dùng gỗ gì?", "MDF chống ẩm lõi xanh dán cạnh kín, hoặc Plywood chịu nước cho tủ sát sàn."),
           ("Tủ máy giặt cần chừa khe bao nhiêu?", "Thường 2 – 3 cm mỗi bên để máy rung không chạm tủ, kèm lỗ thoát khí phía sau."),
           ("Lô gia hay bị mưa hắt có làm tủ gỗ được không?", "Được nếu dùng MDF chống ẩm phủ Laminate, dán cạnh kín và có cánh che, nhưng nên hạn chế mưa hắt trực tiếp.")]
    return art("tu-lavabo-tu-may-giat-chong-am", "Tủ lavabo, tủ máy giặt gỗ MDF chống ẩm: làm sao cho bền? | VND Home", "Tủ lavabo, tủ máy giặt chống ẩm: làm sao cho bền?",
               "Cách làm tủ lavabo nhà tắm và tủ máy giặt lô gia bằng gỗ MDF chống ẩm cho bền: vật liệu, dán cạnh, chân tủ, khe hở máy giặt, kích thước tham khảo.",
               "ke-1", "Tủ treo vân gỗ trong phòng tắm", "Vật liệu, chi tiết thi công và kích thước để tủ ở nơi ẩm nhất nhà dùng được lâu.", body, faq)

def noi_that_hp():
    body = """<h2 id="khi-hau">1. Khí hậu Hải Phòng: nồm ẩm và hơi muối</h2>
<p>Hải Phòng nằm sát biển, mùa xuân thường có những đợt nồm ẩm kéo dài, tường và sàn đọng nước. Các căn hộ gần biển hoặc tầng thấp còn chịu thêm hơi muối. Đây là lý do nội thất gỗ công nghiệp ở Hải Phòng cần chú ý chống ẩm hơn nhiều nơi khác.</p>
<ul class="checks"><li>Tủ bếp dưới, tủ lavabo, tủ sát tường ngoài: dùng <a href="/kien-thuc/go-mdf-chong-am-la-gi/">MDF chống ẩm lõi xanh</a></li><li>Dán cạnh kín cả cạnh khuất, chân tủ nhựa cách sàn</li><li>Bản lề, ray, tay nắm loại chống gỉ</li><li>Tủ áo áp tường ngoài nên chừa khe thoáng phía sau</li></ul>
<h2 id="thoi-diem">2. Thời điểm làm nội thất</h2>
<p>Nên đo khi căn hộ đã xong trần, sơn bả, ốp lát. Nếu nhận nhà vào mùa nồm, hãy để tường khô hẳn rồi mới lắp tủ sát tường, tránh hơi ẩm bị nhốt sau lưng tủ.</p>
<h2 id="chung-cu">3. Quy định thi công ở chung cư</h2>
<p>Phần lớn các tòa chung cư ở Hải Phòng yêu cầu đăng ký thi công với ban quản lý, giới hạn giờ gây ồn và quy định dùng thang máy chở hàng. Vì vậy nên chọn đơn vị cắt, khoan sẵn ở xưởng, lên công trình chỉ lắp ráp: nhanh, ít bụi, ít ồn.</p>
<h2 id="nha-pho">4. Nhà phố, nhà ống: hẹp, sâu, nhiều tầng</h2>
<p>Nhà ống ở nội thành Hải Phòng thường rộng 4 – 5 m, nhiều tầng, cầu thang hẹp. Đồ cần chia module nhỏ để đưa lên tầng, tận dụng gầm cầu thang và hốc tường. Xem thêm <a href="/noi-that-nha-pho-hai-phong/">nội thất nhà phố Hải Phòng</a>.</p>
<h2 id="chon-don-vi">5. Chọn xưởng ở Hải Phòng hay đặt nơi khác?</h2>
<p>Đặt xưởng trong thành phố giúp đo lại nhanh khi cần, lắp đặt và bảo hành không phụ thuộc chuyến xe đường dài. Trước khi đặt cọc, nên kiểm tra xưởng thật, pháp nhân và báo giá chi tiết theo <a href="/kien-thuc/kinh-nghiem-chon-xuong-noi-that/">8 điều cần kiểm tra</a>.</p>
<h2 id="chi-phi">6. Chi phí</h2>
<p>Chi phí cộng theo từng hạng mục: tủ áo theo m² mặt đứng, kệ tivi theo mét dài, giường theo chiếc, tủ bếp theo bóc tách. Xem <a href="/bang-gia-noi-that/">bảng giá tham khảo</a> và <a href="/kien-thuc/chi-phi-noi-that-chung-cu-2-phong-ngu/">ví dụ tính chi phí căn 2 phòng ngủ</a>.</p>
<h2 id="vnd-home">7. VND Home làm nội thất ở Hải Phòng thế nào?</h2>
<p>Xưởng VND Home ở Kiến Thụy, Hải Phòng: đo tận nơi, dựng 3D miễn phí, cắt ván bằng máy CNC 4 đầu, dán cạnh kín, lắp đặt và bảo hành 24 tháng. Xem <a href="/noi-that-chung-cu-hai-phong/">nội thất chung cư trọn gói</a> hoặc gọi 0785 552 222.</p>"""
    faq = [("Làm nội thất ở Hải Phòng có cần ván chống ẩm không?", "Nên dùng MDF chống ẩm lõi xanh cho tủ bếp dưới, tủ lavabo và tủ sát tường ngoài vì Hải Phòng có mùa nồm ẩm và gần biển."),
           ("Mùa nồm có nên lắp tủ không?", "Nên chờ tường khô hẳn rồi mới lắp tủ sát tường; ván đã cắt sẵn ở xưởng có thể lắp ngay khi tường khô."),
           ("Xưởng nội thất VND Home ở đâu tại Hải Phòng?", "Ở Kiến Hưng, Kiến Thụy, Hải Phòng, mở cửa 8:00 – 17:30. Gọi 0785 552 222 để hẹn.")]
    return art("lam-noi-that-o-hai-phong-can-biet", "Làm nội thất ở Hải Phòng: 7 điều cần biết (nồm ẩm, chung cư, chi phí) | VND Home", "Làm nội thất ở Hải Phòng: 7 điều cần biết trước khi đặt",
               "Kinh nghiệm làm nội thất ở Hải Phòng: khí hậu nồm ẩm ven biển, chọn ván chống ẩm, quy định thi công chung cư, nhà ống nhiều tầng, chi phí và chọn xưởng.",
               "khach-1", "Phòng khách căn hộ có vách gỗ và tủ thấp", "Khí hậu nồm ẩm ven biển, quy định chung cư, nhà ống nhiều tầng: những điều riêng của Hải Phòng ảnh hưởng tới chất lượng và chi phí nội thất.", body, faq)

def xuong_vs_do_san():
    body = """<h2 id="so-sanh">So sánh nhanh</h2>
<div class="tw"><table class="tbl"><thead><tr><th></th><th>Đặt làm tại xưởng</th><th>Mua đồ làm sẵn</th></tr></thead><tbody>
<tr><td>Kích thước</td><td>Đúng từng centimet theo số đo nhà</td><td>Kích thước cố định, dễ hở hoặc không vừa</td></tr>
<tr><td>Tận dụng không gian</td><td>Kịch trần, theo dầm, góc chết, gầm cầu thang</td><td>Khó tận dụng góc, nóc tủ đọng bụi</td></tr>
<tr><td>Vật liệu</td><td>Chọn loại ván, bề mặt, phụ kiện từng chỗ</td><td>Theo mẫu có sẵn, ít thông tin vật liệu</td></tr>
<tr><td>Màu sắc</td><td>Đồng bộ cả căn</td><td>Ghép nhiều nơi dễ lệch tông</td></tr>
<tr><td>Thời gian</td><td>Khoảng 5 – 15 ngày làm việc sau khi chốt</td><td>Có ngay nếu còn hàng</td></tr>
<tr><td>Giá</td><td>Theo bóc tách thực tế, sát chi phí</td><td>Rẻ với món nhỏ, đắt khi cần nhiều món lớn</td></tr></tbody></table></div>
<h2 id="khi-nao-xuong">Khi nào nên đặt làm tại xưởng?</h2>
<ul class="checks"><li>Tủ bếp, tủ áo kịch trần, vách tivi: món gắn với kích thước tường</li><li>Căn hộ có cột, dầm, hộp kỹ thuật, tường lệch</li><li>Muốn cả căn một màu, một phong cách</li><li>Nhà ống cần tận dụng gầm cầu thang, hốc tường</li></ul>
<h2 id="khi-nao-do-san">Khi nào mua đồ sẵn hợp lý?</h2>
<ul><li>Món rời không gắn tường: ghế, bàn ăn, sofa, kệ nhỏ</li><li>Cần ngay trong vài ngày</li><li>Nhà thuê ngắn hạn</li></ul>
<h2 id="ket-hop">Cách kết hợp tiết kiệm nhất</h2>
<p>Đặt xưởng làm phần cố định (tủ bếp, tủ áo, kệ tivi, vách ốp, tủ giày) để vừa khít và bền; mua sẵn phần rời (sofa, ghế, bàn ăn). Đặt thẳng tại xưởng nội thất ở Hải Phòng thì không qua trung gian, báo giá rõ từng tấm ván. Xem <a href="/xuong-noi-that-hai-phong/">xưởng VND Home</a> và <a href="/bang-gia-noi-that/">bảng giá</a>.</p>"""
    faq = [("Đặt xưởng làm nội thất có đắt hơn mua sẵn không?", "Với món nhỏ, đồ sẵn thường rẻ hơn. Với tủ bếp, tủ áo kịch trần, vách tivi, đặt xưởng thường hợp lý hơn vì vừa khít, bền và giá theo bóc tách thực tế."),
           ("Đặt xưởng mất bao lâu?", "Tại VND Home khoảng 5 – 7 ngày với tủ bếp, 7 – 15 ngày làm việc với căn hộ 2 phòng ngủ sau khi chốt thiết kế và đặt cọc."),
           ("Xưởng có làm đồ rời như bàn, giường không?", "Có, VND Home làm giường, bàn làm việc, bàn trang điểm bằng MDF theo kích thước yêu cầu.")]
    return art("dat-xuong-hay-mua-do-noi-that-san", "Đặt xưởng nội thất hay mua đồ làm sẵn? So sánh chi phí, độ bền | VND Home", "Đặt xưởng nội thất hay mua đồ làm sẵn: chọn thế nào?",
               "So sánh đặt làm nội thất tại xưởng và mua đồ làm sẵn về kích thước, vật liệu, thời gian, giá; khi nào nên đặt xưởng ở Hải Phòng và cách kết hợp tiết kiệm.",
               "khach-5", "Phòng khách với tủ kệ âm tường đóng theo kích thước", "Kích thước, vật liệu, thời gian và chi phí: khi nào nên đặt xưởng làm, khi nào mua sẵn là đủ.", body, faq)

ARTICLES = [noi_that_hp, xuong_vs_do_san, mdf, chi_phi, tu_bep_guide, kinh_nghiem, tu_ao_guide, bep_gia, phong_ngu_nho, mdf_mfc_plywood, chon_xuong, lavabo]
