"""Tạo toàn bộ website tĩnh VietNamTravel từ src/data.py. Chạy: python3 src/build.py"""
import json, os, sys, html
from datetime import date
from urllib.parse import quote
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))
from data import SITE, DEST, GEAR, POSTS, CREDITS, LINKS, KLOOK, AGODA, TRAVELOKA, shopee, EXTRA, PLACE_IMG, EMBEDS

B, P, N = SITE["base"], SITE["path"], SITE["name"]
e = lambda s: html.escape(str(s), quote=True)
DMAP = {d["slug"]: d for d in DEST}
GMAP = {g["id"]: g for g in GEAR}
CMAP = {c[4]: c for c in CREDITS}
URLS = []
REL = 'rel="sponsored nofollow noopener" target="_blank"'
MARK = f'<img src="{P}/assets/logo-mark.webp" width="40" height="40" alt="">'
DISC = f'<p class="disc">Bài viết có link tiếp thị liên kết (affiliate). Khi bạn đặt dịch vụ hoặc mua hàng qua link, {N} có thể nhận hoa hồng từ sàn, giá bạn trả không đổi. <a href="{P}/gioi-thieu/#affiliate">Tìm hiểu thêm</a>.</p>'


def link(key, default):
    return LINKS.get(key, default)


def aff_dest(d):
    s = d["slug"]
    return (f'<div class="aff"><a class="k" href="{e(link(s + ":klook", KLOOK))}" {REL}>Vé tham quan {e(d["name"])} trên Klook</a>'
            f'<a class="a" href="{e(link(s + ":agoda", AGODA))}" {REL}>Khách sạn {e(d["name"])} trên Agoda</a>'
            f'<a class="tv" href="{e(link(s + ":traveloka", TRAVELOKA))}" {REL}>Vé máy bay trên Traveloka</a></div>')


def gearcard(g):
    return (f'<div><h3>{e(g["name"])}</h3><p>{e(g["tip"])}</p><span class="aff"><a class="s" href="{e(link("shopee:" + g["id"], shopee(g["q"])))}" {REL}>Xem trên Shopee</a></span></div>')


def size(name):
    with Image.open(os.path.join(ROOT, "img", name)) as im:
        return im.size


def pic(key, alt, big=False, eager=False):
    if key == "home":
        w, h = size("home-1280.webp")
        return f'<img class="ph" src="{P}/img/home-1280.webp" width="{w}" height="{h}" alt="{e(alt)}" fetchpriority="high">'
    w, h = size(f"{key}-900.webp")
    sizes = "100vw" if big else "(max-width:600px) 100vw, (max-width:900px) 50vw, 33vw"
    lazy = "" if eager else ' loading="lazy"'
    return (f'<img class="ph" src="{P}/img/{key}-900.webp" srcset="{P}/img/{key}-480.webp 480w, {P}/img/{key}-900.webp 900w" '
            f'sizes="{sizes}" width="{w}" height="{h}" alt="{e(alt)}"{lazy} decoding="async">')


def credit(key):
    alt, a, lic, u, _ = CMAP[key]
    return f'<p class="cred">Ảnh: {e(alt)}, {e(a)}, {lic}, <a href="{u}" rel="nofollow noopener">xem ảnh gốc</a></p>'


def crumbs(items):
    vis = " / ".join(f'<a href="{P}{p}">{e(n)}</a>' if p else e(n) for n, p in items)
    ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, **({"item": B + p} if p else {})} for i, (n, p) in enumerate(items)]}
    return f'<nav class="crumb" aria-label="Đường dẫn">{vis}</nav>', ld


def embeds(items, nm):
    """Nhúng bài đăng mạng xã hội bằng mã nhúng chính thức, kèm tên và link về bài gốc."""
    out, js = [], set()
    for plat, url, who in items:
        u, w = e(url), e(who)
        if plat == "tiktok":
            vid = url.rstrip("/").split("/")[-1]
            out.append(f'<blockquote class="tiktok-embed" cite="{u}" data-video-id="{e(vid)}"><section><a href="{u}" rel="nofollow noopener" target="_blank">Xem video của @{w} trên TikTok</a></section></blockquote>')
            js.add("https://www.tiktok.com/embed.js")
        elif plat == "instagram":
            out.append(f'<blockquote class="instagram-media" data-instgrm-permalink="{u}" data-instgrm-version="14"><a href="{u}" rel="nofollow noopener" target="_blank">Xem bài của @{w} trên Instagram</a></blockquote>')
            js.add("https://www.instagram.com/embed.js")
        elif plat == "facebook":
            out.append(f'<iframe class="fb-embed" src="https://www.facebook.com/plugins/post.php?href={e(quote(url, safe=""))}&amp;width=500&amp;show_text=true" width="500" height="600" loading="lazy" title="Bài đăng Facebook của {w}" allow="encrypted-media; picture-in-picture; web-share"></iframe>')
        else:
            continue
    if not out:
        return ""
    who = ", ".join(f'<a href="{e(u)}" rel="nofollow noopener" target="_blank">@{e(w)}</a>' for _, u, w in items)
    return (f'<p>Hình ảnh và video {nm} mới nhất do người đi trước đăng công khai, hiển thị bằng công cụ nhúng chính thức của nền tảng. '
            f'Bản quyền thuộc về chủ bài: {who}.</p><div class="social">{"".join(out)}</div>'
            + "".join(f'<script async src="{s}"></script>' for s in sorted(js)))


ORG = {"@context": "https://schema.org", "@type": "Organization", "@id": B + "/#org", "name": N, "url": B + "/",
       "logo": B + "/assets/logo-512.png", "description": "Cẩm nang du lịch Việt Nam: kinh nghiệm tự túc, gợi ý khách sạn, vé tham quan và đồ du lịch."}
NAV = [("Trang chủ", "/"), ("Điểm đến", "/#diem-den"), ("Cẩm nang", "/cam-nang/"), ("Đồ du lịch", "/do-du-lich/"), ("Giới thiệu", "/gioi-thieu/")]


def page(path, title, desc, body, ld=(), og_img="home", active="", robots="index,follow", in_sitemap=True, og_type="website"):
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
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="{N}">
<meta property="og:locale" content="vi_VN">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{B}/img/{og_img}.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0a4f5c">
<link rel="icon" href="{P}/assets/favicon-32.png" sizes="32x32">
<link rel="apple-touch-icon" href="{P}/assets/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{P}/assets/site.css">
{lds}
</head>
<body>
<header><div class="nav">
<a class="logo" href="{P}/" aria-label="{N} trang chủ">{MARK}<span>VietNam<span class="t2">Travel</span></span></a>
<nav aria-label="Menu chính">{nav}</nav>
</div></header>
<main>
{body}
</main>
<footer><div class="band wrap"><div class="cols">
<div><b style="font-size:18px">{N}</b><p>Cẩm nang du lịch Việt Nam tự túc: đi đâu, ở đâu, ăn gì, mang gì. Một số link trên web là link tiếp thị liên kết.</p></div>
<div><b>Liên hệ</b><p>Email: {e(SITE['email'])}<br><a href="{e(SITE['facebook'])}" rel="noopener">Fanpage Facebook</a></p></div>
<div><b>Điểm đến</b><p>{" · ".join(f'<a href="{P}/du-lich-{d["slug"]}/">Du lịch {e(d["name"])}</a>' for d in DEST)}</p></div>
</div>
<details><summary>Nguồn ảnh</summary><ul>{"".join(f'<li>{e(c[0])}: {e(c[1])}, {c[2]}, <a href="{c[3]}" rel="nofollow noopener">xem ảnh</a></li>' for c in CREDITS)}<li>Logo ghép từ ảnh "Vịnh Hạ Long nhìn từ trên cao" (Vyacheslav Argenberg, CC BY 4.0) và "Bãi biển Nha Trang" (Quangpraha, CC0).</li></ul></details>
</div></footer>
</body>
</html>
"""
    out = os.path.join(ROOT, path.lstrip("/"), "index.html") if path.endswith("/") else os.path.join(ROOT, path.lstrip("/"))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(doc)


def destcard(d, h="h3"):
    return (f'<a class="card" href="{P}/du-lich-{d["slug"]}/"><div class="art">{pic(d["img"], CMAP[d["img"]][0])}</div><div class="in">'
            f'<{h}>Du lịch {e(d["name"])}</{h}><p class="note">{e(d["intro"].split(". ")[0])}.</p><span class="go">Đọc cẩm nang →</span></div></a>')


def postcard(p):
    return f'<a class="post" href="{P}/cam-nang/{p["slug"]}/"><span>{e(p["tag"])}</span><h3>{e(p["t"])}</h3><p class="note">{e(p["desc"])}</p></a>'


def article_ld(path, headline, desc, img, dt="2026-12-09"):
    return {"@context": "https://schema.org", "@type": "Article", "headline": headline, "description": desc, "datePublished": dt, "dateModified": date.today().isoformat(),
            "inLanguage": "vi", "mainEntityOfPage": B + path, "image": f"{B}/img/{img}.jpg",
            "author": {"@type": "Organization", "name": N}, "publisher": {"@id": B + "/#org"}}


dest_links = '<div class="dest">' + "".join(f'<a href="{P}/du-lich-{d["slug"]}/">Du lịch {e(d["name"])}</a>' for d in DEST) + "</div>"

# ---------- Trang chủ ----------
SEA = {"phu-quoc", "ha-long", "nha-trang", "da-nang-hoi-an"}
home = f"""<section class="hero">
<div class="band wrap top">
<div><h1>Cẩm nang du lịch Việt Nam tự túc cho cả nhà</h1>
<p>Đi đâu, ở đâu, ăn gì, mang gì: mỗi điểm đến một bài viết gọn, kèm gợi ý đặt khách sạn, vé tham quan giá tốt trên Klook, Agoda, Traveloka.</p>
<div style="display:flex;gap:10px;flex-wrap:wrap"><a class="btn" href="#diem-den">Chọn điểm đến</a><a class="btn alt" href="{P}/do-du-lich/">Đồ du lịch nên mang</a></div></div>
<div class="facts"><div><b>{len(DEST)}</b>điểm đến trong nước</div><div><b>{len(GEAR)}</b>món đồ du lịch nên có</div><div><b>3</b>sàn đặt dịch vụ uy tín</div></div>
</div>
<div class="heroart">{pic("home", CMAP["home"][0])}</div>
{credit("home")}
</section>
<section class="band wrap" id="diem-den"><h2>Biển đảo</h2>
<div class="grid">{"".join(destcard(d) for d in DEST if d["slug"] in SEA)}</div>
<h2 style="margin-top:36px">Núi rừng và cao nguyên</h2><div class="grid">{"".join(destcard(d) for d in DEST if d["slug"] not in SEA)}</div></section>
<section class="sand"><div class="band wrap"><h2>Đồ du lịch nên mang</h2><p class="intro">Những món nhỏ giúp chuyến đi nhẹ nhàng hơn, nhất là khi đi cùng trẻ nhỏ.</p>
<div class="gear">{"".join(gearcard(g) for g in GEAR[:6])}</div>
<p style="margin-top:18px"><a class="btn alt" href="{P}/do-du-lich/">Xem đủ {len(GEAR)} món</a></p></div></section>
<section class="band wrap"><h2>Cẩm nang mới</h2><div class="posts">{"".join(postcard(p) for p in POSTS)}</div></section>"""
page("/", f"{N}: cẩm nang du lịch Việt Nam tự túc",
     "Cẩm nang du lịch Việt Nam tự túc: Đà Lạt, Phú Quốc, Hạ Long, Sa Pa, Đà Nẵng – Hội An, Nha Trang. Kinh nghiệm đi lại, nơi ở, món ngon và đồ du lịch nên mang.",
     home, [ORG, {"@context": "https://schema.org", "@type": "WebSite", "name": N, "url": B + "/", "inLanguage": "vi", "publisher": {"@id": B + "/#org"}},
            {"@context": "https://schema.org", "@type": "ItemList", "name": "Điểm đến", "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "url": f'{B}/du-lich-{d["slug"]}/', "name": f'Du lịch {d["name"]}'} for i, d in enumerate(DEST)]}],
     active="/")

# ---------- Trang điểm đến (dàn bài theo các web top Google) ----------
YEAR = date.today().year
UPD = date.today().strftime("%d/%m/%Y")
for d in DEST:
    path = f'/du-lich-{d["slug"]}/'
    nm = e(d["name"])
    x = EXTRA[d["slug"]]
    cb, cld = crumbs([("Trang chủ", "/"), (f'Du lịch {d["name"]}', None)])
    posts = [p for p in POSTS if p["dest"] == d["slug"]]
    S = [("khi-nao", f"Nên đi du lịch {nm} vào thời gian nào?", f"<p>{e(d['when'])}</p>"),
         ("cach-den", f"Đến {nm} bằng phương tiện gì?", f'<p>{e(d["go"])}</p><div class="aff"><a class="tv" href="{e(link(d["slug"] + ":traveloka", TRAVELOKA))}" {REL}>Tìm vé máy bay trên Traveloka</a></div>'),
         ("di-chuyen", f"Di chuyển tại {nm}", f"<p>{e(x['move'])}</p>"),
         ("o-dau", f"Nên ở đâu khi du lịch {nm}?", f'<p>{e(d["stay"])}</p><div class="aff"><a class="a" href="{e(link(d["slug"] + ":agoda", AGODA))}" {REL}>Xem khách sạn {nm} trên Agoda</a></div>'),
         ("dia-diem", f"Địa điểm du lịch {nm} nên đến", "".join(f"<h3>{i + 1}. {e(a)}</h3>" + (f'<figure class="place">{pic(PLACE_IMG[d["slug"]][i], CMAP[PLACE_IMG[d["slug"]][i]][0])}<figcaption>{e(CMAP[PLACE_IMG[d["slug"]][i]][0])}. Ảnh: <a href="{CMAP[PLACE_IMG[d["slug"]][i]][3]}" rel="nofollow noopener">Unsplash</a></figcaption></figure>' if PLACE_IMG[d["slug"]][i] else "") + f"<p>{e(b)}</p>" for i, (a, b) in enumerate(d["see"])) +
          f'<div class="aff"><a class="k" href="{e(link(d["slug"] + ":klook", KLOOK))}" {REL}>Đặt vé tham quan, tour {nm} trên Klook</a></div>'),
         *([("mang-xa-hoi", f"Ảnh, video {nm} mới từ mạng xã hội", embeds(EMBEDS[d["slug"]], nm))] if EMBEDS.get(d["slug"]) else []),
         ("an-gi", f"Ăn gì khi du lịch {nm}?", '<ul class="eat">' + "".join(f"<li>{e(v)}</li>" for v in d["eat"]) + "</ul>"),
         ("lich-trinh", f"Gợi ý lịch trình du lịch {nm} tự túc", '<ol class="days">' + "".join(f'<li><span class="n">{a}</span><span>{e(b)}</span></li>' for a, b in x["plan"]) + "</ol>"),
         ("chi-phi", f"Chi phí du lịch {nm} gồm những gì?", "<ul>" + "".join(f"<li>{e(v)}</li>" for v in x["cost"]) + "</ul><p class=\"note\">Giá thay đổi theo mùa, hãy xem giá mới nhất trên các sàn trước khi đi.</p>"),
         ("meo", f"Mẹo hay khi du lịch {nm}", "<ul>" + "".join(f"<li>{e(v)}</li>" for v in x["tips"]) + "</ul>"),
         ("mang-gi", f"Đi {nm} nên mang gì?", '<div class="gear">' + "".join(gearcard(GMAP[g]) for g in d["gear"]) + "</div>"),
         ("hoi-dap", f"Hỏi đáp du lịch {nm}", "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in d["faq"]))]
    toc = ('<aside class="toc"><b>Mục lục</b>' + "".join(f'<a href="#{i}">{n + 1}. {t}</a>' for n, (i, t, _) in enumerate(S)) +
           aff_dest(d).replace('class="aff"', 'class="aff" style="flex-direction:column"') + "</aside>")
    secs = "".join(f'<section id="{i}"{" class=faq" if i == "hoi-dap" else ""}><h2>{n + 1}. {t}</h2>{c}</section>' for n, (i, t, c) in enumerate(S))
    h1 = f"Kinh nghiệm du lịch {nm} tự túc từ A đến Z cho người đi lần đầu"
    body = (f'<div class="dhero">{pic(d["img"], CMAP[d["img"]][0], big=True, eager=True)}</div>{credit(d["img"])}'
            f'<div class="band wrap">{cb}<h1>{h1}</h1><p class="note">Người viết: {N} · Cập nhật {UPD}</p>{DISC}'
            f'<div class="guide"><article><p class="intro">{e(d["intro"])}</p>{secs}'
            + (f'<section><h2>Bài viết liên quan</h2><div class="posts">{"".join(postcard(p) for p in posts)}</div></section>' if posts else "") +
            f'</article>{toc}</div><h2>Điểm đến khác</h2>{dest_links}</div>')
    page(path, f'Kinh nghiệm du lịch {d["name"]} tự túc {YEAR} từ A–Z | {N}', d["desc"], body,
         [cld, article_ld(path, h1.replace("&amp;", "&"), d["desc"], d["img"])], og_img=d["img"], og_type="article")

# ---------- Đồ du lịch ----------
cb, cld = crumbs([("Trang chủ", "/"), ("Đồ du lịch", None)])
page("/do-du-lich/", f"Đồ du lịch nên mang: vali, kem chống nắng, áo phao | {N}",
     "Danh sách đồ du lịch nên mang khi đi biển, đi núi và đi cùng trẻ nhỏ: vali xách tay, túi chống nước, kem chống nắng, áo phao, sạc dự phòng. Gợi ý mua trên Shopee.",
     f'<section class="band wrap">{cb}<h1>Đồ du lịch nên mang</h1>{DISC}<p class="intro">Mỗi món kèm lý do nên mang và cách chọn. Bấm "Xem trên Shopee" để so sánh giá và đánh giá của người mua.</p>'
     f'<div class="gear">{"".join(gearcard(g) for g in GEAR)}</div></section>',
     [cld, {"@context": "https://schema.org", "@type": "ItemList", "name": "Đồ du lịch nên mang", "itemListElement": [
         {"@type": "ListItem", "position": i + 1, "name": g["name"]} for i, g in enumerate(GEAR)]}], active="/do-du-lich/")

# ---------- Cẩm nang ----------
cb, cld = crumbs([("Trang chủ", "/"), ("Cẩm nang", None)])
page("/cam-nang/", f"Cẩm nang du lịch Việt Nam | {N}",
     "Cẩm nang du lịch trong nước: kinh nghiệm đặt dịch vụ online, đồ cần mang khi đi cùng trẻ nhỏ, mùa đẹp nhất của từng điểm đến.",
     f'<section class="band wrap">{cb}<h1>Cẩm nang du lịch</h1><p class="intro">Kinh nghiệm thực tế để chuyến đi nhẹ nhàng hơn.</p><div class="posts">{"".join(postcard(p) for p in POSTS)}</div>'
     f'<h2 style="margin-top:36px">Cẩm nang theo điểm đến</h2>{dest_links}</section>', [cld], active="/cam-nang/")
for p in POSTS:
    path = f'/cam-nang/{p["slug"]}/'
    cb, cld = crumbs([("Trang chủ", "/"), ("Cẩm nang", "/cam-nang/"), (p["t"], None)])
    rel = [DMAP[p["dest"]]] if p["dest"] else DEST[:3]
    body = (f'<section class="band wrap">{cb}<article><h1>{e(p["t"])}</h1><p class="note">Cập nhật {date.fromisoformat(p["date"]).strftime("%d/%m/%Y")}</p>{DISC}'
            + "".join(f"<p>{e(x)}</p>" for x in p["b"]) +
            f'<h2>Đồ nên mang</h2><div class="gear">{"".join(gearcard(GMAP[g]) for g in p["gear"])}</div></article>'
            f'<h2 style="margin-top:32px">Điểm đến gợi ý</h2><div class="grid">{"".join(destcard(d) for d in rel)}</div></section>')
    page(path, f'{p["t"]} | {N}', p["desc"], body, [cld, article_ld(path, p["t"], p["desc"], "home", p["date"])], active="/cam-nang/", og_type="article")

# ---------- Giới thiệu ----------
cb, cld = crumbs([("Trang chủ", "/"), ("Giới thiệu", None)])
page("/gioi-thieu/", f"Giới thiệu {N} và chính sách link affiliate",
     f"{N} là trang cẩm nang du lịch Việt Nam tự túc. Tìm hiểu cách chúng tôi viết bài và cách các link tiếp thị liên kết hoạt động.",
     f"""<section class="band wrap">{cb}<div class="split">
<div><h1>Về {N}</h1>
<p>{N} là trang cẩm nang du lịch Việt Nam tự túc, viết cho người đi lần đầu và gia đình có con nhỏ. Mỗi bài trả lời gọn các câu hỏi: đi mùa nào, đi bằng gì, ở đâu, chơi gì, ăn gì và mang gì.</p>
<p>Chúng tôi không tự tổ chức tour và không nhận tiền đặt dịch vụ của bạn. Khi bạn đặt khách sạn, vé tham quan hay mua đồ, bạn đặt và thanh toán trực tiếp trên Klook, Agoda, Traveloka hoặc Shopee.</p>
<div class="box" id="affiliate"><h2>Link tiếp thị liên kết (affiliate)</h2>
<p>Một số link trên web là link tiếp thị liên kết. Nếu bạn đặt dịch vụ hoặc mua hàng qua link đó, sàn có thể trả cho {N} một khoản hoa hồng nhỏ. Giá bạn trả không thay đổi.</p>
<p>Hoa hồng giúp chúng tôi duy trì web và viết thêm bài. Chúng tôi chỉ gợi ý những thứ thấy hữu ích cho chuyến đi.</p></div></div>
<div><h2>Người viết</h2><div class="empty"><p><b>Ảnh và vài dòng về bạn.</b></p><p class="note">Ví dụ: tên, đã đi những nơi nào, vì sao viết cẩm nang. Người đọc tin bài viết hơn khi biết ai viết.</p></div>
<div class="box"><h2>Liên hệ</h2><p>Email: {e(SITE['email'])}<br><a href="{e(SITE['facebook'])}" rel="noopener">Fanpage Facebook</a><br>Góp ý, hợp tác quảng cáo hoặc báo thông tin chưa đúng, vui lòng gửi email.</p></div></div>
</div></section>""", [cld, ORG], active="/gioi-thieu/")

# ---------- 404, robots, sitemap ----------
page("/404.html", f"Không tìm thấy trang | {N}", "Trang bạn tìm không còn hoặc đã đổi địa chỉ.",
     f'<section class="band wrap"><h1>Không tìm thấy trang</h1><p>Trang này không còn hoặc đã đổi địa chỉ.</p><a class="btn" href="{P}/">Về trang chủ</a></section>',
     robots="noindex", in_sitemap=False)
open(os.path.join(ROOT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {B}/sitemap.xml\n")
today = date.today().isoformat()
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + \
     "".join(f"  <url><loc>{B}{u}</loc><lastmod>{today}</lastmod></url>\n" for u in URLS) + "</urlset>\n"
open(os.path.join(ROOT, "sitemap.xml"), "w").write(sm)
print(f"Đã tạo {len(URLS)} trang + 404, sitemap.xml, robots.txt")
