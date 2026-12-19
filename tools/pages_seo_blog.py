# -*- coding: utf-8 -*-
# Đợt bài theo kế hoạch SEO 19/12/2026: bàn thờ, vách tivi, tủ bếp
from vnd import *
from pages_blog import art
from pages_ngach_blog import act, QUY_TRINH

def kich_thuoc_ban_tho():
    body = f"""<h2 id="van-de">Vì sao kích thước bàn thờ làm nhiều gia đình băn khoăn?</h2>
<p>Bàn thờ là đồ dùng lâu năm và gắn với việc thờ cúng, nên gia chủ thường muốn chọn số đo "đẹp", vừa vị trí và đủ chỗ cho bát hương, đèn, lọ hoa, mâm quả. Bàn thờ bán sẵn lại có vài cỡ cố định: chung cư thì to quá, nhà phố thì nhỏ so với bức tường.</p>
<h2 id="pho-bien">Kích thước bàn thờ treo tường hay dùng</h2>
<p>Bàn thờ treo tường hợp với chung cư, phòng khách nhỏ hoặc nơi không có phòng thờ riêng. Các số đo nhiều gia đình hay chọn (sâu × rộng):</p>
<div class="tw"><table class="tbl"><thead><tr><th>Kiểu</th><th>Sâu × rộng hay dùng</th><th>Hợp với</th></tr></thead><tbody>
<tr><td>Bàn thờ treo nhỏ</td><td>48 × 69 cm</td><td>Chung cư, thờ một bát hương</td></tr>
<tr><td>Bàn thờ treo vừa</td><td>48 × 81 cm</td><td>Chung cư, phòng khách, thờ gia tiên kèm ảnh</td></tr>
<tr><td>Bàn thờ treo rộng, hai tầng</td><td>Theo bức tường, thường từ 81 cm trở lên</td><td>Thờ Phật ở trên, gia tiên ở dưới</td></tr></tbody></table></div>
<h2 id="dung">Kích thước bàn thờ đứng, tủ thờ hay dùng</h2>
<p>Bàn thờ đứng và tủ thờ có chân hoặc tủ phía dưới, hợp nhà phố, phòng thờ tầng tum hoặc chung cư có góc rộng. Chiều sâu hay dùng là <strong>61 cm</strong>, chiều rộng <strong>107 cm, 127 cm hoặc 153 cm</strong> tùy bức tường.</p>
<h2 id="lo-ban">Có cần theo thước Lỗ Ban không?</h2>
<p>Nhiều gia đình đo bàn thờ theo thước Lỗ Ban để số đo rơi vào cung tốt. Cách xem thước và loại thước dùng cho đồ thờ có nhiều ý kiến khác nhau, nên nếu gia đình đã có thầy xem hoặc có số đo riêng, anh chị chỉ cần báo số đo đó. Xưởng cắt CNC nên làm đúng từng mm theo số đo gia chủ chọn.</p>
<h2 id="chon">Cách chọn kích thước cho đúng vị trí</h2>
<ul><li><b>Đo bức tường trước</b>: bàn thờ nên cân giữa tường, hai bên chừa khoảng thở.</li><li><b>Tính đồ thờ</b>: bát hương, đèn, lọ hoa, mâm quả, ảnh thờ cần bao nhiêu chiều sâu.</li><li><b>Chiều cao treo</b>: mặt bàn thờ thường cao hơn tầm mắt người đứng; phía trên chừa đủ chỗ cho khói hương và tấm chống nóng.</li><li><b>Tường chịu lực</b>: bàn thờ treo cần tường gạch hoặc bê tông; tường thạch cao nên chọn bàn thờ đứng.</li></ul>
<p>Xem các kiểu bàn thờ VND Home làm ở trang <a href="/ban-tho-go-mdf-hai-phong/">bàn thờ gỗ MDF</a>.</p>
<h2 id="quy-trinh">Quy trình đóng bàn thờ tại VND Home</h2>{QUY_TRINH}
{act("Cần đóng bàn thờ đúng số đo nhà mình?", "Nhắn Zalo ảnh vị trí đặt, chiều rộng bức tường và số đo gia đình muốn. Xưởng tư vấn kiểu bàn thờ và gửi giá sơ bộ.")}"""
    faq = [("Bàn thờ treo tường chung cư nên rộng bao nhiêu?", "Nhiều gia đình chọn bàn thờ treo sâu 48 cm, rộng 69 cm hoặc 81 cm cho chung cư. Kích thước cuối cùng nên theo bức tường và số đồ thờ."),
           ("Bàn thờ đứng sâu bao nhiêu?", "Bàn thờ đứng, tủ thờ thường sâu khoảng 61 cm, rộng 107 cm, 127 cm hoặc 153 cm tùy vị trí."),
           ("Xưởng có làm bàn thờ theo số đo Lỗ Ban của gia đình không?", "Có. Gia chủ báo số đo, xưởng cắt CNC đúng từng mm theo số đo đó.")]
    return art("kich-thuoc-ban-tho-treo-tuong", "Kích thước bàn thờ treo tường, bàn thờ đứng hay dùng và cách chọn | VND Home",
               "Kích thước bàn thờ treo tường và bàn thờ đứng: số đo hay dùng, cách chọn cho đúng vị trí",
               "Kích thước bàn thờ treo tường hay dùng 48 × 69 cm, 48 × 81 cm; bàn thờ đứng sâu 61 cm, rộng 107, 127, 153 cm. Cách chọn theo bức tường, đồ thờ và thước Lỗ Ban.",
               "tho-1", "Tủ thờ gỗ liền tường, ô thờ giữa có đèn hắt", "Bảng số đo bàn thờ treo và bàn thờ đứng hay dùng, cách chọn theo bức tường, đồ thờ và chiều cao treo.", body, faq)

def mau_ban_tho_chung_cu():
    body = f"""<h2 id="van-de">Chung cư không có phòng thờ, đặt bàn thờ thế nào cho trang nghiêm?</h2>
<p>Căn hộ chung cư thường không có phòng thờ riêng, nên bàn thờ phải đặt ở phòng khách, góc phòng ăn hoặc một phòng nhỏ. Cái khó là vừa trang nghiêm, vừa không làm phòng chật, vừa hợp màu với nội thất hiện đại.</p>
<h2 id="mau">5 kiểu bàn thờ chung cư hay làm</h2>
<h3>1. Bàn thờ treo tường đơn giản</h3><p>Một tấm bàn thờ treo chắc vào tường, phía dưới để trống. Gọn nhất, hợp phòng khách nhỏ. Kích thước hay dùng 48 × 69 cm hoặc 48 × 81 cm.</p>
<h3>2. Bàn thờ treo có hộc kéo</h3><p>Phía dưới mặt bàn thờ có một hộc kéo nông để cất hương, nến, giấy lễ. Không cần thêm tủ riêng.</p>
<h3>3. Bàn thờ treo kèm vách ốp sau lưng</h3><p>Ốp một mảng vách gỗ vân ấm phía sau, có đèn hắt nhẹ. Khu thờ tách biệt với bức tường phòng khách mà không cần xây vách.</p>
<h3>4. Tủ thờ đứng có cánh</h3><p>Bàn thờ phía trên, tủ cánh phía dưới cất đồ lễ, mâm, đĩa. Hợp căn hộ có góc rộng hoặc phòng nhỏ dành riêng để thờ.</p>
<h3>5. Bàn thờ hai tầng</h3><p>Tầng trên thờ Phật, tầng dưới thờ gia tiên. Cần bức tường đủ cao và chắc.</p>
<h2 id="mau-sac">Màu và bề mặt nên chọn</h2>
<p>Bàn thờ gỗ MDF thường phủ Melamine hoặc Laminate vân gỗ màu óc chó, gõ đỏ, sồi đậm để trang nghiêm. Nếu phòng khách màu sáng, có thể chọn vân gỗ trung tính và làm nổi khu thờ bằng vách ốp và đèn. Bề mặt Laminate chịu nhiệt tốt hơn ở khu thắp hương.</p>
<h2 id="luu-y">Lưu ý khi đặt bàn thờ ở chung cư</h2>
<ul><li>Tựa vào tường chắc, không đối diện cửa nhà vệ sinh, phía trên không phải lối đi.</li><li>Chừa tấm chống nóng phía trên chỗ thắp hương.</li><li>Đi dây đèn âm trong ván, có công tắc riêng.</li><li>Hướng đặt cụ thể gia đình nên hỏi người có chuyên môn phong thủy.</li></ul>
<p>Xem thêm <a href="/kien-thuc/kich-thuoc-ban-tho-treo-tuong/">kích thước bàn thờ treo tường</a> và trang <a href="/ban-tho-go-mdf-hai-phong/">bàn thờ gỗ MDF</a>.</p>
<h2 id="quy-trinh">Quy trình đóng bàn thờ tại VND Home</h2>{QUY_TRINH}
{act("Muốn xem bàn thờ trên bản 3D căn hộ nhà mình?", "Nhắn Zalo ảnh vị trí và kích thước bức tường. Xưởng dựng 3D miễn phí để anh chị xem trước khi làm.")}"""
    faq = [("Chung cư nên làm bàn thờ treo hay bàn thờ đứng?", "Căn hộ nhỏ thường chọn bàn thờ treo cho gọn; căn hộ có góc rộng hoặc phòng riêng có thể làm tủ thờ đứng để có chỗ cất đồ lễ."),
           ("Bàn thờ chung cư nên màu gì?", "Thường chọn vân gỗ ấm như óc chó, gõ đỏ, sồi đậm. Phòng màu sáng có thể chọn vân trung tính và làm nổi khu thờ bằng vách ốp, đèn hắt."),
           ("Có làm vách ốp sau bàn thờ không?", "Có, vách ốp gỗ MDF vân gỗ kèm đèn hắt, làm cùng lúc với bàn thờ.")]
    return art("mau-ban-tho-chung-cu", "Mẫu bàn thờ chung cư đẹp: 5 kiểu bàn thờ treo tường, tủ thờ gỗ MDF | VND Home",
               "Mẫu bàn thờ chung cư đẹp: 5 kiểu vừa trang nghiêm vừa gọn",
               "5 mẫu bàn thờ chung cư: treo tường đơn giản, có hộc kéo, kèm vách ốp, tủ thờ đứng, bàn thờ hai tầng. Cách chọn màu, bề mặt và lưu ý khi đặt bàn thờ trong căn hộ.",
               "tho-1", "Tủ thờ chung cư làm liền mảng tủ gỗ", "Năm kiểu bàn thờ hay làm cho căn hộ chung cư, cách chọn màu và những lưu ý khi đặt.", body, faq)

def mau_vach_tivi():
    body = f"""<h2 id="van-de">Bức tường tivi quyết định cả phòng khách</h2>
<p>Vào phòng khách, mắt nhìn đầu tiên vào bức tường tivi. Tivi treo trơ trọi trên tường trắng, dây điện lòng thòng, kệ thấp lỏng chỏng đồ là cảnh rất quen. Một mảng vách tivi làm đúng sẽ giấu dây, có chỗ để đồ và làm phòng khách gọn hẳn.</p>
<h2 id="mau">6 kiểu vách tivi gỗ MDF hay làm</h2>
<h3>1. Vách ốp phẳng vân gỗ</h3><p>Ốp một mảng MDF phủ Melamine vân gỗ sau tivi, kệ thấp phía dưới. Đơn giản, giá hợp lý, dễ phối với sofa.</p>
<h3>2. Vách lam sóng</h3><p>Các thanh lam dọc tạo chiều cao cho phòng, thường kết hợp đèn hắt. Hợp phòng khách trần thấp.</p>
<h3>3. Vách tivi kết hợp tủ kịch trần hai bên</h3><p>Hai khoang tủ cao hai bên tivi, ở giữa là vách ốp. Thêm nhiều chỗ chứa đồ cho căn hộ nhỏ.</p>
<h3>4. Vách tivi kết hợp kệ trang trí</h3><p>Một bên vách có kệ hở để sách, đồ trang trí, cây xanh. Bớt cảm giác khối gỗ nặng.</p>
<h3>5. Kệ tivi treo, vách tối giản</h3><p>Kệ treo cách sàn, dễ lau nhà, kết hợp mảng ốp hẹp đúng bằng bề ngang tivi.</p>
<h3>6. Vách tivi phối hai màu</h3><p>Phối vân gỗ với màu trơn (trắng, kem, xám) để phòng sáng mà vẫn ấm.</p>
<h2 id="chon">Chọn kiểu theo phòng nhà mình</h2>
<ul><li><b>Phòng nhỏ chung cư</b>: vách phẳng hoặc kệ treo, màu sáng.</li><li><b>Phòng trần thấp</b>: lam dọc kéo chiều cao.</li><li><b>Nhà thiếu chỗ chứa đồ</b>: vách kết hợp tủ kịch trần.</li><li><b>Nhà phố phòng khách rộng</b>: vách kết hợp kệ trang trí, phối hai màu.</li></ul>
<h2 id="ky-thuat">Những chi tiết kỹ thuật cần chốt trước khi làm</h2>
<ul><li>Cỡ tivi và loại giá treo để chừa khung chịu lực sau vách.</li><li>Vị trí ổ điện, dây mạng, đầu thu, loa để khoét lỗ và đi dây âm.</li><li>Đèn hắt dùng nguồn điện áp thấp, có công tắc riêng.</li></ul>
<p>Xem kích thước theo cỡ tivi ở bài <a href="/kien-thuc/kich-thuoc-vach-tivi-ke-tivi/">kích thước vách tivi, kệ tivi</a> và trang <a href="/ke-tivi-vach-op-hai-phong/">kệ tivi, vách ốp gỗ MDF</a>. Kệ tivi tại VND Home có giá tham khảo từ 1.250.000 đ/mét dài (chưa VAT); vách ốp báo giá theo bóc tách sau khi đo.</p>
<h2 id="quy-trinh">Quy trình làm vách tivi tại VND Home</h2>{QUY_TRINH}
{act("Muốn xem vách tivi trên bản 3D phòng khách nhà mình?", "Nhắn Zalo ảnh bức tường, chiều rộng, chiều cao và cỡ tivi. Xưởng dựng 3D miễn phí và gửi giá.")}"""
    faq = [("Vách tivi gỗ MDF giá bao nhiêu?", "Vách ốp báo giá theo bóc tách sau khi đo (diện tích, bề mặt, lam, đèn). Kệ tivi tại VND Home có giá tham khảo từ 1.250.000 đ/mét dài, chưa VAT."),
           ("Vách tivi lam sóng có khó lau không?", "Lam có khe nên bám bụi hơn vách phẳng; lau bằng chổi lông hoặc khăn ẩm vắt khô định kỳ."),
           ("Có giấu được dây điện sau vách tivi không?", "Có. Xưởng khoét lỗ và chừa máng đi dây âm sau vách theo vị trí ổ điện, đầu thu, loa.")]
    return art("mau-vach-tivi-dep", "Mẫu vách tivi phòng khách đẹp: 6 kiểu vách tivi gỗ MDF | VND Home",
               "Mẫu vách tivi phòng khách đẹp: 6 kiểu làm bằng gỗ MDF và cách chọn",
               "6 mẫu vách tivi gỗ MDF: ốp phẳng vân gỗ, lam sóng, kết hợp tủ kịch trần, kệ trang trí, kệ treo, phối hai màu. Cách chọn theo phòng và chi tiết kỹ thuật cần chốt.",
               "khach-1", "Căn hộ có tủ gỗ kịch trần và vách lam gỗ ngăn phòng ngủ", "Sáu kiểu vách tivi hay làm, kiểu nào hợp phòng nào và những chi tiết cần chốt trước khi làm.", body, faq)

def kich_thuoc_vach_tivi():
    body = f"""<h2 id="van-de">Vách tivi đẹp mà sai kích thước thì vẫn hỏng</h2>
<p>Lỗi hay gặp: mảng vách hẹp hơn tivi, tivi treo quá cao phải ngửa cổ xem, kệ quá sâu chiếm lối đi. Chỉ cần biết cỡ tivi và khoảng cách tới sofa là tính được kích thước hợp lý.</p>
<h2 id="tivi">Kích thước tivi theo inch</h2>
<div class="tw"><table class="tbl"><thead><tr><th>Cỡ tivi (16:9)</th><th>Rộng × cao màn hình (gần đúng)</th><th>Mảng vách nên rộng từ</th></tr></thead><tbody>
<tr><td>43 inch</td><td>95 × 54 cm</td><td>khoảng 1,4 m</td></tr>
<tr><td>55 inch</td><td>122 × 69 cm</td><td>khoảng 1,8 m</td></tr>
<tr><td>65 inch</td><td>144 × 81 cm</td><td>khoảng 2,0 m</td></tr>
<tr><td>75 inch</td><td>166 × 93 cm</td><td>khoảng 2,4 m</td></tr></tbody></table></div>
<p class="small mut">Kích thước màn hình tính theo tỉ lệ 16:9, chưa gồm viền. Mảng vách nên rộng hơn tivi để không bị bí.</p>
<h2 id="ke">Kích thước kệ tivi</h2>
<ul><li><b>Chiều cao kệ</b>: thường 35 – 50 cm tính từ sàn.</li><li><b>Chiều sâu kệ</b>: 35 – 45 cm, đủ cho đầu thu, loa thanh; phòng hẹp có thể làm 30 cm.</li><li><b>Chiều dài kệ</b>: dài hơn tivi, thường bằng hoặc gần bằng mảng vách.</li></ul>
<h2 id="cao">Treo tivi cao bao nhiêu?</h2>
<p>Khi ngồi sofa, mắt người lớn thường cách sàn khoảng 100 – 110 cm. Tâm màn hình nên ở gần tầm mắt này hoặc cao hơn một chút để xem lâu không mỏi cổ.</p>
<h2 id="khoang-cach">Khoảng cách từ sofa tới tivi</h2>
<p>Với tivi 4K, khoảng cách ngồi xem thoải mái thường từ khoảng 1 đến 1,5 lần đường chéo màn hình: tivi 55 inch (đường chéo khoảng 1,4 m) hợp ngồi cách khoảng 1,4 – 2,1 m; tivi 65 inch hợp khoảng 1,7 – 2,5 m. Phòng khách chung cư hẹp nên cân nhắc tivi 55 inch thay vì 75 inch.</p>
<h2 id="chot">Trước khi đặt làm, cần chốt</h2>
<ul><li>Cỡ tivi, loại giá treo, có loa thanh hay không.</li><li>Vị trí ổ điện, dây mạng, đầu thu để khoét lỗ đi dây âm.</li><li>Có tủ hai bên, kệ trang trí, đèn hắt hay không.</li></ul>
<p>Xem ý tưởng ở bài <a href="/kien-thuc/mau-vach-tivi-dep/">mẫu vách tivi đẹp</a> và trang <a href="/ke-tivi-vach-op-hai-phong/">kệ tivi, vách ốp gỗ MDF</a>.</p>
<h2 id="quy-trinh">Quy trình làm vách tivi tại VND Home</h2>{QUY_TRINH}
{act("Không chắc kích thước vách cho tivi nhà mình?", "Nhắn Zalo cỡ tivi, chiều rộng bức tường và khoảng cách tới sofa. Xưởng tính kích thước và dựng 3D miễn phí.")}"""
    faq = [("Tivi 55 inch thì vách tivi rộng bao nhiêu?", "Màn hình 55 inch rộng khoảng 1,22 m; mảng vách nên rộng từ khoảng 1,8 m để cân đối."),
           ("Kệ tivi cao bao nhiêu là chuẩn?", "Kệ tivi thường cao 35 – 50 cm, sâu 35 – 45 cm, dài hơn tivi."),
           ("Treo tivi cao bao nhiêu so với sàn?", "Tâm màn hình nên gần tầm mắt khi ngồi sofa, khoảng 100 – 110 cm tính từ sàn, hoặc cao hơn một chút.")]
    return art("kich-thuoc-vach-tivi-ke-tivi", "Kích thước vách tivi, kệ tivi theo tivi 43, 55, 65, 75 inch | VND Home",
               "Kích thước vách tivi và kệ tivi theo cỡ tivi 43, 55, 65, 75 inch",
               "Bảng kích thước tivi 43, 55, 65, 75 inch và mảng vách tivi nên làm; chiều cao, chiều sâu kệ tivi; treo tivi cao bao nhiêu; khoảng cách từ sofa tới tivi.",
               "khach-3", "Phòng khách sofa nỉ kem, vách tivi có kệ đèn LED", "Bảng kích thước theo cỡ tivi, chiều cao kệ, độ cao treo tivi và khoảng cách ngồi xem.", body, faq)

def tu_bep_acrylic_laminate():
    body = f"""<h2 id="van-de">Cùng là tủ bếp MDF, sao giá chênh nhau nhiều?</h2>
<p>Phần lớn chênh lệch nằm ở <strong>bề mặt cánh tủ</strong>: Melamine, Laminate hay Acrylic. Ba loại cùng dán lên cốt ván MDF nhưng khác về độ cứng, độ bóng, cách chịu nhiệt và giá.</p>
<h2 id="so-sanh">So sánh nhanh ba loại bề mặt</h2>
<div class="tw"><table class="tbl"><thead><tr><th></th><th>Melamine</th><th>Laminate</th><th>Acrylic</th></tr></thead><tbody>
<tr><td>Bề mặt</td><td>Mỏng, mờ hoặc vân gỗ</td><td>Dày, cứng, nhiều vân và màu</td><td>Bóng gương hoặc mờ, màu sâu</td></tr>
<tr><td>Chống trầy, va đập</td><td>Khá</td><td>Tốt nhất trong ba loại</td><td>Bóng gương dễ thấy vết xước</td></tr>
<tr><td>Chịu nhiệt</td><td>Khá</td><td>Tốt</td><td>Kém hơn, tránh sát bếp nấu</td></tr>
<tr><td>Lau chùi</td><td>Dễ</td><td>Dễ</td><td>Rất dễ, nhưng lộ vân tay ở loại bóng</td></tr>
<tr><td>Giá</td><td>Thấp nhất</td><td>Trung bình</td><td>Cao nhất</td></tr></tbody></table></div>
<h2 id="chon">Nên chọn loại nào?</h2>
<ul><li><b>Ngân sách vừa phải, bếp dùng vừa</b>: Melamine trên cốt MDF chống ẩm.</li><li><b>Nấu nhiều, nhà có trẻ nhỏ</b>: Laminate cho cánh tủ dưới, chỗ hay va chạm.</li><li><b>Thích bếp bóng, sang, dễ lau</b>: Acrylic cho cánh tủ trên, kết hợp Laminate hoặc Melamine cho tủ dưới để cân đối chi phí.</li></ul>
<h2 id="cot">Cốt ván quan trọng không kém bề mặt</h2>
<p>Dù chọn bề mặt nào, tủ bếp dưới, khu chậu rửa nên dùng <strong>MDF chống ẩm lõi xanh</strong> và dán cạnh kín cả cạnh khuất. Xem bài <a href="/kien-thuc/go-mdf-chong-am-la-gi/">gỗ MDF chống ẩm là gì</a> và <a href="/kien-thuc/so-sanh-mdf-mfc-plywood/">so sánh MDF, MFC, Plywood</a>.</p>
<h2 id="gia">Giá tủ bếp theo bề mặt</h2>
<p>Tủ bếp tại VND Home báo giá theo bóc tách sau khi đo, nên mỗi loại bề mặt là một dòng riêng để anh chị so sánh. Xem cách tính ở bài <a href="/kien-thuc/bao-gia-tu-bep-mdf/">giá làm tủ bếp gỗ MDF</a>.</p>
<h2 id="quy-trinh">Quy trình làm tủ bếp tại VND Home</h2>{QUY_TRINH}
{act("Muốn so giá tủ bếp Melamine, Laminate và Acrylic cho bếp nhà mình?", "Nhắn Zalo kích thước bếp và ảnh hiện trạng. Xưởng báo giá từng loại bề mặt để anh chị so sánh.")}"""
    faq = [("Tủ bếp Acrylic hay Laminate tốt hơn?", "Laminate cứng, chống trầy và chịu nhiệt tốt hơn; Acrylic bóng đẹp, dễ lau nhưng loại bóng gương dễ lộ vết xước. Nhiều nhà dùng Acrylic cho tủ trên, Laminate cho tủ dưới."),
           ("Melamine có dùng cho tủ bếp được không?", "Được, nhất là khi cốt ván là MDF chống ẩm và dán cạnh kín. Đây là lựa chọn giá tốt nhất trong ba loại."),
           ("Tủ bếp Acrylic có bị phồng không?", "Bề mặt không quyết định chuyện phồng; phồng thường do cốt ván hút nước ở cạnh hở. Dùng MDF chống ẩm và dán cạnh kín để hạn chế.")]
    return art("tu-bep-acrylic-laminate-melamine", "Tủ bếp Acrylic, Laminate hay Melamine: so sánh và cách chọn | VND Home",
               "Tủ bếp Acrylic, Laminate hay Melamine: loại nào hợp bếp nhà mình?",
               "So sánh tủ bếp MDF phủ Acrylic, Laminate và Melamine: độ bền, chống trầy, chịu nhiệt, lau chùi, giá. Cách chọn theo ngân sách và thói quen nấu nướng.",
               "bep-2", "Bếp chữ L trắng có quầy bar và đèn hắt", "So sánh ba loại bề mặt tủ bếp phổ biến và cách chọn theo ngân sách, thói quen nấu.", body, faq)

def mau_tu_bep_chung_cu():
    body = f"""<h2 id="van-de">Bếp chung cư nhỏ, làm sao vừa đẹp vừa đủ chỗ?</h2>
<p>Bếp căn hộ thường chỉ vài mét dài, lại có dầm, cột, đường ống. Chọn mẫu tủ bếp theo ảnh trên mạng mà không tính kích thước thật thì dễ chật, thiếu chỗ để đồ hoặc vướng cửa tủ lạnh.</p>
<h2 id="mau">6 mẫu tủ bếp hay làm cho chung cư</h2>
<h3>1. Tủ bếp chữ I kịch trần</h3><p>Một hàng tủ dọc tường, tủ trên lên sát trần để không bám bụi nóc tủ và thêm chỗ cất đồ ít dùng. Hợp căn studio, căn 1 phòng ngủ.</p>
<h3>2. Tủ bếp chữ L</h3><p>Tận dụng góc phòng, chia rõ khu sơ chế, nấu và rửa. Phổ biến nhất ở căn 2 – 3 phòng ngủ.</p>
<h3>3. Tủ bếp chữ L kèm quầy bar</h3><p>Thêm quầy bar ngắn ngăn bếp với phòng khách, vừa là bàn ăn sáng.</p>
<h3>4. Tủ bếp có đảo nhỏ</h3><p>Đảo bếp cần lối đi quanh khoảng 90 cm trở lên, chỉ hợp bếp rộng. Xem bài <a href="/kien-thuc/chon-tu-bep-chu-i-chu-l-chu-u/">chọn tủ bếp chữ I, L hay U</a>.</p>
<h3>5. Tủ bếp hai màu</h3><p>Tủ trên màu sáng, tủ dưới màu đậm hoặc vân gỗ: bếp nhỏ trông cao và rộng hơn.</p>
<h3>6. Tủ bếp tay nắm âm, cánh phẳng</h3><p>Không có tay nắm lồi, mặt tủ liền mạch, dễ lau, hợp phong cách hiện đại.</p>
<h2 id="kich-thuoc">Kích thước cơ bản cần nhớ</h2>
<ul><li>Tủ dưới cao khoảng 80 – 86 cm tính cả mặt đá, sâu khoảng 55 – 60 cm.</li><li>Khoảng cách mặt bếp tới đáy tủ trên thường 65 – 75 cm.</li><li>Tủ trên sâu khoảng 30 – 35 cm.</li></ul>
<h2 id="vat-lieu">Vật liệu cho bếp chung cư</h2>
<p>Tủ dưới và khu chậu rửa nên dùng MDF chống ẩm lõi xanh. Bề mặt chọn theo ngân sách, xem bài <a href="/kien-thuc/tu-bep-acrylic-laminate-melamine/">tủ bếp Acrylic, Laminate hay Melamine</a>.</p>
<p>Xem thêm trang <a href="/tu-bep-hai-phong/">tủ bếp MDF chống ẩm tại Hải Phòng</a>.</p>
<h2 id="quy-trinh">Quy trình làm tủ bếp tại VND Home</h2>{QUY_TRINH}
{act("Muốn biết mẫu nào vừa bếp nhà mình?", "Nhắn Zalo ảnh và kích thước bếp (chiều dài từng bức tường, vị trí cửa sổ, ống nước). Xưởng gợi ý mẫu và dựng 3D miễn phí.")}"""
    faq = [("Bếp chung cư nên làm tủ chữ I hay chữ L?", "Bếp một bức tường dài dùng chữ I; bếp có góc dùng chữ L để chia rõ khu sơ chế, nấu, rửa. Đảo bếp chỉ hợp bếp rộng."),
           ("Tủ bếp trên có nên làm kịch trần không?", "Nên, nếu trần không quá cao: không bám bụi nóc tủ và thêm chỗ cất đồ ít dùng."),
           ("Tủ bếp dưới cao bao nhiêu?", "Thường 80 – 86 cm tính cả mặt đá, chỉnh theo chiều cao người nấu chính.")]
    return art("mau-tu-bep-chung-cu-dep", "Mẫu tủ bếp chung cư đẹp: 6 kiểu tủ bếp gỗ MDF cho bếp nhỏ | VND Home",
               "Mẫu tủ bếp chung cư đẹp: 6 kiểu cho bếp nhỏ và kích thước cần nhớ",
               "6 mẫu tủ bếp chung cư: chữ I kịch trần, chữ L, chữ L kèm quầy bar, đảo nhỏ, hai màu, tay nắm âm. Kích thước cơ bản và vật liệu nên dùng cho bếp căn hộ.",
               "bep-3", "Bếp và phòng ăn căn hộ, trần đèn hắt", "Sáu mẫu tủ bếp hay làm cho căn hộ, kiểu nào hợp bếp nào, kích thước và vật liệu nên dùng.", body, faq)

ARTICLES = [kich_thuoc_ban_tho, mau_ban_tho_chung_cu, mau_vach_tivi, kich_thuoc_vach_tivi, tu_bep_acrylic_laminate, mau_tu_bep_chung_cu]
