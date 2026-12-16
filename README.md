# VND Home – Website

Website tĩnh của VND Home (Công ty TNHH VND Capital, MST 0202358493), xưởng nội thất MDF tại Hải Phòng.
Chạy trên GitHub Pages, tên miền `vndhome.622.vn` (file `CNAME`).

## Sửa nội dung
Mọi trang được sinh ra từ mã Python trong `tools/`:
- `tools/vnd.py`: thông tin công ty, màu, CSS, đầu trang, chân trang, schema.
- `tools/pages_main.py`: trang chủ. `pages_svc.py`: trang dịch vụ, bảng giá. `pages_more.py`: xưởng, quy trình, khu vực. `pages_blog.py`: bài kiến thức, liên hệ, 404.
- Ảnh gốc ở `tools/src-img/`; chạy `python3 tools/img.py` (từ thư mục tools) để tạo ảnh AVIF/WebP nhiều cỡ.

Sau khi sửa: `cd tools && python3 build.py`, rồi commit.

Ảnh hiện là ảnh minh họa phong cách (thư viện ảnh miễn phí), sẽ thay bằng ảnh công trình thật.
