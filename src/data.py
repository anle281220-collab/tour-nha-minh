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
    {"slug": "ta-xua", "name": "Tà Xùa", "img": "ta-xua",
     "desc": "Kinh nghiệm du lịch Tà Xùa tự túc: mùa săn mây, đường đi từ Hà Nội, sống lưng khủng long, mỏm cá heo, cây cô đơn, homestay, món ngon và lịch trình 2 ngày 1 đêm.",
     "intro": "Tà Xùa thuộc tỉnh Sơn La, nằm trên dãy núi cao hơn 2.800 m, cách Hà Nội khoảng 240 km. Nơi đây được gọi là thiên đường mây của Tây Bắc, nổi tiếng với sống lưng khủng long, đồi chè shan tuyết cổ thụ và bản làng người Mông.",
     "when": "Mùa săn mây đẹp nhất từ tháng 10 đến tháng 4. Ngày đẹp để có mây là ngày đêm lạnh, sáng sớm trời quang và có nắng. Mây thường dày nhất từ sáng sớm đến khoảng 10 giờ.",
     "go": "Từ Hà Nội đi theo hướng Sơn Tây, cầu Trung Hà, quốc lộ 32 rồi quốc lộ 37 lên Phù Yên, Bắc Yên. Có xe limousine chạy đêm, đi khoảng 5 tiếng. Đường lên trung tâm Tà Xùa đã đổ bê tông nhưng hẹp, dốc và nhiều khúc cua.",
     "stay": "Tà Xùa chủ yếu là homestay và nhà nghỉ nhỏ, tập trung quanh trung tâm xã. Có nơi ở nhà sàn ngủ chung, có nơi có phòng riêng hoặc bungalow nhìn ra thung lũng. Dịp lễ Tết nên đặt phòng sớm vì số phòng ít.",
     "see": [("Sống lưng khủng long", "Đoạn sống núi dài khoảng 1,5 km, hai bên là thung lũng sâu. Sáng sớm mây phủ kín bên dưới, đây là điểm săn mây nổi tiếng nhất Tây Bắc."),
             ("Mỏm cá heo", "Hai phiến đá phủ rêu nhô ra như chú cá heo bơi giữa biển mây, nằm trên đường đi đồi chè."),
             ("Cây cô đơn", "Cây táo mèo đứng một mình trên đỉnh đồi, là chỗ ngắm hoàng hôn đẹp, nhất là khoảng 17 giờ 30."),
             ("Đồi chè shan tuyết cổ thụ", "Những cây chè hơn trăm năm tuổi mọc giữa mây mù. Nên mua ít trà Tà Xùa làm quà."),
             ("Thảo nguyên Tà Xùa", "Đồi cỏ rộng, đường dễ đi, hợp để chụp ảnh, dã ngoại và cắm trại."),
             ("Quán cà phê ngắm mây", "Nhiều quán có hiên nhìn thẳng ra thung lũng, ngồi uống trà nóng chờ mây lên hoặc ngắm hoàng hôn.")],
     "eat": ["Cháo mắc nhung", "Lẩu gà đen", "Thịt trâu gác bếp", "Cơm lam", "Xôi ngũ sắc", "Cá hồi, cá tầm"],
     "faq": [("Tà Xùa đi mấy ngày là đủ?", "2 ngày 1 đêm là vừa: chiều tới ngắm hoàng hôn, sáng hôm sau săn mây ở sống lưng khủng long rồi về."),
             ("Đi Tà Xùa có nhất thiết tự lái xe máy không?", "Không. Nếu chưa quen đường đèo dốc, hãy đi xe limousine lên rồi thuê xe ôm người địa phương chở đi các điểm.")],
     "gear": ["ao-am", "giay-di-bo", "thuoc-say-xe"]},
    {"slug": "da-nang-hoi-an", "name": "Đà Nẵng – Hội An", "img": "da-nang-hoi-an",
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

# Ảnh: Unsplash (giấy phép Unsplash, dùng miễn phí cả thương mại). (mô tả, tác giả, giấy phép, link, khóa ảnh)
CREDITS = [
    ('Biển mây phủ thung lũng vùng núi Tà Xùa', "Unsplash", "Giấy phép Unsplash", 'https://unsplash.com/photos/a-view-of-a-valley-with-mountains-in-the-background-GwvxlZqyIaI', 'ta-xua'),
    ('Núi đồi trùng điệp ở Tà Xùa', "Unsplash", "Giấy phép Unsplash", 'https://unsplash.com/photos/green-rolling-hills-and-mountains-under-a-cloudy-sky-80q0LTzUs_g', 'tx-doi'),
    ('Đồi cỏ và mây vùng núi Tà Xùa', "Unsplash", "Giấy phép Unsplash", 'https://unsplash.com/photos/rolling-hills-and-misty-clouds-in-a-mountain-landscape-4J7Rux7LMLo', 'tx-thao'),
    ('Biển mây và bản làng lên đèn lúc chập tối', "Unsplash", "Giấy phép Unsplash", 'https://unsplash.com/photos/mountain-village-lights-glow-through-fog-at-dusk-yp0F4YCrgK4', 'tx-may'),
    ('Vịnh Hạ Long lúc hoàng hôn nhìn từ trên cao', "Unsplash", "Giấy phép Unsplash", 'https://unsplash.com/photos/karst-islands-in-the-ocean-at-sunset-wTJQjCQm90k', 'home'),
    ('Đồi thông Đà Lạt trong sương sớm', "Unsplash", "Giấy phép Unsplash", 'https://unsplash.com/photos/a-grassy-field-with-trees-and-mountains-in-the-background-Fl3bY0hWXv4', 'da-lat'),
    ('Bãi biển cát trắng nước xanh ở Phú Quốc', "Unsplash", "Giấy phép Unsplash", 'https://unsplash.com/photos/a-beach-with-palm-trees-and-a-white-sand-beach-r6CIzamxaek', 'phu-quoc'),
    ('Thuyền du lịch giữa các đảo đá vôi vịnh Hạ Long', "Unsplash", "Giấy phép Unsplash", 'https://unsplash.com/photos/high-angle-photography-of-boats-on-water-near-hill-during-daytime-vcu-OZBxxRk', 'ha-long'),
    ('Ruộng bậc thang và bản làng Sa Pa nhìn từ trên cao', "Unsplash", "Giấy phép Unsplash", 'https://unsplash.com/photos/terraced-rice-fields-in-mountain-valley-9r2yeRccyls', 'sa-pa'),
    ('Phố cổ Hội An lên đèn lồng buổi tối', "Unsplash", "Giấy phép Unsplash", 'https://unsplash.com/photos/a-group-of-people-riding-bikes-down-a-street-dpj0K1CEjAw', 'da-nang-hoi-an'),
    ('Bờ biển Nha Trang nhìn từ trên cao', "Unsplash", "Giấy phép Unsplash", 'https://unsplash.com/photos/aerial-view-of-beach-dLkyhhC-e6Y', 'nha-trang'),
    ('Đồi chè xanh ở Đà Lạt', "Unsplash", "Giấy phép Unsplash", 'https://unsplash.com/photos/woman-in-white-dress-standing-on-green-grass-field-under-white-clouds-during-daytime-vjugbPUhmlE', 'dl-che'),
    ('Hái dâu tây tại vườn', "Unsplash", "Giấy phép Unsplash", 'https://unsplash.com/photos/a-person-holding-a-container-of-strawberries-in-their-hands-8BePym2KiqE', 'dl-dau'),
    ('Nhà ga Đà Lạt với ba mái nhọn', "Unsplash", "Giấy phép Unsplash", 'https://unsplash.com/photos/a-building-with-a-clock-on-the-front-of-it-SeJuYBYRUro', 'dl-ga'),
    ('Bãi biển hàng dừa ở Phú Quốc', "Unsplash", "Giấy phép Unsplash", 'https://unsplash.com/photos/green-palm-trees-near-beach-umbrellas-during-daytime-DxKMiUXirxg', 'pq-sao'),
    ('Cáp treo vượt biển ở Phú Quốc', "Unsplash", "Giấy phép Unsplash", 'https://unsplash.com/photos/cable-cars-travel-between-towers-over-a-bay-bFXZGMoE5yE', 'pq-cap'),
    ('Lặn ngắm san hô', "Unsplash", "Giấy phép Unsplash", 'https://unsplash.com/photos/a-person-swimming-in-the-water-near-a-coral-reef-TNWUR__bOCE', 'pq-lan'),
    ('Quầy hải sản ở chợ đêm', "Unsplash", "Giấy phép Unsplash", 'https://unsplash.com/photos/fresh-seafood-displayed-on-ice-at-a-market-zNsXLClT73o', 'pq-cho'),
    ('Hoàng hôn trên biển Phú Quốc', "Unsplash", "Giấy phép Unsplash", 'https://unsplash.com/photos/a-beach-at-sunset-with-a-boat-in-the-water-2fhd8aZTn38', 'pq-hh'),
    ('Du thuyền trên vịnh Hạ Long', "Unsplash", "Giấy phép Unsplash", 'https://unsplash.com/photos/a-large-body-of-water-filled-with-lots-of-boats-DTPWYhYTBg0', 'hl-tau'),
    ('Chèo kayak trong hang ở Hạ Long', "Unsplash", "Giấy phép Unsplash", 'https://unsplash.com/photos/a-group-of-people-in-canoes-paddling-through-a-cave-z944TIu1kZ0', 'hl-kayak'),
    ('Bãi biển nước xanh giữa núi đá vôi vịnh Hạ Long', "Unsplash", "Giấy phép Unsplash", 'https://unsplash.com/photos/boats-on-turquoise-ha-long-bay-kG7pOXbBfNs', 'hl-titop'),
    ('Cáp treo Nữ Hoàng ở Hạ Long', "Unsplash", "Giấy phép Unsplash", 'https://unsplash.com/photos/cable-car-over-blue-water-with-boats-below-bnCckUe_Dus', 'hl-cap'),
    ('Đỉnh Fansipan trên biển mây', "Unsplash", "Giấy phép Unsplash", 'https://unsplash.com/photos/a-flag-on-top-of-a-mountain-with-clouds-in-the-background-lQbryBcD_ZY', 'sp-fan'),
    ('Bản làng giữa ruộng lúa Sa Pa', "Unsplash", "Giấy phép Unsplash", 'https://unsplash.com/photos/a-small-village-in-the-mountains-vAO0avD3Zn8', 'sp-ban'),
    ('Thung lũng ruộng bậc thang Sa Pa', "Unsplash", "Giấy phép Unsplash", 'https://unsplash.com/photos/the-sun-is-setting-over-a-green-valley-DY5cv04E42I', 'sp-ruong'),
    ('Núi rừng phủ mây vùng Sa Pa', "Unsplash", "Giấy phép Unsplash", 'https://unsplash.com/photos/a-mountain-covered-in-clouds-and-trees-Oma87oH2nDE', 'sp-deo'),
    ('Biển Mỹ Khê, Đà Nẵng', "Unsplash", "Giấy phép Unsplash", 'https://unsplash.com/photos/a-sandy-beach-with-people-on-it-and-a-city-in-the-background-BlYE8b80UHo', 'dn-bien'),
    ('Cầu Vàng ở Bà Nà Hills', "Unsplash", "Giấy phép Unsplash", 'https://unsplash.com/photos/golden-bridge-held-by-giant-hands-in-vietnam-CsoQ-jm_0vQ', 'dn-cau'),
    ('Thuyền trên sông Hoài, Hội An', "Unsplash", "Giấy phép Unsplash", 'https://unsplash.com/photos/a-group-of-people-in-small-boats-on-a-river-owU4CVUvEyM', 'dn-pho'),
    ('Thuyền thúng ở rừng dừa Bảy Mẫu', "Unsplash", "Giấy phép Unsplash", 'https://unsplash.com/photos/round-boats-in-a-canal-with-palm-trees-and-buildings-mH3qolw-dMg', 'dn-dua'),
    ('Ngũ Hành Sơn nhìn từ trên cao', "Unsplash", "Giấy phép Unsplash", 'https://unsplash.com/photos/a-view-of-a-city-with-mountains-in-the-background-QLka5L-QTOI', 'dn-nhs'),
    ('Lặn ngắm cá ở biển Nha Trang', "Unsplash", "Giấy phép Unsplash", 'https://unsplash.com/photos/a-person-under-water-with-a-lot-of-fish-vHwXbVAGfRU', 'nt-dao'),
    ('Rạn san hô nhiều màu', "Unsplash", "Giấy phép Unsplash", 'https://unsplash.com/photos/an-underwater-view-of-a-colorful-coral-reef-HYHYGLs-Rp8', 'nt-sanho'),
    ('Tháp Bà Ponagar', "Unsplash", "Giấy phép Unsplash", 'https://unsplash.com/photos/brown-concrete-building-under-blue-sky-during-daytime-8QzLXq2R6a0', 'nt-thap'),
    ('Tắm bùn khoáng', "Unsplash", "Giấy phép Unsplash", 'https://unsplash.com/photos/woman-covered-in-mud-with-arms-raised-2bm_ZcaGw9c', 'nt-bun'),
]

# Ảnh cho từng địa điểm trong mục "Địa điểm" (theo đúng thứ tự "see"; None = không có ảnh)
PLACE_IMG = {
    "da-lat": [None, "dl-che", None, "dl-dau", "dl-ga"],
    "phu-quoc": ["pq-sao", "pq-cap", "pq-lan", "pq-cho", "pq-hh"],
    "ha-long": ["hl-tau", "hl-kayak", None, "hl-titop", "hl-cap"],
    "sa-pa": ["sp-fan", "sp-ban", "sp-ruong", None, "sp-deo"],
    "da-nang-hoi-an": ["dn-bien", "dn-cau", "dn-pho", "dn-dua", "dn-nhs"],
    "nha-trang": ["nt-dao", "nt-sanho", "nt-thap", "nt-bun", None],
    "ta-xua": ["tx-doi", None, None, None, "tx-thao", "tx-may"],
}

# Phần mở rộng cho bài cẩm nang (theo dàn bài các web top Google):
# move = đi lại tại chỗ, cost = các khoản chi chính, plan = lịch trình gợi ý, tips = mẹo
EXTRA = {
    "da-lat": {
        "move": "Trung tâm Đà Lạt nhỏ, đi bộ quanh hồ Xuân Hương và chợ được. Đi xa hơn như Cầu Đất, Datanla thì thuê xe máy hoặc gọi xe công nghệ. Đường đèo dốc, người chưa quen nên đi ô tô.",
        "cost": ["Vé xe hoặc vé máy bay: khoản lớn nhất, đặt sớm 3–4 tuần thường rẻ hơn", "Khách sạn, homestay: rẻ hơn vào ngày thường và mùa mưa", "Ăn uống: món địa phương ở chợ và quán nhỏ rất dễ chịu", "Vé tham quan: thác, vườn hoa, khu du lịch thu vé riêng từng nơi"],
        "plan": [("Ngày 1", "Tới Đà Lạt, nhận phòng. Chiều dạo hồ Xuân Hương, tối ăn bánh tráng nướng ở chợ đêm."), ("Ngày 2", "Sáng sớm đi đồi chè Cầu Đất ngắm bình minh, chiều thác Datanla và vườn dâu."), ("Ngày 3", "Ga Đà Lạt, mua đặc sản ở chợ, trả phòng.")],
        "tips": ["Tránh cuối tuần và lễ Tết nếu muốn phòng rẻ và ít đông.", "Luôn mang áo mưa mỏng vì mưa chiều đến nhanh.", "Đặt phòng có lò sưởi hoặc chăn dày khi đi mùa lạnh.", "Hỏi giá trước khi ăn ở khu chợ đêm."]},
    "phu-quoc": {
        "move": "Phú Quốc rộng, các bãi biển cách xa nhau. Thuê xe máy là tiện nhất cho người quen lái; gia đình có trẻ nhỏ nên gọi xe công nghệ hoặc thuê xe có tài xế theo ngày.",
        "cost": ["Vé máy bay: thay đổi nhiều theo mùa, mùa khô và dịp lễ đắt hơn", "Resort, khách sạn: ở Dương Đông thường rẻ hơn khu phía Nam", "Tour đảo và cáp treo: nên đặt trước online để có giá tốt", "Ăn hải sản: hỏi giá theo ký trước khi chọn"],
        "plan": [("Ngày 1", "Bay tới đảo, nhận phòng, chiều tắm biển, tối chợ đêm Phú Quốc."), ("Ngày 2", "Tour tàu lặn ngắm san hô các đảo phía Nam, chiều cáp treo Hòn Thơm."), ("Ngày 3", "Sáng bãi Sao, chiều ngắm hoàng hôn ở bờ Tây."), ("Ngày 4", "Mua đặc sản, trả phòng, ra sân bay.")],
        "tips": ["Mùa mưa nên hỏi kỹ lịch tàu vì có ngày tàu không chạy.", "Mang kem chống nắng chống nước và nón rộng vành.", "Đặt tour đảo có đón trả tại khách sạn để đỡ tự lái xa.", "Giữ giấy tờ trong túi chống nước khi đi tàu."]},
    "ha-long": {
        "move": "Ở Bãi Cháy có thể đi bộ, xe điện hoặc taxi. Ra vịnh bắt buộc đi tàu từ cảng; nếu đi du thuyền ngủ đêm, nhiều hãng có xe đón từ Hà Nội.",
        "cost": ["Du thuyền ngủ đêm: khoản lớn nhất, giá theo hạng tàu và loại phòng", "Xe từ Hà Nội: limousine đắt hơn xe khách nhưng đón tận nơi", "Vé tham quan vịnh và hang: thường đã gồm trong giá tàu, nên hỏi lại", "Ăn hải sản ở Bãi Cháy: hỏi giá trước"],
        "plan": [("Ngày 1", "Đi từ Hà Nội, lên du thuyền buổi trưa, chiều chèo kayak, tắm biển đảo Ti Tốp, tối câu mực."), ("Ngày 2", "Bình minh trên boong, thăm hang Sửng Sốt, trả phòng, chiều đi cáp treo Nữ Hoàng hoặc về Hà Nội.")],
        "tips": ["Chọn du thuyền có nhiều đánh giá kèm ảnh thật gần đây.", "Mang thuốc chống say sóng nếu dễ say.", "Mùa đông nên mang áo khoác gió vì trên boong lạnh.", "Hỏi rõ đồ uống trên tàu có tính phí riêng không."]},
    "sa-pa": {
        "move": "Trung tâm thị xã đi bộ được. Vào các bản Cát Cát, Lao Chải, Tả Van nên thuê xe máy có người chở hoặc taxi vì đường dốc.",
        "cost": ["Xe từ Hà Nội: xe giường nằm rẻ, limousine thoải mái hơn", "Khách sạn trung tâm và homestay bản: giá đa dạng", "Vé cáp treo Fansipan: là khoản tham quan đắt nhất", "Ăn uống: thắng cố, đồ nướng giá vừa phải"],
        "plan": [("Ngày 1", "Tới Sa Pa, nhận phòng, chiều đi bộ xuống bản Cát Cát."), ("Ngày 2", "Sáng cáp treo Fansipan, chiều dạo nhà thờ Đá, tối chợ đêm."), ("Ngày 3", "Đi Lao Chải – Tả Van ngắm ruộng bậc thang, chiều về Hà Nội.")],
        "tips": ["Đi Fansipan buổi sáng sớm để tránh mây che.", "Mang giày đế bám vì đường bản làng trơn khi mưa.", "Mùa đông mang đủ áo ấm, găng tay.", "Mua đồ thổ cẩm nên mặc cả nhẹ nhàng."]},
    "da-nang-hoi-an": {
        "move": "Đà Nẵng có xe công nghệ, taxi phổ biến. Đi Hội An mất khoảng 45 phút bằng ô tô. Trong phố cổ Hội An chủ yếu đi bộ hoặc đạp xe.",
        "cost": ["Vé máy bay tới Đà Nẵng: đặt sớm để có giá tốt", "Khách sạn ven biển Đà Nẵng và gần phố cổ Hội An", "Vé Bà Nà Hills: khoản tham quan đắt nhất chuyến", "Vé tham quan phố cổ Hội An và thuyền thúng rừng dừa"],
        "plan": [("Ngày 1", "Tới Đà Nẵng, tắm biển Mỹ Khê, tối xem cầu Rồng."), ("Ngày 2", "Cả ngày Bà Nà Hills."), ("Ngày 3", "Sáng Ngũ Hành Sơn, chiều đi Hội An, rừng dừa Bảy Mẫu, tối phố cổ thả đèn hoa đăng."), ("Ngày 4", "Sáng dạo Hội An, ăn cao lầu, về Đà Nẵng ra sân bay.")],
        "tips": ["Đi Bà Nà ngày thường để bớt đông.", "Phố cổ Hội An đẹp nhất sau 18 giờ khi lên đèn.", "Tháng 10–11 theo dõi tin bão trước khi đặt.", "Mang nón và kem chống nắng vì miền Trung nắng gắt."]},
    "nha-trang": {
        "move": "Đường Trần Phú ven biển đi bộ được. Đi các điểm xa như tháp Bà, khu tắm bùn thì gọi xe công nghệ. Ra đảo đi tàu từ cảng.",
        "cost": ["Vé máy bay, tàu hỏa hoặc xe giường nằm", "Khách sạn đường Trần Phú: view biển đắt hơn", "Tour 4 đảo và vé VinWonders", "Ăn hải sản và bún chả cá"],
        "plan": [("Ngày 1", "Tới Nha Trang, tắm biển, tối dạo chợ đêm."), ("Ngày 2", "Tour 4 đảo lặn ngắm san hô."), ("Ngày 3", "Sáng tháp Bà Ponagar, tắm bùn khoáng, chiều về.")],
        "tips": ["Đi tour đảo vào mùa biển êm từ tháng 1 đến tháng 8.", "Sân bay Cam Ranh khá xa, đặt xe đón trước.", "Mang kính bơi riêng để lặn ngắm san hô.", "Hỏi giá hải sản trước khi gọi món."]},
    "ta-xua": {
        "move": "Ở Tà Xùa có thể thuê xe máy để đi các điểm. Đường hẹp, dốc, nhiều cua và có đoạn sát vực, nên người chưa vững tay lái hãy thuê xe ôm người địa phương và hỏi giá trước.",
        "cost": ["Xe từ Hà Nội: limousine chạy đêm hoặc xe khách, đi về trong 2 ngày", "Homestay, nhà nghỉ: giá mềm, dịp lễ tăng và dễ hết phòng", "Thuê xe máy hoặc xe ôm đi các điểm săn mây", "Ăn uống và đồ uống ở quán cà phê ngắm mây"],
        "plan": [("Ngày 1", "Đi xe đêm từ Hà Nội, sáng sớm tới Tà Xùa, nghỉ ngơi. Chiều đi đồi chè, mỏm cá heo, cây cô đơn và ngắm hoàng hôn."), ("Ngày 2", "Dậy từ 5 giờ đi sống lưng khủng long săn mây, ăn sáng, ghé thảo nguyên rồi trả phòng, về Hà Nội.")],
        "tips": ["Xem dự báo thời tiết: đêm lạnh, ngày nắng thì dễ có mây.", "Không nên lên Tà Xùa vào ban đêm khi tự lái.", "Đi theo nhóm nhỏ, mang áo ấm và áo mưa.", "Tôn trọng phong tục người Mông, xin phép trước khi chụp ảnh người dân."]},
}


# Bài đăng mạng xã hội nhúng bằng công cụ nhúng chính thức (không tải ảnh về).
# Mỗi mục: (nền tảng, link bài gốc, tên chủ bài). Nền tảng: "tiktok", "instagram", "facebook".
# Thêm bài: dán link bài công khai vào đúng điểm đến. Chủ bài cho phép dùng ảnh gốc thì chuyển ảnh sang PLACE_IMG/CREDITS.
EMBEDS = {
    "ta-xua": [
        ("tiktok", "https://www.tiktok.com/@flycam.taxua/video/7687467566096289045", "flycam.taxua"),
        ("tiktok", "https://www.tiktok.com/@hieudulichvietnam/video/7715276162854866183", "hieudulichvietnam"),
        ("tiktok", "https://www.tiktok.com/@homesworldtaxua/video/7712048362802957586", "homesworldtaxua"),
    ],
    "da-lat": [
        ("tiktok", "https://www.tiktok.com/@vitamin.dalatt/video/7716833509914037525", "vitamin.dalatt"),
        ("tiktok", "https://www.tiktok.com/@la.nhi.ne_._/video/7716793372387675412", "la.nhi.ne_._"),
        ("tiktok", "https://www.tiktok.com/@anduybaygio/video/7630858763762666770", "anduybaygio"),
    ],
}
