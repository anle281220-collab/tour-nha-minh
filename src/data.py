# Dữ liệu website VietNamTravel. Sửa ở đây rồi chạy: python3 src/build.py
# LINK AFFILIATE: hiện là link TẠM tới trang chủ / trang tìm kiếm của từng sàn.
# Khi có link affiliate thật, thay vào dict LINKS bên dưới (theo đúng tên khóa).

SITE = {
    "name": "VietNamTravel",
    "base": "https://anle281220-collab.github.io/tour-nha-minh",  # đổi khi có tên miền riêng
    "path": "/tour-nha-minh",  # đổi thành "" khi có tên miền riêng
    "email": "lienhe@vietnamtravel.example",  # thay bằng email thật
    "facebook": "https://www.facebook.com/",  # thay bằng fanpage thật
}

def shopee(q):
    from urllib.parse import quote
    return "https://shopee.vn/search?keyword=" + quote(q)

# Link mặc định theo sàn. Thay bằng link affiliate thật.
KLOOK = "https://www.klook.com/vi/"
AGODA = "https://www.agoda.com/vi-vn/"
TRAVELOKA = "https://www.traveloka.com/vi-vn/"

# Link riêng cho từng mục (ghi đè link mặc định). Ví dụ: LINKS["da-lat:agoda"] = "https://..."
LINKS = {}

DEST = [
    {"slug": "da-lat", "name": "Đà Lạt", "img": "da-lat",
     "desc": "Kinh nghiệm du lịch Đà Lạt tự túc: mùa đẹp nhất, cách đi, nên ở khu nào, chơi gì, ăn gì. Gợi ý đặt khách sạn và vé tham quan Đà Lạt giá tốt.",
     "intro": "Đà Lạt nằm trên cao nguyên Lâm Viên, cao khoảng 1.500 m nên mát quanh năm. Thành phố có hồ Xuân Hương ở trung tâm, rừng thông, đồi chè và vườn dâu, hợp cả cặp đôi lẫn gia đình có con nhỏ.",
     "when": "Từ tháng 12 đến tháng 3 trời khô, se lạnh và nhiều hoa. Tháng 5 đến tháng 10 là mùa mưa, thường mưa chiều nhưng giá phòng mềm hơn.",
     "go": "Từ TP.HCM có xe giường nằm chạy khoảng 7–8 tiếng. Đi máy bay thì hạ cánh ở sân bay Liên Khương, cách trung tâm khoảng 30 km.",
     "stay": "Ở quanh hồ Xuân Hương và chợ Đà Lạt để đi bộ ra chợ đêm. Muốn yên tĩnh, ngắm đồi thông thì chọn homestay ở ngoại ô.",
     "see": [("Hồ Xuân Hương", "Đạp xe hoặc đi bộ quanh hồ buổi sáng."), ("Đồi chè Cầu Đất", "Đồi chè xanh và cánh đồng điện gió, đẹp nhất lúc bình minh."),
             ("Thác Datanla", "Có máng trượt xuyên rừng, trẻ em rất thích."), ("Vườn dâu", "Cho bé tự hái dâu tại vườn."), ("Ga Đà Lạt", "Nhà ga cổ để chụp ảnh và đi tàu ngắn.")],
     "eat": ["Bánh căn", "Bánh tráng nướng", "Lẩu gà lá é", "Sữa đậu nành nóng", "Kem bơ"],
     "faq": [("Đi Đà Lạt mấy ngày là đủ?", "3 ngày 2 đêm đủ đi các điểm chính. Thêm một ngày nếu muốn đi Cầu Đất và săn mây."),
             ("Đi Đà Lạt với trẻ nhỏ cần mang gì?", "Áo ấm vì đêm lạnh, kem chống muỗi, thuốc say xe cho chặng đèo và một bộ quần áo dự phòng.")],
     "gear": ["ao-am", "thuoc-say-xe", "sac-du-phong"]},
    {"slug": "phu-quoc", "name": "Phú Quốc", "img": "phu-quoc",
     "desc": "Kinh nghiệm du lịch Phú Quốc tự túc: mùa biển đẹp, cách di chuyển, nên ở Dương Đông hay phía Nam, lặn san hô, cáp treo, món ngon. Gợi ý đặt resort giá tốt.",
     "intro": "Phú Quốc là đảo lớn nhất Việt Nam, nổi tiếng với bãi Sao cát trắng, nước biển trong và cụm đảo phía Nam để lặn ngắm san hô. Đây là điểm nghỉ dưỡng biển hợp cho gia đình.",
     "when": "Mùa khô từ tháng 11 đến tháng 4 biển êm, trời nắng. Từ tháng 5 đến tháng 10 có mưa và sóng lớn hơn ở bờ Tây.",
     "go": "Có chuyến bay thẳng từ Hà Nội và TP.HCM tới sân bay Phú Quốc. Trên đảo nên thuê xe máy hoặc gọi xe công nghệ.",
     "stay": "Dương Đông gần chợ đêm và nhiều quán ăn. Muốn yên tĩnh, gần bãi Sao và cáp treo Hòn Thơm thì ở phía Nam quanh An Thới.",
     "see": [("Bãi Sao", "Bãi cát trắng mịn, nước nông, hợp cho trẻ."), ("Cáp treo Hòn Thơm", "Cáp treo vượt biển ra đảo Hòn Thơm."),
             ("Lặn ngắm san hô An Thới", "Tour tàu đi 3–4 đảo phía Nam, có áo phao."), ("Chợ đêm Phú Quốc", "Ăn hải sản và mua đặc sản."), ("Ngắm hoàng hôn", "Bờ Tây đảo có hoàng hôn trên biển rất đẹp.")],
     "eat": ["Gỏi cá trích", "Bún quậy", "Nhum nướng mỡ hành", "Ghẹ Hàm Ninh"],
     "faq": [("Phú Quốc nên đi mấy ngày?", "4 ngày 3 đêm là vừa: một ngày đi tour đảo, một ngày cáp treo, còn lại tắm biển, nghỉ ngơi."),
             ("Trẻ em đi tàu lặn san hô được không?", "Được, tàu có áo phao. Bé nhỏ có thể ngắm san hô bằng kính ở chỗ nước nông cùng bố mẹ.")],
     "gear": ["kem-chong-nang", "ao-phao-tre-em", "tui-chong-nuoc"]},
    {"slug": "ha-long", "name": "Hạ Long", "img": "ha-long",
     "desc": "Kinh nghiệm du lịch Hạ Long: nên đi du thuyền ngủ đêm hay đi trong ngày, chèo kayak, hang Sửng Sốt, đảo Ti Tốp, ở Bãi Cháy, món ngon. Gợi ý đặt du thuyền giá tốt.",
     "intro": "Vịnh Hạ Long ở Quảng Ninh là Di sản thiên nhiên thế giới được UNESCO công nhận, với gần 2.000 đảo đá vôi. Ngủ một đêm trên du thuyền là cách trọn vẹn nhất để ngắm vịnh.",
     "when": "Từ tháng 4 đến tháng 10 trời nắng, hợp tắm biển và chèo kayak. Mùa đông mát hơn nhưng có thể có sương mù.",
     "go": "Từ Hà Nội đi cao tốc khoảng 2,5–3 tiếng, nhiều xe limousine đón tận nơi. Đi máy bay thì hạ cánh ở sân bay Vân Đồn.",
     "stay": "Bãi Cháy có nhiều khách sạn, gần cảng tàu du lịch. Nếu đi du thuyền ngủ đêm thì không cần đặt khách sạn đêm đó.",
     "see": [("Du thuyền ngủ đêm", "Ngắm hoàng hôn và bình minh trên vịnh."), ("Chèo kayak", "Chèo qua hang và làng chài."),
             ("Hang Sửng Sốt", "Một trong những hang lớn và đẹp nhất vịnh."), ("Đảo Ti Tốp", "Leo lên đỉnh ngắm toàn cảnh vịnh."), ("Cáp treo Nữ Hoàng", "Ngắm vịnh từ trên cao ở Bãi Cháy.")],
     "eat": ["Chả mực Hạ Long", "Bánh cuốn chả mực", "Sá sùng", "Hải sản tươi"],
     "faq": [("Nên đi du thuyền 1 ngày hay ngủ đêm?", "Ngủ đêm đáng tiền hơn vì có thêm hoàng hôn, câu mực đêm và bình minh trên vịnh."),
             ("Trẻ em ngủ trên du thuyền có an toàn không?", "Du thuyền có lan can, áo phao và nhân viên trực đêm. Nên chọn phòng có cửa sổ thay vì ban công nếu bé còn nhỏ.")],
     "gear": ["thuoc-say-xe", "tui-chong-nuoc", "kem-chong-nang"]},
    {"slug": "sa-pa", "name": "Sa Pa", "img": "sa-pa",
     "desc": "Kinh nghiệm du lịch Sa Pa tự túc: mùa lúa đẹp nhất, cách đi từ Hà Nội, cáp treo Fansipan, bản Cát Cát, Tả Van, món ngon. Gợi ý đặt khách sạn và vé cáp treo.",
     "intro": "Sa Pa ở Lào Cai nổi tiếng với ruộng bậc thang, bản làng của người H'Mông, Dao và đỉnh Fansipan cao 3.143 m. Trời mát quanh năm, mùa đông có thể rất lạnh.",
     "when": "Tháng 5–6 là mùa nước đổ, tháng 9 lúa chín vàng. Tháng 12–1 lạnh, có năm có băng tuyết trên đỉnh Fansipan.",
     "go": "Từ Hà Nội đi xe giường nằm hoặc limousine theo cao tốc khoảng 5–6 tiếng. Có thể đi tàu hỏa đêm tới Lào Cai rồi đi xe lên Sa Pa.",
     "stay": "Ở trung tâm gần nhà thờ Đá để tiện đi lại, ăn uống. Muốn trải nghiệm bản làng thì ở homestay Tả Van hoặc Lao Chải.",
     "see": [("Cáp treo Fansipan", "Lên gần đỉnh núi cao nhất Đông Dương."), ("Bản Cát Cát", "Bản người H'Mông gần trung tâm, đi bộ được."),
             ("Lao Chải – Tả Van", "Thung lũng ruộng bậc thang đẹp nhất Sa Pa."), ("Nhà thờ Đá", "Biểu tượng của thị xã, đẹp về đêm."), ("Đèo Ô Quy Hồ", "Một trong những con đèo đẹp nhất miền Bắc.")],
     "eat": ["Thắng cố", "Cá hồi Sa Pa", "Lợn cắp nách", "Đồ nướng chợ đêm"],
     "faq": [("Đi Sa Pa mấy ngày?", "3 ngày 2 đêm là vừa: một ngày Fansipan, một ngày đi bản và ruộng bậc thang."),
             ("Lên Fansipan có phải leo bộ không?", "Không, có cáp treo lên gần đỉnh, chỉ còn một đoạn bậc thang ngắn.")],
     "gear": ["ao-am", "giay-di-bo", "sac-du-phong"]},
    {"slug": "da-nang-hoi-an", "name": "Đà Nẵng – Hội An", "img": "hoi-an",
     "desc": "Kinh nghiệm du lịch Đà Nẵng – Hội An tự túc: mùa đẹp, biển Mỹ Khê, Bà Nà Hills, phố cổ Hội An, rừng dừa Bảy Mẫu, mì Quảng, cao lầu. Gợi ý đặt khách sạn và vé Bà Nà.",
     "intro": "Đà Nẵng có biển Mỹ Khê dài, Bà Nà Hills và cầu Rồng. Cách khoảng 30 km là phố cổ Hội An, Di sản văn hóa thế giới, đẹp nhất khi lên đèn lồng buổi tối. Gộp hai nơi trong một chuyến là hợp lý nhất.",
     "when": "Từ tháng 2 đến tháng 8 ít mưa, nắng đẹp. Tháng 10–11 là mùa mưa bão miền Trung, Hội An có thể ngập.",
     "go": "Bay thẳng tới sân bay Đà Nẵng từ nhiều tỉnh. Từ Đà Nẵng đi Hội An bằng taxi, xe công nghệ hoặc xe buýt khoảng 45 phút.",
     "stay": "Ở Đà Nẵng chọn khách sạn ven biển Mỹ Khê. Ở Hội An chọn gần phố cổ để đi bộ, hoặc gần biển An Bàng cho yên tĩnh.",
     "see": [("Biển Mỹ Khê", "Bãi biển dài ngay trong thành phố."), ("Bà Nà Hills", "Cáp treo, Cầu Vàng và khu vui chơi trên núi."),
             ("Phố cổ Hội An", "Đi bộ, thả đèn hoa đăng trên sông Hoài buổi tối."), ("Rừng dừa Bảy Mẫu", "Đi thuyền thúng trong rừng dừa nước."), ("Ngũ Hành Sơn", "Núi đá vôi có chùa và hang động.")],
     "eat": ["Mì Quảng", "Bánh xèo", "Cao lầu", "Cơm gà Hội An", "Bánh mì Hội An"],
     "faq": [("Nên ở Đà Nẵng hay Hội An?", "Đi 4 ngày thì ở Đà Nẵng 2 đêm, Hội An 1 đêm để kịp ngắm phố cổ về đêm."),
             ("Phố cổ Hội An có thu vé không?", "Có vé tham quan phố cổ, mua ở các chốt vào phố.")],
     "gear": ["kem-chong-nang", "vali-xach-tay", "sac-du-phong"]},
    {"slug": "nha-trang", "name": "Nha Trang", "img": "nha-trang",
     "desc": "Kinh nghiệm du lịch Nha Trang tự túc: mùa biển đẹp, tour 4 đảo, lặn Hòn Mun, tháp Bà Ponagar, tắm bùn, bún chả cá. Gợi ý đặt khách sạn và vé VinWonders.",
     "intro": "Nha Trang ở Khánh Hòa có vịnh biển đẹp, bãi tắm ngay trung tâm thành phố và nhiều đảo nhỏ để đi tàu, lặn ngắm san hô. Đây là điểm biển gần TP.HCM, hợp cho chuyến cuối tuần dài.",
     "when": "Từ tháng 1 đến tháng 8 biển êm, nắng nhiều. Tháng 10–12 có mưa và gió mùa.",
     "go": "Bay tới sân bay Cam Ranh, cách trung tâm khoảng 35 km. Từ TP.HCM có thể đi tàu hỏa hoặc xe giường nằm.",
     "stay": "Ở đường Trần Phú ven biển để ra biển và đi ăn tiện nhất.",
     "see": [("Tour 4 đảo", "Đi tàu tắm biển, lặn san hô trong một ngày."), ("Hòn Mun", "Khu bảo tồn biển, lặn ngắm san hô đẹp."),
             ("Tháp Bà Ponagar", "Đền tháp Chăm cổ bên sông Cái."), ("Tắm bùn khoáng", "Thư giãn sau ngày đi biển."), ("VinWonders Nha Trang", "Khu vui chơi trên đảo, đi bằng cáp treo hoặc tàu.")],
     "eat": ["Bún chả cá", "Nem nướng Ninh Hòa", "Bánh căn", "Hải sản"],
     "faq": [("Nha Trang nên đi mấy ngày?", "3 ngày 2 đêm: một ngày đi đảo, một ngày tham quan thành phố và tắm bùn."),
             ("Tour 4 đảo có hợp với trẻ nhỏ không?", "Hợp, có chỗ tắm biển nước nông. Nên mang kem chống nắng và nón cho bé.")],
     "gear": ["kem-chong-nang", "ao-phao-tre-em", "tui-chong-nuoc"]},
]

# Đồ du lịch gắn link Shopee. "q" là từ khóa tìm trên Shopee (link tạm); thay bằng link affiliate thật qua LINKS["shopee:<id>"].
GEAR = [
    {"id": "vali-xach-tay", "name": "Vali xách tay 20 inch", "q": "vali kéo size 20 xách tay", "tip": "Đủ cho chuyến 3–4 ngày và mang lên máy bay. Chọn loại bánh xe xoay 360°, khóa số."},
    {"id": "tui-chong-nuoc", "name": "Túi chống nước", "q": "túi chống nước đi biển", "tip": "Giữ điện thoại, giấy tờ khô ráo khi đi tàu, lặn san hô hoặc chèo kayak."},
    {"id": "kem-chong-nang", "name": "Kem chống nắng", "q": "kem chống nắng đi biển", "tip": "Chọn loại chống nước, SPF 50 trở lên. Trẻ em dùng loại riêng cho da nhạy cảm."},
    {"id": "ao-phao-tre-em", "name": "Áo phao trẻ em", "q": "áo phao trẻ em", "tip": "Tàu có áo phao nhưng ít size nhỏ. Mang áo vừa người bé sẽ an toàn hơn."},
    {"id": "ao-am", "name": "Áo khoác gió, áo ấm", "q": "áo khoác gió du lịch", "tip": "Cần cho Đà Lạt, Sa Pa vì đêm lạnh. Loại gấp gọn bỏ vừa túi xách."},
    {"id": "giay-di-bo", "name": "Giày đi bộ, trekking", "q": "giày trekking", "tip": "Đế bám tốt cho đường dốc, trơn ở Sa Pa và các bản làng."},
    {"id": "sac-du-phong", "name": "Sạc dự phòng", "q": "sạc dự phòng 10000mah", "tip": "Loại 10.000 mAh mang lên máy bay được, đủ sạc điện thoại 2 lần."},
    {"id": "goi-chu-u", "name": "Gối chữ U", "q": "gối chữ u du lịch", "tip": "Ngủ ngon hơn trên xe giường nằm và máy bay."},
    {"id": "thuoc-say-xe", "name": "Vòng chống say xe", "q": "vòng chống say xe", "tip": "Đeo cổ tay, hợp cho đường đèo lên Đà Lạt và đi tàu. Hỏi dược sĩ nếu cần thuốc."},
]

POSTS = [
    {"slug": "du-lich-voi-con-nho-can-mang-gi", "tag": "Gia đình", "dest": None, "date": "2026-12-09",
     "t": "Đi du lịch với con nhỏ cần mang gì?", "desc": "Danh sách đồ cần mang khi đi du lịch cùng trẻ nhỏ: thuốc, đồ ăn vặt, quần áo dự phòng, áo phao và mẹo chọn lịch trình nhẹ nhàng cho bé.",
     "b": ["Mang đủ thuốc hạ sốt, men tiêu hóa, kem chống muỗi và kem chống nắng cho bé.",
           "Chuẩn bị đồ ăn vặt quen thuộc cho những đoạn xe dài, thêm một bộ quần áo dự phòng trong túi xách tay.",
           "Chọn lịch trình có giờ nghỉ trưa và khách sạn gần điểm chơi để bé không quá mệt."],
     "gear": ["ao-phao-tre-em", "kem-chong-nang", "goi-chu-u"]},
    {"slug": "dat-tour-online-can-luu-y-gi", "tag": "Kinh nghiệm", "dest": None, "date": "2026-12-09",
     "t": "Đặt tour, vé tham quan online cần lưu ý gì?", "desc": "Những điều cần đọc kỹ khi đặt tour và vé tham quan online: giá gồm và không gồm, điều kiện hủy, giờ đón, đánh giá của người đi trước.",
     "b": ["Đọc kỹ phần giá gồm và không gồm: phí đưa đón, bữa ăn, vé trò chơi thường tính riêng.",
           "Xem điều kiện hủy và đổi ngày trước khi thanh toán, nhất là vào mùa cao điểm.",
           "Đọc đánh giá mới nhất của người đi trước, ưu tiên dịch vụ có nhiều đánh giá kèm ảnh thật."],
     "gear": ["sac-du-phong", "vali-xach-tay"]},
    {"slug": "da-lat-mua-nao-dep-nhat", "tag": "Đà Lạt", "dest": "da-lat", "date": "2026-12-09",
     "t": "Đà Lạt mùa nào đẹp nhất?", "desc": "Đà Lạt đẹp nhất vào mùa nào, mùa mưa có nên đi không và cần chuẩn bị gì cho chuyến đi Đà Lạt cùng gia đình.",
     "b": ["Tháng 12 đến tháng 3 trời khô, se lạnh, nhiều hoa, hợp đi cùng gia đình.",
           "Tháng 5 đến tháng 10 là mùa mưa, mưa chiều nhiều nhưng giá phòng mềm hơn.",
           "Dù mùa nào, nên mang áo ấm vì đêm Đà Lạt lạnh."],
     "gear": ["ao-am", "thuoc-say-xe"]},
]

CREDITS = [
    ("Vịnh Hạ Long nhìn từ trên cao", "Vyacheslav Argenberg", "CC BY 4.0", "https://commons.wikimedia.org/wiki/File:Ha_Long_Bay,_Vietnam,_View_from_above.jpg", "hero"),
    ("Hồ Xuân Hương, Đà Lạt", "Ryan Milani", "CC BY-SA 2.0", "https://commons.wikimedia.org/wiki/File:The_lakein_Dalat_(16978657301).jpg", "da-lat"),
    ("Bãi Sao, Phú Quốc", "Trantuonglam", "CC BY-SA 4.0", "https://commons.wikimedia.org/wiki/File:Bai-sao-phu-quoc-tuonglamphotos.jpg", "phu-quoc"),
    ("Du thuyền trên vịnh Hạ Long", "Jakub Hałun", "CC BY 4.0", "https://commons.wikimedia.org/wiki/File:View_of_sea_from_Titov_Island,_Ha_Long_Bay,_Vietnam,_20240128_1337_3732.jpg", "ha-long"),
    ("Ruộng bậc thang Sa Pa", "Christophe95", "CC BY-SA 4.0", "https://commons.wikimedia.org/wiki/File:Rice_terraces_in_Sa_Pa_02.jpg", "sa-pa"),
    ("Phố cổ Hội An về đêm", "Mig Gilbert", "CC BY-SA 2.0", "https://commons.wikimedia.org/wiki/File:Lanterns_in_Hoi_An_(40542858941).jpg", "hoi-an"),
    ("Bãi biển Nha Trang", "Quangpraha", "CC0", "https://commons.wikimedia.org/wiki/File:Nha-trang-3039566.jpg", "nha-trang"),
]
