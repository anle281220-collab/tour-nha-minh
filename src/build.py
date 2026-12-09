"""Tạo toàn bộ website tĩnh từ src/data.py. Chạy: python3 src/build.py"""
import json, os, sys, html
from datetime import date
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))
from data import SITE, DEST, TOURS, POSTS, CREDITS, T_INC, T_EXC, T_CAN

B, P = SITE["base"], SITE["path"]
e = lambda s: html.escape(str(s), quote=True)
vnd = lambda n: f"{n:,}".replace(",", ".") + "đ"
DMAP = {d["slug"]: d for d in DEST}
CMAP = {c[4]: c for c in CREDITS}
URLS = []


def size(name):
    with Image.open(os.path.join(ROOT, "img", name)) as im:
        return im.size


def pic(key, alt, big=False, eager=False):
    if key == "hero":
        w, h = size("hero-1280.webp")
        return f'<img class="ph" src="{P}/img/hero-1280.webp" width="{w}" height="{h}" alt="{e(alt)}" fetchpriority="high">'
    w, h = size(f"{key}-900.webp")
    sizes = "100vw" if big else "(max-width:600px) 100vw, (max-width:900px) 50vw, 33vw"
    lazy = "" if eager else ' loading="lazy"'
    return (f'<img class="ph" src="{P}/img/{key}-900.webp" srcset="{P}/img/{key}-480.webp 480w, {P}/img/{key}-900.webp 900w" '
            f'sizes="{sizes}" width="{w}" height="{h}" alt="{e(alt)}"{lazy} decoding="async">')


def credit(key):
    alt, a, lic, u, _ = CMAP[key]
    return f'<p class="cred">Ảnh: {e(alt)}, {e(a)}, {lic}, <a href="{u}" rel="nofollow noopener">Wikimedia Commons</a></p>'


def crumbs(items):
    """items: list of (name, path or None)."""
    vis = " / ".join(f'<a href="{P}{p}">{e(n)}</a>' if p else e(n) for n, p in items)
    ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, **({"item": B + p} if p else {})} for i, (n, p) in enumerate(items)]}
    return f'<nav class="crumb" aria-label="Đường dẫn">{vis}</nav>', ld


ORG = {"@context": "https://schema.org", "@type": "TravelAgency", "@id": B + "/#org", "name": SITE["name"], "url": B + "/",
       "telephone": SITE["phone"], "logo": B + "/img/hero.jpg", "image": B + "/img/hero.jpg", "areaServed": "VN",
       "description": f"Đại lý bán tour du lịch trong nước của {SITE['partner']}."}

NAV = [("Trang chủ", "/"), ("Tour", "/tour/"), ("Cẩm nang", "/cam-nang/"), ("Giới thiệu", "/gioi-thieu/"), ("Đặt tư vấn", "/tu-van/")]


def page(path, title, desc, body, ld=(), og_img="hero", active="", robots="index,follow", in_sitemap=True):
    url = B + path
    if in_sitemap:
        URLS.append(path)
    nav = "".join(f'<a href="{P}{p}"{" class=on aria-current=page" if p == active else ""}>{n}</a>' for n, p in NAV)
    lds = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    doc = f"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{SITE['name']}">
<meta property="og:locale" content="vi_VN">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{B}/img/{og_img}.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0a4f5c">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 28 28'%3E%3Ccircle cx='14' cy='11' r='7' fill='%23ffd27a'/%3E%3Cpath d='M2 22q6-5 12 0t12 0v4H2z' fill='%230a4f5c'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{P}/assets/site.css">
{lds}
</head>
<body>
<div class="demo">Bản mẫu: tên thương hiệu, công ty lữ hành, số điện thoại và giá tour đều là ví dụ, cần thay bằng thông tin thật.</div>
<header><div class="nav">
<a class="logo" href="{P}/"><svg width="28" height="28" viewBox="0 0 28 28" aria-hidden="true"><circle cx="14" cy="11" r="7" fill="#ffd27a"/><path d="M2 22q6-5 12 0t12 0v4H2z" fill="#fff"/></svg>{SITE['name']}</a>
<nav aria-label="Menu chính">{nav}</nav>
</div></header>
<main>
{body}
</main>
<footer><div class="band wrap"><div class="cols">
<div><b style="font-size:18px">{SITE['name']}</b><p>Đại lý bán tour của {SITE['partner']}. Giá và lịch trình theo công ty lữ hành, có thể thay đổi theo mùa.</p></div>
<div><b>Liên hệ</b><p>Zalo / điện thoại: <a href="tel:{SITE['phone']}">{SITE['phone_show']}</a><br>Facebook: {SITE['facebook']}</p></div>
<div><b>Du lịch theo điểm đến</b><p>{" · ".join(f'<a href="{P}/du-lich-{d["slug"]}/">Du lịch {e(d["name"])}</a>' for d in DEST)}</p></div>
</div>
<details><summary>Nguồn ảnh</summary><ul>{"".join(f'<li>{e(c[0])}: {e(c[1])}, {c[2]}, <a href="{c[3]}" rel="nofollow noopener">Wikimedia Commons</a></li>' for c in CREDITS)}</ul></details>
</div></footer>
<div class="fab"><a class="btn zalo" href="{SITE['zalo']}" rel="nofollow">Nhắn Zalo</a><a class="btn" href="tel:{SITE['phone']}">Gọi {SITE['phone_show']}</a></div>
<script src="{P}/assets/site.js" defer></script>
</body>
</html>
"""
    out = os.path.join(ROOT, path.lstrip("/"), "index.html") if path.endswith("/") else os.path.join(ROOT, path.lstrip("/"))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(doc)


def card(t, h="h3"):
    d = DMAP[t["dest"]]
    return (f'<a class="card" href="{P}/tour/{t["slug"]}/"><div class="art">{pic(d["img"], d["name"] + ": " + t["name"])}</div><div class="in">'
            f'<{h}>{e(t["name"])}</{h}><div class="meta"><span>{t["days"]}</span><span>Khởi hành {e(t["from"])}</span><span>{t["go"]}</span></div>'
            f'<div class="price"><small>Giá từ </small>{vnd(t["price"])}</div><span class="go">Xem lịch trình →</span></div></a>')


def postcard(p):
    return f'<a class="post" href="{P}/cam-nang/{p["slug"]}/"><span>{e(p["tag"])}</span><h3>{e(p["t"])}</h3><p class="note">{e(p["desc"])}</p></a>'


def itemlist(name, path, tours):
    return {"@context": "https://schema.org", "@type": "ItemList", "name": name, "url": B + path, "numberOfItems": len(tours),
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f'{B}/tour/{t["slug"]}/', "name": t["name"]} for i, t in enumerate(tours)]}


li = lambda a: "".join(f"<li>{e(x)}</li>" for x in a)
dest_links = '<div class="dest">' + "".join(f'<a href="{P}/du-lich-{d["slug"]}/">Du lịch {e(d["name"])}</a>' for d in DEST) + "</div>"

# ---------- Trang chủ ----------
home = f"""<section class="hero">
<div class="band wrap top">
<div><h1>Tour du lịch gia đình trọn gói, tư vấn tận tình qua Zalo</h1>
<p>Chúng tôi là đại lý bán tour của một công ty lữ hành có giấy phép. Bạn đặt đúng giá công ty, thanh toán thẳng cho công ty, còn chúng tôi lo tư vấn từ lúc chọn tour tới lúc về nhà.</p>
<div style="display:flex;gap:10px;flex-wrap:wrap"><a class="btn" href="{P}/tour/">Xem tour</a><a class="btn alt" href="{P}/tu-van/">Nhờ tư vấn miễn phí</a></div></div>
<div class="facts"><div><b>{len(TOURS)}</b>tour trong nước</div><div><b>2–4</b>ngày mỗi chuyến</div><div><b>15 phút</b>trả lời Zalo giờ hành chính</div></div>
</div>
<div class="heroart">{pic("hero", "Vịnh Hạ Long nhìn từ trên cao, những đảo đá vôi và thuyền du lịch")}</div>
{credit("hero")}
</section>
<section class="band wrap"><h2>Tour du lịch trong nước đang bán</h2><p class="note">Giá “từ” là giá mẫu cho 1 người lớn, sẽ thay theo bảng giá của công ty lữ hành.</p>
<div class="grid">{"".join(card(t) for t in TOURS)}</div>
<h2 style="margin-top:36px">Du lịch theo điểm đến</h2>{dest_links}</section>
<section class="sand"><div class="band wrap"><h2>Vì sao đặt tour qua chúng tôi</h2><div class="why">
<div><h3>Đúng giá công ty</h3><p>Không cộng thêm phí tư vấn. Giá bạn trả bằng giá công ty lữ hành niêm yết.</p></div>
<div><h3>Tiền đi thẳng</h3><p>Bạn đặt cọc và thanh toán vào tài khoản của công ty lữ hành, có hợp đồng và hóa đơn.</p></div>
<div><h3>Hợp gia đình có con nhỏ</h3><p>Chọn lịch trình nhẹ nhàng, khách sạn gần biển, có giá riêng cho trẻ em.</p></div>
<div><h3>Có người theo suốt chuyến</h3><p>Trước, trong và sau chuyến đi đều nhắn Zalo được cho người tư vấn của bạn.</p></div>
</div></div></section>
<section class="band wrap split">
<div><h2>Khách nói gì</h2><div class="empty"><p><b>Chỗ này dành cho đánh giá của khách thật.</b></p><p class="note">Sau mỗi chuyến đi, xin khách vài câu nhận xét và một tấm ảnh (được khách đồng ý), rồi đăng vào đây.</p></div></div>
<div><h2>Đặt phòng khách sạn và vé</h2><p>Ngoài tour trọn gói, chúng tôi nhận báo giá phòng khách sạn, vé tham quan và vé máy bay cho chuyến tự túc. Nhắn Zalo ngày đi, số người và nơi muốn ở, chúng tôi gửi 2–3 lựa chọn trong ngày.</p><a class="btn zalo" href="{SITE['zalo']}" rel="nofollow">Hỏi giá phòng qua Zalo</a></div>
</section>
<section class="sand"><div class="band wrap"><h2>Cẩm nang du lịch</h2><div class="posts">{"".join(postcard(p) for p in POSTS)}</div></div></section>"""
page("/", f"Tour du lịch gia đình trọn gói, giá tốt | {SITE['name']}",
     "Tour du lịch trong nước trọn gói cho gia đình: Đà Lạt, Phú Quốc, Hạ Long, Sa Pa, Đà Nẵng – Hội An, Nha Trang. Đúng giá công ty lữ hành, tư vấn miễn phí qua Zalo.",
     home, [ORG, {"@context": "https://schema.org", "@type": "WebSite", "name": SITE["name"], "url": B + "/", "inLanguage": "vi"},
            itemlist("Tour du lịch trong nước", "/", TOURS)], active="/")

# ---------- Danh sách tour ----------
cb, cld = crumbs([("Trang chủ", "/"), ("Tour du lịch", None)])
page("/tour/", f"Tất cả tour du lịch trong nước trọn gói | {SITE['name']}",
     "Danh sách tour du lịch trong nước trọn gói 2–4 ngày: lịch trình chi tiết, giá từ, khởi hành TP.HCM và Hà Nội. Tư vấn miễn phí qua Zalo.",
     f'<section class="band wrap">{cb}<h1>Tour du lịch trong nước</h1><p class="intro">{len(TOURS)} tour trọn gói 2–4 ngày, khởi hành từ TP.HCM và Hà Nội. Bấm vào từng tour để xem lịch trình, giá gồm và không gồm, chính sách hủy.</p>'
     f'<div class="grid">{"".join(card(t, "h2") for t in TOURS)}</div><h2 style="margin-top:36px">Xem theo điểm đến</h2>{dest_links}</section>',
     [cld, itemlist("Tour du lịch trong nước", "/tour/", TOURS)], active="/tour/")

# ---------- Trang điểm đến (giống trang "du-lich-ta-xua") ----------
for d in DEST:
    tours = [t for t in TOURS if t["dest"] == d["slug"]]
    posts = [p for p in POSTS if p["dest"] == d["slug"]]
    path = f'/du-lich-{d["slug"]}/'
    cb, cld = crumbs([("Trang chủ", "/"), ("Tour du lịch", "/tour/"), (f'Du lịch {d["name"]}', None)])
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in d["faq"])
    body = (f'<div class="dhero">{pic(d["img"], CMAP[d["img"]][0], big=True, eager=True)}</div>{credit(d["img"])}'
            f'<section class="band wrap">{cb}<h1>Tour du lịch {e(d["name"])}</h1>' + "".join(f'<p class="intro">{e(x)}</p>' for x in d["intro"]) +
            f'<h2 style="margin-top:28px">Tour {e(d["name"])} đang bán</h2><div class="grid">{"".join(card(t) for t in tours)}</div>'
            f'<div class="split" style="margin-top:36px"><div class="faq"><h2>Hỏi đáp về du lịch {e(d["name"])}</h2>{faq}</div>'
            f'<div><h2>Cần tư vấn?</h2><p>Nhắn Zalo ngày đi, số người lớn, trẻ em và ngân sách, chúng tôi gợi ý tour {e(d["name"])} phù hợp.</p>'
            f'<a class="btn zalo" href="{SITE["zalo"]}" rel="nofollow">Nhắn Zalo</a> <a class="btn alt" href="{P}/tu-van/">Để lại thông tin</a>'
            + ("".join(postcard(p) for p in posts) and f'<h2 style="margin-top:28px">Cẩm nang {e(d["name"])}</h2>' + "".join(postcard(p) for p in posts)) +
            f'</div></div><h2 style="margin-top:36px">Điểm đến khác</h2>{dest_links}</section>')
    page(path, f'Tour du lịch {d["name"]} trọn gói, giá tốt | {SITE["name"]}', d["desc"], body,
         [cld, itemlist(f'Tour du lịch {d["name"]}', path, tours)], og_img=d["img"], active="/tour/")

# ---------- Chi tiết tour ----------
for t in TOURS:
    d = DMAP[t["dest"]]
    path = f'/tour/{t["slug"]}/'
    cb, cld = crumbs([("Trang chủ", "/"), (f'Du lịch {d["name"]}', f'/du-lich-{d["slug"]}/'), (t["name"], None)])
    others = [x for x in TOURS if x is not t][:3]
    desc = f'{t["name"]}, khởi hành {t["from"]}, {t["go"].lower()}. Lịch trình từng ngày, giá từ {vnd(t["price"])}, giá gồm và không gồm, chính sách hủy rõ ràng.'
    product = {"@context": "https://schema.org", "@type": ["Product", "TouristTrip"], "name": t["name"], "description": desc,
               "image": f'{B}/img/{d["img"]}.jpg', "url": B + path, "sku": t["slug"], "brand": {"@type": "Brand", "name": SITE["name"]},
               "touristType": "Gia đình",
               "itinerary": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": f"{a}: {b}"} for i, (a, b) in enumerate(t["it"])]},
               "additionalProperty": [{"@type": "PropertyValue", "name": "departureFrom", "value": t["from"]},
                                      {"@type": "PropertyValue", "name": "duration", "value": t["days"]},
                                      {"@type": "PropertyValue", "name": "transport", "value": t["go"]}],
               "offers": {"@type": "Offer", "price": t["price"], "priceCurrency": "VND", "availability": "https://schema.org/InStock",
                          "url": B + path, "seller": {"@id": B + "/#org"}}}
    body = (f'<div class="dhero">{pic(d["img"], CMAP[d["img"]][0], big=True, eager=True)}</div>{credit(d["img"])}'
            f'<section class="band wrap">{cb}<div class="detail"><div>'
            f'<h1>{e(t["name"])}</h1><div class="meta" style="font-size:16px;margin-bottom:20px"><span>{t["days"]}</span><span>Khởi hành {e(t["from"])}</span><span>{t["go"]}</span><span>Tổ chức bởi {SITE["partner"]}</span></div>'
            f'<h2>Lịch trình tour {e(d["name"])} {t["days"]}</h2><ol class="days">' + "".join(f'<li><span class="n">{a}</span><span>{e(b)}</span></li>' for a, b in t["it"]) + '</ol>'
            f'<div class="box"><h2>Giá tour gồm và không gồm</h2><div class="inc"><div><h3>Đã gồm</h3><ul>{li(T_INC)}</ul></div><div><h3>Chưa gồm</h3><ul>{li(T_EXC)}</ul></div></div></div>'
            f'<div class="box"><h2>Chính sách hủy tour</h2><ul>{li(T_CAN)}</ul><p class="note">Theo điều kiện của công ty lữ hành, ghi trong hợp đồng. Nội dung trên là ví dụ thường gặp.</p></div>'
            f'<div class="box faq"><h2>Hỏi đáp</h2>' + "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in d["faq"]) +
            f'<p><a href="{P}/du-lich-{d["slug"]}/">Xem thêm về du lịch {e(d["name"])} →</a></p></div>'
            f'</div><aside class="side"><div class="price"><small>Giá từ </small>{vnd(t["price"])}</div><div class="note">Người lớn. Trẻ em 5–10 tuổi tính khoảng {t["kid"]} giá người lớn. Giá mẫu.</div>'
            f'<a class="btn" href="{P}/tu-van/?tour={t["slug"]}">Đặt tư vấn tour này</a><a class="btn zalo" href="{SITE["zalo"]}" rel="nofollow">Nhắn Zalo hỏi lịch</a><a class="btn alt" href="tel:{SITE["phone"]}">Gọi {SITE["phone_show"]}</a>'
            f'<p class="note">Đặt cọc chuyển thẳng vào tài khoản công ty lữ hành theo hợp đồng.</p></aside></div>'
            f'<h2 style="margin-top:40px">Tour khác bạn có thể thích</h2><div class="grid">{"".join(card(x) for x in others)}</div></section>')
    page(path, f'{t["name"]}, giá từ {vnd(t["price"])} | {SITE["name"]}', desc, body, [cld, product], og_img=d["img"], active="/tour/")

# ---------- Cẩm nang ----------
cb, cld = crumbs([("Trang chủ", "/"), ("Cẩm nang du lịch", None)])
page("/cam-nang/", f"Cẩm nang du lịch gia đình | {SITE['name']}",
     "Cẩm nang du lịch trong nước cho gia đình: kinh nghiệm chọn tour, đồ cần mang khi đi cùng trẻ nhỏ, mùa đẹp nhất của từng điểm đến.",
     f'<section class="band wrap">{cb}<h1>Cẩm nang du lịch</h1><p class="intro">Kinh nghiệm thực tế để chuyến đi của cả nhà nhẹ nhàng hơn.</p><div class="posts">{"".join(postcard(p) for p in POSTS)}</div></section>',
     [cld], active="/cam-nang/")
for p in POSTS:
    path = f'/cam-nang/{p["slug"]}/'
    cb, cld = crumbs([("Trang chủ", "/"), ("Cẩm nang", "/cam-nang/"), (p["t"], None)])
    rel = [t for t in TOURS if t["dest"] == p["dest"]] or TOURS[:3]
    art = {"@context": "https://schema.org", "@type": "Article", "headline": p["t"], "description": p["desc"], "datePublished": p["date"],
           "inLanguage": "vi", "mainEntityOfPage": B + path, "image": B + "/img/hero.jpg",
           "author": {"@type": "Organization", "name": SITE["name"]}, "publisher": {"@id": B + "/#org"}}
    body = (f'<section class="band wrap">{cb}<article><h1>{e(p["t"])}</h1><p class="note">Cập nhật {date.fromisoformat(p["date"]).strftime("%d/%m/%Y")}</p>'
            + "".join(f"<p>{e(x)}</p>" for x in p["b"]) +
            f'</article><h2 style="margin-top:32px">Tour gợi ý</h2><div class="grid">{"".join(card(t) for t in rel)}</div></section>')
    page(path, f'{p["t"]} | {SITE["name"]}', p["desc"], body, [cld, art], active="/cam-nang/")

# ---------- Giới thiệu ----------
cb, cld = crumbs([("Trang chủ", "/"), ("Giới thiệu", None)])
page("/gioi-thieu/", f"Giới thiệu: đại lý tour của {SITE['partner']} | {SITE['name']}",
     f"{SITE['name']} là đại lý bán tour chính thức của {SITE['partner']}. Thông tin giấy phép lữ hành, cách thanh toán và liên hệ người tư vấn.",
     f"""<section class="band wrap">{cb}<div class="split">
<div><h1>Chúng tôi là đại lý, không tự tổ chức tour</h1>
<p>{SITE['name']} là đại lý bán tour chính thức của <b>{SITE['partner']}</b>, giấy phép kinh doanh lữ hành nội địa số {SITE['license']} (thông tin mẫu).</p>
<p>Mọi tour trên website do công ty lữ hành tổ chức: xe, khách sạn, hướng dẫn viên và bảo hiểm. Chúng tôi tư vấn, giữ chỗ và chăm sóc bạn. Hợp đồng du lịch ký giữa bạn và công ty lữ hành, tiền cọc chuyển thẳng vào tài khoản công ty.</p>
<div class="box"><h2>Thông tin công ty lữ hành đối tác</h2>
<p>Tên: {SITE['partner']}<br>Mã số thuế: {SITE['tax']}<br>Giấy phép lữ hành: {SITE['license']}<br>Địa chỉ: {SITE['address']}<br>Tra cứu giấy phép tại website của Cục Du lịch Quốc gia Việt Nam.</p></div></div>
<div><h2>Người tư vấn</h2><div class="empty"><p><b>Ảnh và vài dòng về bạn.</b></p><p class="note">Ví dụ: tên, đã đi những nơi nào, vì sao làm nghề này.</p></div>
<div class="box"><h2>Liên hệ</h2><p>Zalo và điện thoại: {SITE['phone_show']}<br>Facebook: {SITE['facebook']}<br>Giờ tư vấn: 8:00–21:00 mỗi ngày</p></div></div>
</div></section>""", [cld, ORG], active="/gioi-thieu/")

# ---------- Đặt tư vấn ----------
cb, cld = crumbs([("Trang chủ", "/"), ("Đặt tư vấn", None)])
opts = "".join(f'<option value="{t["slug"]}">{e(t["name"])}</option>' for t in TOURS)
page("/tu-van/", f"Đặt tư vấn tour miễn phí | {SITE['name']}",
     "Để lại thông tin để được tư vấn tour du lịch miễn phí qua Zalo hoặc điện thoại: ngày đi, số người, ngân sách. Trả lời trong giờ hành chính.",
     f"""<section class="band wrap">{cb}<div class="split">
<div><h1>Đặt tư vấn tour miễn phí</h1><p>Để lại vài thông tin, chúng tôi gọi hoặc nhắn Zalo cho bạn trong giờ làm việc với 2–3 gợi ý tour hợp ngân sách.</p>
<p class="note">Không cần đặt cọc ở bước này. Khi chốt tour, bạn thanh toán thẳng cho công ty lữ hành theo hợp đồng.</p><div id="okbox"></div></div>
<form id="f" novalidate data-brand="{SITE['name']}" data-zalo="{SITE['zalo']}">
<label>Họ tên *<input id="fn" autocomplete="name"></label>
<label>Số điện thoại / Zalo *<input id="fp" inputmode="tel" autocomplete="tel"></label>
<label class="full">Tour quan tâm<select id="ft"><option value="">Chưa chọn, nhờ tư vấn</option>{opts}</select></label>
<label>Ngày dự kiến đi<input id="fd" type="date"></label>
<label>Ngân sách mỗi người<select id="fb"><option>Chưa rõ</option><option>Dưới 3 triệu</option><option>3–5 triệu</option><option>5–8 triệu</option><option>Trên 8 triệu</option></select></label>
<label>Người lớn<input id="fa" type="number" min="1" value="2"></label>
<label>Trẻ em<input id="fk" type="number" min="0" value="1"></label>
<label class="full">Bạn muốn chuyến đi thế nào?<textarea id="fm" rows="3" placeholder="Ví dụ: nhẹ nhàng, có biển, bé 5 tuổi"></textarea></label>
<div class="err full" id="fe" role="alert"></div>
<button class="btn full" type="submit">Gửi yêu cầu tư vấn</button>
</form></div></section>""", [cld], active="/tu-van/")

# ---------- 404, robots, sitemap ----------
page("/404.html", f"Không tìm thấy trang | {SITE['name']}", "Trang bạn tìm không còn hoặc đã đổi địa chỉ.",
     f'<section class="band wrap"><h1>Không tìm thấy trang</h1><p>Trang này không còn hoặc đã đổi địa chỉ.</p><a class="btn" href="{P}/tour/">Xem tất cả tour</a></section>',
     robots="noindex", in_sitemap=False)
open(os.path.join(ROOT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {B}/sitemap.xml\n")
today = date.today().isoformat()
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + \
     "".join(f"  <url><loc>{B}{u}</loc><lastmod>{today}</lastmod></url>\n" for u in URLS) + "</urlset>\n"
open(os.path.join(ROOT, "sitemap.xml"), "w").write(sm)
print(f"Đã tạo {len(URLS)} trang + 404, sitemap.xml, robots.txt")
