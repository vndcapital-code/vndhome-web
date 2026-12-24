# -*- coding: utf-8 -*-
# Sinh ảnh kho sản phẩm vào img/sp/ (WebP 320, 480 và 960) và ghi tools/khometa.json.
# Chạy một lần khi có ảnh mới: python3 -I tools/kho_img.py <thư mục ảnh nguồn đã xử lý>
# Thư mục nguồn chứa <slug>-hai-phong-NN.jpg và order.json {slug: [tên, ...]}.
import os, sys, json
from PIL import Image
T = os.path.dirname(os.path.abspath(__file__))
SRC = sys.argv[1]
O = os.path.join(T, "..", "img", "sp"); os.makedirs(O, exist_ok=True)
order = json.load(open(os.path.join(SRC, "order.json")))
meta = {}
for slug, names in order.items():
    lst = []
    for n in names:
        im = Image.open(os.path.join(SRC, n + ".jpg")).convert("RGB"); W, H = im.size
        ws = sorted({w for w in (320, 480, 960) if w < W} | {min(W, 960)})
        for w in ws:
            h = round(H * w / W)
            if not os.path.exists(f"{O}/{n}-{w}.webp"): im.resize((w, h), Image.LANCZOS).save(f"{O}/{n}-{w}.webp", quality=74, method=6)
        c = im.resize((1, 1), Image.BOX).getpixel((0, 0))
        lst.append({"f": n, "w": ws[-1], "h": round(H * ws[-1] / W), "ws": ws, "bg": "#%02x%02x%02x" % c})
    meta[slug] = lst
json.dump(meta, open(os.path.join(T, "khometa.json"), "w"), ensure_ascii=False, indent=0)
print(sum(len(v) for v in meta.values()), "ảnh")
