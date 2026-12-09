# Dữ liệu website. Sửa ở đây rồi chạy: python3 src/build.py
# Giá, công ty lữ hành, số điện thoại hiện là THÔNG TIN MẪU.

SITE = {
    "name": "Tour Nhà Mình",
    "base": "https://anle281220-collab.github.io/tour-nha-minh",  # đổi khi có tên miền riêng
    "path": "/tour-nha-minh",  # đổi thành "" khi có tên miền riêng
    "phone": "0900000000",
    "phone_show": "0900 000 000",
    "zalo": "https://zalo.me/0900000000",
    "facebook": "facebook.com/tournhaminh",
    "partner": "Công ty TNHH Lữ hành Mẫu",
    "license": "00-000/GP",
    "tax": "0000000000",
    "address": "123 Đường Mẫu, Quận Mẫu",
}

# Điểm đến: mỗi điểm có một trang /du-lich-<slug>/
DEST = [
    {"slug": "da-lat", "name": "Đà Lạt", "img": "da-lat",
     "desc": "Tour du lịch Đà Lạt trọn gói cho gia đình: hồ Xuân Hương, đồi chè Cầu Đất, vườn dâu, thác Datanla. Khởi hành TP.HCM, tư vấn miễn phí qua Zalo.",
     "intro": ["Đà Lạt nằm trên cao nguyên Lâm Viên, cao khoảng 1.500 m so với mực nước biển, nên khí hậu mát quanh năm. Thành phố có hồ Xuân Hương ở trung tâm, rừng thông, đồi chè và nhiều vườn hoa, vườn dâu cho trẻ em tự tay hái.",
               "Đà Lạt hợp với gia đình có con nhỏ vì đường đi không quá xa từ TP.HCM, nhiều điểm chơi ngoài trời và nhịp sống chậm."],
     "faq": [("Đi Đà Lạt mùa nào đẹp?", "Từ tháng 12 đến tháng 3 trời khô, se lạnh và nhiều hoa. Tháng 5 đến tháng 10 là mùa mưa, thường mưa chiều."),
             ("Đi Đà Lạt với trẻ nhỏ cần mang gì?", "Áo ấm vì đêm lạnh, kem chống muỗi, thuốc say xe cho chặng đèo và một bộ quần áo dự phòng.")]},
    {"slug": "phu-quoc", "name": "Phú Quốc", "img": "phu-quoc",
     "desc": "Tour du lịch Phú Quốc trọn gói 4 ngày 3 đêm: resort gần biển, lặn ngắm san hô 3 đảo, ngắm hoàng hôn. Bay từ TP.HCM, giá tốt cho gia đình.",
     "intro": ["Phú Quốc là đảo lớn nhất Việt Nam, nổi tiếng với bãi Sao cát trắng, nước biển trong và các đảo nhỏ phía Nam để lặn ngắm san hô.",
               "Tour Phú Quốc hợp với gia đình muốn nghỉ dưỡng: lịch trình nhẹ, có ngày tự do tắm biển và nghỉ ở resort."],
     "faq": [("Phú Quốc đẹp nhất vào tháng mấy?", "Mùa khô từ tháng 11 đến tháng 4 biển êm, trời nắng, hợp tắm biển và đi tàu ra đảo."),
             ("Trẻ em có đi tàu lặn san hô được không?", "Được, tàu có áo phao cho trẻ. Bé nhỏ có thể ngắm san hô bằng kính ở chỗ nước nông cùng bố mẹ.")]},
    {"slug": "ha-long", "name": "Hạ Long", "img": "ha-long",
     "desc": "Tour du lịch Hạ Long ngủ đêm trên du thuyền 2 ngày 1 đêm: chèo kayak, câu mực đêm, thăm hang Sửng Sốt. Đón khách tại Hà Nội bằng xe limousine.",
     "intro": ["Vịnh Hạ Long ở Quảng Ninh là Di sản thiên nhiên thế giới được UNESCO công nhận, với gần 2.000 hòn đảo đá vôi lớn nhỏ.",
               "Ngủ một đêm trên du thuyền là cách trọn vẹn nhất để ngắm vịnh lúc hoàng hôn và sáng sớm, lại không phải di chuyển nhiều."],
     "faq": [("Đi Hạ Long mùa nào đẹp?", "Từ tháng 4 đến tháng 10 trời nắng, hợp tắm biển và chèo kayak. Mùa đông mát hơn nhưng có thể có sương mù."),
             ("Trẻ em ngủ trên du thuyền có an toàn không?", "Du thuyền có lan can, áo phao và nhân viên trực đêm. Nên chọn phòng có cửa sổ thay vì ban công nếu bé còn nhỏ.")]},
    {"slug": "sa-pa", "name": "Sa Pa", "img": "sa-pa",
     "desc": "Tour du lịch Sa Pa 3 ngày 2 đêm từ Hà Nội: bản Cát Cát, cáp treo Fansipan, ruộng bậc thang Lao Chải. Xe giường nằm, giá trọn gói.",
     "intro": ["Sa Pa thuộc Lào Cai, nổi tiếng với ruộng bậc thang, các bản làng của người H'Mông, Dao và đỉnh Fansipan cao 3.143 m.",
               "Từ Hà Nội đi Sa Pa bằng cao tốc mất khoảng 5–6 tiếng, đủ gần cho một chuyến 3 ngày 2 đêm."],
     "faq": [("Ruộng bậc thang Sa Pa đẹp nhất khi nào?", "Tháng 5–6 là mùa nước đổ, tháng 9 là mùa lúa chín vàng."),
             ("Lên Fansipan có cần leo bộ không?", "Không, có cáp treo lên gần đỉnh, chỉ còn đoạn bậc thang ngắn.")]},
    {"slug": "da-nang-hoi-an", "name": "Đà Nẵng – Hội An", "img": "hoi-an",
     "desc": "Tour du lịch Đà Nẵng – Hội An 4 ngày 3 đêm: biển Mỹ Khê, Bà Nà Hills, rừng dừa Bảy Mẫu, phố cổ Hội An về đêm. Bay từ Hà Nội hoặc TP.HCM.",
     "intro": ["Đà Nẵng có biển Mỹ Khê dài, Bà Nà Hills và cầu Rồng. Cách đó khoảng 30 km là phố cổ Hội An, Di sản văn hóa thế giới, đẹp nhất khi lên đèn lồng buổi tối.",
               "Gộp hai nơi trong một chuyến giúp cả nhà vừa tắm biển vừa dạo phố cổ mà không phải đổi chuyến bay."],
     "faq": [("Đi Đà Nẵng – Hội An mùa nào đẹp?", "Từ tháng 2 đến tháng 8 ít mưa, nắng đẹp. Tháng 10–11 là mùa mưa bão miền Trung."),
             ("Phố cổ Hội An có thu vé không?", "Có vé tham quan phố cổ. Trong tour, vé các điểm ghi trong lịch trình đã gồm trong giá.")]},
    {"slug": "nha-trang", "name": "Nha Trang", "img": "nha-trang",
     "desc": "Tour du lịch Nha Trang 3 ngày 2 đêm: tàu đi 4 đảo lặn ngắm san hô, tháp Bà Ponagar, tắm bùn khoáng. Khởi hành TP.HCM, xe giường nằm.",
     "intro": ["Nha Trang ở Khánh Hòa có vịnh biển đẹp, bãi tắm ngay trung tâm thành phố và nhiều đảo nhỏ để đi tàu, lặn ngắm san hô.",
               "Đây là điểm biển gần TP.HCM, hợp cho chuyến cuối tuần dài của gia đình."],
     "faq": [("Nha Trang mùa nào biển đẹp?", "Từ tháng 1 đến tháng 8 biển êm, nắng nhiều. Tháng 10–12 có mưa và gió mùa."),
             ("Tour 4 đảo có hợp với trẻ nhỏ không?", "Hợp, lịch trình có tắm biển ở bãi nông. Nên mang kem chống nắng và nón cho bé.")]},
]

T_INC = ["Xe hoặc vé máy bay khứ hồi theo chương trình", "Khách sạn tiêu chuẩn 3 sao, 2 người/phòng", "Các bữa ăn ghi trong lịch trình",
         "Vé tham quan các điểm ghi trong lịch trình", "Hướng dẫn viên suốt tuyến", "Bảo hiểm du lịch theo quy định"]
T_EXC = ["Thuế VAT (nếu cần xuất hóa đơn)", "Phụ thu phòng đơn", "Chi phí cá nhân, đồ uống ngoài bữa chính",
         "Tiền tip hướng dẫn viên, tài xế", "Vé các trò chơi tự chọn"]
T_CAN = ["Hủy trước 15 ngày: phí 10% giá tour", "Hủy từ 7 đến 14 ngày: phí 30% giá tour", "Hủy từ 3 đến 6 ngày: phí 50% giá tour",
         "Hủy trong vòng 2 ngày hoặc không đến: phí 100% giá tour", "Vé máy bay đã xuất: theo điều kiện của hãng bay"]

TOURS = [
    {"slug": "tour-da-lat-3-ngay-2-dem", "dest": "da-lat", "name": "Tour Đà Lạt 3 ngày 2 đêm cho cả nhà", "days": "3 ngày 2 đêm", "from": "TP.HCM", "price": 2690000, "kid": "75%", "go": "Xe giường nằm",
     "it": [("Ngày 1", "Đón khách, đi xe tới Đà Lạt, nhận phòng. Chiều dạo hồ Xuân Hương, tối chợ đêm."),
            ("Ngày 2", "Đồi chè Cầu Đất, vườn dâu cho bé tự hái, thác Datanla đi máng trượt."),
            ("Ngày 3", "Ga xe lửa cổ, mua đặc sản, trả phòng, về lại điểm đón.")]},
    {"slug": "tour-phu-quoc-4-ngay-3-dem", "dest": "phu-quoc", "name": "Tour Phú Quốc 4 ngày 3 đêm nghỉ dưỡng biển", "days": "4 ngày 3 đêm", "from": "TP.HCM", "price": 4990000, "kid": "80%", "go": "Máy bay",
     "it": [("Ngày 1", "Bay tới Phú Quốc, nhận phòng resort gần biển, tự do tắm biển."),
            ("Ngày 2", "Tàu đi câu cá, lặn ngắm san hô 3 đảo phía Nam, ăn trưa trên tàu."),
            ("Ngày 3", "Tự do nghỉ ngơi hoặc vui chơi công viên (vé tự túc). Tối ngắm hoàng hôn."),
            ("Ngày 4", "Chợ đặc sản, trả phòng, bay về.")]},
    {"slug": "tour-ha-long-2-ngay-1-dem-du-thuyen", "dest": "ha-long", "name": "Tour Hạ Long 2 ngày 1 đêm ngủ du thuyền", "days": "2 ngày 1 đêm", "from": "Hà Nội", "price": 3290000, "kid": "70%", "go": "Xe limousine",
     "it": [("Ngày 1", "Đón khách tại Hà Nội, tới Hạ Long, lên du thuyền, ăn trưa. Chiều chèo kayak, tắm biển, tối câu mực."),
            ("Ngày 2", "Tập thể dục trên boong, thăm hang Sửng Sốt, ăn trưa, về Hà Nội.")]},
    {"slug": "tour-sa-pa-3-ngay-2-dem", "dest": "sa-pa", "name": "Tour Sa Pa 3 ngày 2 đêm ruộng bậc thang", "days": "3 ngày 2 đêm", "from": "Hà Nội", "price": 2890000, "kid": "75%", "go": "Xe giường nằm",
     "it": [("Ngày 1", "Xe tới Sa Pa, nhận phòng, chiều đi bản Cát Cát nhẹ nhàng."),
            ("Ngày 2", "Lên Fansipan bằng cáp treo (vé tự chọn), chiều nhà thờ Đá, chợ Sa Pa."),
            ("Ngày 3", "Ngắm ruộng bậc thang Lao Chải, ăn trưa, về Hà Nội.")]},
    {"slug": "tour-da-nang-hoi-an-4-ngay-3-dem", "dest": "da-nang-hoi-an", "name": "Tour Đà Nẵng – Hội An 4 ngày 3 đêm", "days": "4 ngày 3 đêm", "from": "Hà Nội hoặc TP.HCM", "price": 4590000, "kid": "80%", "go": "Máy bay",
     "it": [("Ngày 1", "Bay tới Đà Nẵng, nhận phòng gần biển Mỹ Khê, tối xem cầu Rồng."),
            ("Ngày 2", "Bà Nà Hills cả ngày (vé cáp treo đã gồm)."),
            ("Ngày 3", "Rừng dừa Bảy Mẫu đi thuyền thúng, tối dạo phố cổ Hội An thả đèn hoa đăng."),
            ("Ngày 4", "Chùa Linh Ứng, mua đặc sản, bay về.")]},
    {"slug": "tour-nha-trang-3-ngay-2-dem", "dest": "nha-trang", "name": "Tour Nha Trang 3 ngày 2 đêm đi 4 đảo", "days": "3 ngày 2 đêm", "from": "TP.HCM", "price": 2990000, "kid": "75%", "go": "Xe giường nằm",
     "it": [("Ngày 1", "Xe tới Nha Trang, nhận phòng, chiều tắm biển, tối chợ đêm."),
            ("Ngày 2", "Tàu đi 4 đảo: lặn ngắm san hô, tắm biển, tiệc nổi trên biển."),
            ("Ngày 3", "Tháp Bà Ponagar, tắm bùn khoáng (tự chọn), về lại điểm đón.")]},
]

POSTS = [
    {"slug": "du-lich-voi-con-nho-can-mang-gi", "tag": "Gia đình", "dest": None, "date": "2026-12-09",
     "t": "Đi du lịch với con nhỏ cần mang gì?", "desc": "Danh sách đồ cần mang khi đi du lịch cùng trẻ nhỏ: thuốc, đồ ăn vặt, quần áo dự phòng và mẹo chọn tour nhẹ nhàng cho bé.",
     "b": ["Mang đủ thuốc hạ sốt, men tiêu hóa, kem chống muỗi và kem chống nắng cho bé.",
           "Chuẩn bị đồ ăn vặt quen thuộc cho những đoạn xe dài, thêm một bộ quần áo dự phòng trong túi xách tay.",
           "Chọn tour có giờ nghỉ trưa và khách sạn gần điểm chơi để bé không quá mệt."]},
    {"slug": "doc-chuong-trinh-tour-truoc-khi-dat-coc", "tag": "Kinh nghiệm", "dest": None, "date": "2026-12-09",
     "t": "Đọc gì trong chương trình tour trước khi đặt cọc", "desc": "Những mục cần đọc kỹ trong chương trình tour: giá gồm và không gồm, chính sách hủy, giấy phép công ty lữ hành.",
     "b": ["Xem kỹ mục giá gồm và không gồm: VAT, phụ thu phòng đơn, vé trò chơi thường nằm ở phần không gồm.",
           "Hỏi rõ chính sách hủy và đổi ngày, nhất là vào mùa cao điểm.",
           "Kiểm tra tên công ty lữ hành và giấy phép, chuyển tiền vào tài khoản công ty, có hợp đồng."]},
    {"slug": "da-lat-mua-nao-dep-nhat", "tag": "Đà Lạt", "dest": "da-lat", "date": "2026-12-09",
     "t": "Đà Lạt mùa nào đẹp nhất?", "desc": "Đà Lạt đẹp nhất vào mùa nào, mùa mưa có nên đi không và cần chuẩn bị gì cho chuyến đi Đà Lạt cùng gia đình.",
     "b": ["Tháng 12 đến tháng 3 trời khô, se lạnh, nhiều hoa, hợp đi cùng gia đình.",
           "Tháng 5 đến tháng 10 là mùa mưa, mưa chiều nhiều nhưng giá phòng mềm hơn.",
           "Dù mùa nào, nên mang áo ấm vì đêm Đà Lạt lạnh."]},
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
