# -*- coding: utf-8 -*-
# Nội dung lấy từ tài liệu "THÂN GỬI QUÝ KHÁCH THÔNG TIN SẢN PHẨM QHUB HERBAL" (đã được chủ thương hiệu xác nhận).

SITE = {
    "domain": "https://qhubherbal.com",
    "brand": "QHUB HERBAL",
    "hotline": "0941 255 055",
    "hotline_raw": "0941255055",
    "zalo_url": "https://zalo.me/0941255055",
    "email": "qhubherbal@qhub.com.vn",
    "company": "CÔNG TY TNHH QHUB COMMERCE",
    "mst": "5400570349",
    # Thông tin đăng ký doanh nghiệp – bắt buộc công khai (Điều 4 NĐ 248/2026). Điền khi có số liệu trên GCN ĐKDN.
    "dkdn_date": "",        # ngày cấp lần đầu, ví dụ "15/03/2024"
    "dkdn_place": "Phòng Đăng ký kinh doanh – Sở Tài chính tỉnh Phú Thọ",       # ví dụ "Phòng Đăng ký kinh doanh – Sở Tài chính tỉnh Phú Thọ"
    "legal_rep": "Nguyễn Văn Quang",        # họ tên người đại diện theo pháp luật
    "legal_rep_title": "Giám đốc",
    "payment": "COD",       # thanh toán khi nhận hàng
    # Người tham vấn chuyên môn THẬT (dược sĩ/lương y/bác sĩ) – chỉ điền khi người đó đồng ý đứng tên. Để trống = không hiển thị.
    "reviewer": {"name": "", "title": "", "url": ""},
    "address": "Khu Vai, xã An Nghĩa, tỉnh Phú Thọ",
    "media": "https://qhubherbal-media.pages.dev",
    "media_img": "https://qhubherbal-img.pages.dev",
    "price_list": 140000,
    "price_sale": 105000,
    "promo": "Mua 2 tặng 1",
    "promo_long": "Mua 2 hộp bất kỳ, tặng thêm 1 hộp bạn tự chọn – mua 4 tặng 2, mua 6 tặng 3… Ưu đãi mua 2 tặng 1 chỉ áp dụng khi đặt hàng trực tiếp tại website qhubherbal.com (gian hàng Shopee, TikTok Shop áp dụng mua 3 tặng 1). Giá bán như nhau ở mọi kênh; ưu đãi website đã ở mức tối đa nên không áp dụng thêm mã giảm giá.",
    "video_youtube": "",
    "ship_free": True,            # Miễn phí giao hàng toàn quốc
    "ship_handling": (0, 1),      # ngày xử lý đơn
    "ship_transit": (1, 4),       # ngày vận chuyển  -> tổng 2–5 ngày
    "return_days": 7,             # đổi trả 7 ngày, kể cả không lỗi
    # Kênh chính thức: hiện ở footer + khai báo sameAs trong schema
    "social": {"youtube": "https://www.youtube.com/@QHUBHERBAL", "facebook": "https://www.facebook.com/qhubherbalofficial", "tiktok": "https://www.tiktok.com/@qhubherbal.com"},
    # Gian hàng sàn: hiện ở footer ("Mua trên sàn") + khai báo sameAs (05/12/2026 anh Quang yêu cầu gắn link)
    "marketplaces": {"shopee": "https://shopee.vn/qhubherbal", "tiktok_shop": "https://www.tiktok.com/@qhubherbal.com"},
    "promo_unit": 70000,
    "manufacturer": "Công ty CP Kinh doanh Thương mại và Sản xuất Anh Khôi",
    "manufacturer_addr": "Số nhà 45, thôn Diễn Thành, xã Hợp Tiến, tỉnh Thanh Hóa",
    "iso": "Nhà máy đạt chứng nhận ISO 22000:2018 (GL 0561/2025-FSMS · GLOBALCERT)",
    "disclaimer": "",  # 28/12/2026 anh Quang bỏ: trà là thực phẩm thường, không phải TPCN
}

# Giá ưu đãi 105.000đ/hộp – anh Quang chốt 01/01/2027, hạn đến hết 05/01/2027 (build tự ẩn dòng hạn sau ngày này; giá giữ nguyên đến khi anh quyết giá mới).
SALE = {"end": "2027-01-05"}

# Ưu đãi sốc cuối năm – anh Quang yêu cầu 15/12/2026. build.py tự bật trong [start, end] (giờ VN) và tự tắt sau đó.
# Trong đợt: đồng giá mọi vị `price`; mua 1 hộp tính phí giao `ship_fee`; từ `freeship_qty` hộp miễn phí giao;
# mua `buy` tặng `get` (cộng dồn: mua 6 tặng 2…). Giá gạch = giá bán thường SITE["price_sale"].
# 17/12/2026: anh Quang dừng sớm (bán không hiệu quả), quay về 140.000đ → 105.000đ, mua 2 tặng 1.
FLASH = {"start": "2026-12-15", "end": "2026-12-16", "name": "Ưu đãi sốc cuối năm",
         "price": 59000, "ship_fee": 30000, "freeship_qty": 2, "buy": 3, "get": 1}

WARN_PACK = ("Không sử dụng khi sản phẩm đã hết hạn hoặc bao bì có dấu hiệu hư hỏng, ẩm mốc. "
             "Không dùng cho người mẫn cảm với bất kỳ thành phần nào. Phụ nữ có thai, cho con bú, trẻ em "
             "và người đang dùng thuốc nên hỏi ý kiến bác sĩ trước khi dùng.")

PRODUCTS = [
  {
    "slug": "ca-gai-diep-ha-chau", "tint": "#e6f5dc", "benefits": ["Thanh nhiệt, mát gan", "Thanh lọc cơ thể", "Mát người, dễ chịu"], "pain_q": "Nóng trong người, mụn cứ lấm tấm mọc?", "pain_txt": "Trán, cằm lại lấm tấm mụn; miệng khô, người bứt rứt, nước tiểu vàng. Khi trong người tích nhiệt, làn da thường là nơi lên tiếng đầu tiên – dù bạn là con trai hay con gái.", "pain_tag": "Nóng trong · Nổi mụn · Cần thanh lọc", "cat": "Thanh lọc", "no": "01", "name": "Trà Cà Gai – Diệp Hạ Châu", "short": "Cà Gai – Diệp Hạ Châu",
    "color": "#1f6b3a", "organ": "Can (Gan) · Hành Mộc",
    "tagline": "Thanh lọc từ bên trong.",
    "intro": "Ăn cay, uống ít nước, thức khuya chạy deadline, vài cuộc vui cuối tuần – rồi một sáng soi gương thấy mụn lấm tấm, miệng khô đắng, người nóng ran. Người xưa gọi đó là nhiệt tích ở Can. Trà Cà Gai – Diệp Hạ Châu là một tách thanh mát mỗi ngày, để cơ thể – cả nam lẫn nữ – được thanh lọc nhẹ nhàng từ bên trong.",
    "keys": ["Cà gai leo 40%", "Diệp hạ châu 15%"],
    "when_see": "Nóng trong, nổi mụn, muốn thanh lọc cơ thể",
    "for_who": "Nam và nữ hay nóng trong, thức khuya, ăn cay nóng",
    "time": "Buổi sáng · sau bữa nhiều dầu mỡ, cay nóng",
    "flavor": "Vị đắng nhẹ, thanh, hậu ngọt dịu từ cỏ ngọt",
    "if_list": ["Hay nổi mụn vùng trán, cằm", "Nóng trong, miệng khô đắng", "Thức khuya, ăn cay nóng", "Muốn thanh lọc cơ thể nhẹ nhàng"],
    "dongy": [("Thanh nhiệt, thanh can", "Theo quan niệm phương Đông, giúp làm dịu phần nhiệt tích lại ở Can."),
              ("Thanh lọc, tiêu độc theo quan niệm phương Đông", "Cà gai leo, diệp hạ châu, xạ đen – bộ thảo mộc Việt quen dùng để thanh lọc cơ thể."),
              ("Mát người, nhẹ nhõm mỗi ngày", "Uống thay nước lọc, vị thanh, hậu ngọt – cho người hay nóng trong, thức khuya.")],
    "formula": "Cà gai leo 40% làm chủ, diệp hạ châu 15% hỗ trợ thanh can; xạ đen, an xoa, giảo cổ lam cùng thanh nhiệt, giải độc; cỏ ngọt điều hòa vị đắng cho trà dễ uống.",
    "ings": [
      ("ca-gai-leo", "Cà gai leo", "40%", "Quân", "Solanum procumbens", "Tính ấm, vị hơi the · vị chủ lực thanh lọc theo quan niệm phương Đông", "Vị thảo mộc Việt quen thuộc của người hay tiếp khách"),
      ("diep-ha-chau", "Diệp hạ châu", "15%", "Thần", "Phyllanthus amarus", "Tính mát, vị đắng · thanh can, tiêu độc", "Còn gọi là cây chó đẻ, có trong Dược điển Việt Nam; hoạt chất đặc trưng là phyllanthin"),
      ("xa-den", "Xạ đen", "", "Tá", "Celastrus hindsii", "Tính hàn, vị đắng · thanh nhiệt", "Vị thảo mộc quen của đồng bào Mường vùng Hòa Bình; lá giàu flavonoid"),
      ("an-xoa", "An xoa", "", "Tá", "Helicteres hirsuta", "Tính bình, vị đắng · thanh nhiệt", "Còn gọi là tổ kén cái, mọc nhiều ở vùng trung du và Tây Nguyên"),
      ("giao-co-lam", "Giảo cổ lam", "", "Tá", "Gynostemma pentaphyllum", "Tính hàn, vị đắng · hỗ trợ thanh lọc", "Được gọi là “cỏ trường thọ”; chứa gypenoside – saponin cùng họ với nhân sâm"),
      ("co-ngot", "Cỏ ngọt", "", "Sứ", "Stevia rebaudiana", "Tính bình, vị ngọt · điều vị", "Ngọt hơn đường nhiều lần mà hầu như không có năng lượng"),
    ],
    "habits": ["Uống đủ nước, ngủ trước 23 giờ", "Hạn chế rượu bia, đồ chiên rán", "Thêm rau xanh vào mỗi bữa"],
    "pair": ("la-oi-mix-la-sen", "sau bữa tiệc nhiều dầu mỡ"),
    "note": "Diệp hạ châu, giảo cổ lam có tính mát: người hay lạnh bụng nên dùng vừa phải.",
    "ingredients_text": "Cà gai leo 40%, xạ đen, diệp hạ châu 15%, an xoa, giảo cổ lam, cỏ ngọt.",
    "tcb": "35/ANH KHOI/2026", "gtin": "8936244311522",
    "usage_tip": "Một tách buổi sáng để khởi đầu nhẹ nhõm, hoặc sau những bữa tiệc thịnh soạn.",
  },
  {
    "slug": "nam-vuong", "tint": "#e3eefc", "benefits": ["Ôn bổ Thận khí", "Mạnh gân cốt, lưng gối", "Bồi bổ sức bền"], "pain_q": "Ngủ không sâu, sáng dậy rã rời, phong độ chẳng như xưa?", "pain_txt": "Đêm là lúc cơ thể người đàn ông tự “sạc” lại sức bền. Ngủ chập chờn lâu ngày, anh thấy mỏi lưng, nhanh mệt, tinh thần kém hăng hái – và chuyện vợ chồng cũng nhạt dần mà ngại nói ra.", "pain_tag": "Mỏi mệt · Ngủ không sâu · Phong độ", "cat": "Phái mạnh", "no": "02", "name": "Trà Nam Vương", "short": "Nam Vương",
    "color": "#1d3a8a", "organ": "Thận · Hành Thủy",
    "tagline": "Phong thái nuôi dưỡng từ bên trong.",
    "intro": "Người đàn ông của gia đình ít khi than mệt. Anh gánh công việc, gánh gia đình, gánh cả những cuộc xã giao kéo dài – còn cơ thể lặng lẽ nhắc bằng những đêm ngủ không sâu, đôi gối mỏi, buổi sáng dậy vẫn rã rời và phong độ không còn như trước. Theo quan niệm phương Đông, đó là lúc phần gốc – Thận khí – cần được bồi bổ. Trà Nam Vương gửi gắm bảy vị thảo mộc núi rừng, để anh vững vàng từ bên trong.",
    "keys": ["Ba kích", "Nhục thung dung", "Nấm ngọc cẩu"],
    "when_see": "Nhanh mệt, mỏi lưng gối, phong độ giảm",
    "for_who": "Nam giới từ 35 tuổi",
    "time": "Sáng · đầu giờ chiều",
    "flavor": "Vị ngọt ấm, hơi chát nhẹ của rễ củ núi rừng",
    "if_list": ["Sáng dậy vẫn mỏi, nặng người", "Ngồi lâu là đau mỏi lưng", "Nhanh mệt, thiếu sức bền", "Phong độ không còn như trước"],
    "dongy": [("Ôn bổ Thận khí", "Ba kích, nhục thung dung, nấm ngọc cẩu – bộ ba vị bổ quen thuộc của người xưa phương Đông."),
              ("Mạnh gân cốt, lưng gối vững vàng", "Ba kích, mú từn – những vị núi rừng quen dùng để bồi bổ sức lực."),
              ("Cân bằng, không gây nóng", "Kim tiền thảo, dứa dại thanh lợi, hòa lại tính ấm của nhóm vị bổ.")],
    "formula": "Nhóm ôn bổ (ba kích, nhục thung dung, nấm ngọc cẩu, mú từn) nuôi phần gốc; nhóm thanh lợi (kim tiền thảo, dứa dại) hòa lại tính ấm; cỏ ngọt điều vị – bổ mà không nóng.",
    "ings": [
      ("nhuc-thung-dung", "Nhục thung dung", "", "Quân", "", "Tính hơi ấm, vị ngọt mặn · ôn bổ thận, dưỡng huyết", "Được mệnh danh “nhân sâm sa mạc”"),
      ("ba-kich", "Ba kích", "", "Quân", "", "Tính hơi ấm, vị cay ngọt · bổ thận, mạnh gân cốt", "Rễ củ có lõi tím đặc trưng – vị thảo mộc quý của núi rừng"),
      ("mu-tun", "Mú từn", "", "Thần", "", "Tính bình · dân gian dùng rễ để bồi bổ sức lực", "Dược liệu của đồng bào vùng núi miền Tây xứ Nghệ và Tây Bắc"),
      ("nam-ngoc-cau", "Nấm ngọc cẩu", "", "Thần", "", "Tính ấm, vị ngọt chát · bổ thận, bổ huyết", "Vị thảo mộc người Dao quen dùng để bồi bổ cơ thể"),
      ("kim-tien-thao", "Kim tiền thảo", "", "Tá", "", "Tính mát, vị ngọt · thanh nhiệt, hòa lại tính ấm", "Lá tròn như đồng xu nên có tên “kim tiền”; giàu flavonoid"),
      ("dua-dai", "Dứa dại", "", "Tá", "", "Tính mát, vị ngọt · thanh lợi", "Mọc ven biển, ven sông khắp Việt Nam"),
      ("co-ngot", "Cỏ ngọt", "", "Sứ", "", "Tính bình, vị ngọt · điều vị", "Ngọt hơn đường nhiều lần mà hầu như không có năng lượng"),
    ],
    "habits": ["Đứng dậy vận động sau mỗi giờ ngồi", "Giữ ấm thắt lưng và bàn chân", "Ngủ đủ giấc, hạn chế rượu bia, thuốc lá"],
    "pair": ("ca-gai-diep-ha-chau", "những ngày xã giao nhiều"),
    "note": "QHUB khuyên: không dùng cho trẻ em, phụ nữ có thai hoặc cho con bú. Người có bệnh thận, bệnh mạn tính, đang dùng thuốc: hỏi ý kiến bác sĩ.",
    "ingredients_text": "Kim tiền thảo, dứa dại, mú từn, nhục thung dung, ba kích, nấm ngọc cẩu, cỏ ngọt.",
    "tcb": "24/ANH KHOI/2026", "gtin": "8936244311553",
    "usage_tip": "Khi cần thêm năng lượng cho ngày làm việc; hạn chế uống sát giờ ngủ để giấc ngủ không bị gián đoạn.",
  },
  {
    "slug": "xau-ho-tim-tam-sen", "tint": "#efe6fb", "benefits": ["Dưỡng tâm, an thần", "Dễ vào giấc tự nhiên", "Không caffeine"], "pain_q": "Đêm trằn trọc, sáng dậy da xỉn, đầu óc mụ mị?", "pain_txt": "Giấc ngủ là lúc cơ thể tự làm mới: da phục hồi, trí nhớ được sắp xếp, tâm trạng được cân bằng. Mất ngủ vài đêm thì mệt – mất ngủ kéo dài thì cáu gắt, kém tập trung, nhan sắc và sức khỏe cũng đi xuống.", "pain_tag": "Khó ngủ · Ngủ chập chờn · Hay lo nghĩ", "cat": "Giấc ngủ", "no": "03", "name": "Trà Xấu Hổ Tím – Tâm Sen", "short": "Xấu Hổ Tím – Tâm Sen",
    "color": "#5b2b8c", "organ": "Tâm · Hành Hỏa",
    "tagline": "Để mỗi giấc ngủ là một lần tái tạo.",
    "intro": "Có những đêm cơ thể đã nằm xuống mà tâm trí vẫn chưa chịu nghỉ. Ta trằn trọc, đếm từng giờ, rồi thức dậy còn mệt hơn lúc đi ngủ. Mà giấc ngủ đâu chỉ để nghỉ: đó là lúc da tái tạo, trí nhớ được sắp xếp, cảm xúc được cân bằng lại. Trà Xấu Hổ Tím – Tâm Sen là nghi thức dịu dàng cuối ngày QHUB dành cho bạn: một tách trà ấm để tâm lắng xuống, để giấc ngủ tìm về thật tự nhiên.",
    "keys": ["Xấu hổ tím 30%", "Tâm sen 10%"],
    "when_see": "Khó vào giấc, ngủ chập chờn, hay tỉnh giữa đêm",
    "for_who": "Người hay lo nghĩ, làm việc trí óc",
    "time": "Tối · trước giờ ngủ 30–60 phút",
    "flavor": "Hương hoa cúc thanh nhẹ, vị đắng dịu của tâm sen, hậu ngọt tự nhiên",
    "if_list": ["Trằn trọc mãi mới ngủ", "Hay tỉnh giấc giữa đêm", "Sáng dậy mệt, da xỉn màu", "Dễ cáu, kém tập trung"],
    "dongy": [("Dưỡng tâm, an thần", "Xấu hổ tím, lạc tiên – hai vị thảo mộc phương Đông quen dùng để trấn tĩnh."),
              ("Thanh tâm hỏa, bớt bứt rứt", "Tâm sen giúp “giao thông tâm thận”, để thần được yên."),
              ("Thư thái để giấc ngủ đến tự nhiên", "Một nghi thức nhẹ nhàng cuối ngày, không caffeine.")],
    "formula": "Xấu hổ tím 30% làm chủ an thần; tâm sen 10% và lạc tiên thanh tâm, định chí; đinh lăng bồi bổ, hoa cúc vàng thanh nhiệt, bình can; cỏ ngọt điều vị.",
    "ings": [
      ("xau-ho-tim", "Xấu hổ tím", "30%", "Quân", "Mimosa pudica", "Tính hơi hàn · lá được người xưa dùng để an thần", "Lá khép lại khi chạm vào – loài cây “e thẹn” quen thuộc"),
      ("tam-sen", "Tâm sen", "10%", "Thần", "Nelumbo nucifera (embryo)", "Tính hàn, vị đắng · thanh tâm, an thần", "Mầm xanh giữa hạt sen; chứa các alkaloid tự nhiên như neferine"),
      ("lac-tien", "Lạc tiên", "", "Thần", "Passiflora foetida", "Tính mát, vị ngọt hơi đắng · an thần, thanh nhiệt", "Dân gian quen hãm lạc tiên uống buổi tối cho dễ ngủ"),
      ("dinh-lang", "Đinh lăng", "", "Tá", "Polyscias fruticosa", "Tính bình, vị ngọt · bồi bổ khí huyết", "Được ví là “nhân sâm của người nghèo”; giàu saponin"),
      ("hoa-cuc-vang", "Hoa cúc vàng", "", "Tá", "Chrysanthemum indicum", "Vị đắng cay · thanh nhiệt, nhẹ đầu, sáng mắt", "Hương thơm thanh mát; giàu flavonoid luteolin, apigenin"),
      ("co-ngot", "Cỏ ngọt", "", "Sứ", "Stevia rebaudiana", "Tính bình, vị ngọt · điều vị", "Ngọt hơn đường nhiều lần mà hầu như không có năng lượng"),
    ],
    "habits": ["Đi ngủ, thức dậy cùng giờ", "Tắt màn hình 60 phút trước khi ngủ", "Không dùng cà phê, trà đặc sau 14 giờ"],
    "pair": ("duong-tam-an", "ban ngày nhiều căng thẳng"),
    "note": "Người dị ứng họ Cúc, người đang dùng thuốc ngủ hoặc thuốc an thần: hỏi ý kiến bác sĩ trước khi dùng.",
    "ingredients_text": "Xấu hổ tím 30%, tâm sen 10%, đinh lăng, lạc tiên, hoa cúc vàng, cỏ ngọt.",
    "tcb": "28/ANH KHOI/2026", "gtin": "8936244311539",
    "usage_tip": "Tắt bớt đèn và màn hình, pha một tách trà ấm, để cơ thể chuyển dần sang nhịp nghỉ.",
  },
  {
    "slug": "ngay-dau-ve", "tint": "#fde4ea", "benefits": ["Làm ấm bụng dưới", "Hoạt huyết, dưỡng huyết", "Ấm áp những ngày ấy"], "pain_q": "Thương em, thương đến mềm lòng.", "pain_txt": "Những ngày ấy em vẫn đi làm, vẫn lo cơm nước, vẫn cười – chỉ có tay chân lạnh và chiếc bụng âm ỉ là biết em mệt. Một tách trà gừng, ngải cứu ấm nóng thay lời: “để anh ôm hết nhọc nhằn thay em”.", "pain_tag": "Những ngày ấy · Lạnh bụng · Cần được thương", "cat": "Phái đẹp", "no": "04", "name": "Trà Ngày Dâu Về", "short": "Ngày Dâu Về",
    "color": "#a3122a", "organ": "Khí – Huyết",
    "tagline": "Thương em, thương đến mềm lòng.",
    "intro": "Thương em, thương đến mềm lòng – chỉ mong ôm hết nhọc nhằn thay em. Mỗi tháng có những ngày em cần được chăm sóc nhiều hơn một chút: bụng âm ỉ, tay chân lạnh, lòng dễ chao đảo mà chẳng muốn kể với ai. Trà Ngày Dâu Về mang hơi ấm của gừng, ngải cứu, táo đỏ cùng năm vị thảo mộc – một tách trà ấm thay cho vòng tay, để những ngày ấy dịu dàng hơn.",
    "keys": ["Ích mẫu", "Ngải cứu", "Gừng", "Táo đỏ"],
    "when_see": "Lạnh bụng, mỏi mệt, dễ cáu những ngày ấy",
    "for_who": "Phụ nữ từ 18 tuổi",
    "time": "Trước và trong những ngày ấy",
    "flavor": "Ấm nồng của gừng, ngọt dịu của táo đỏ và cam thảo",
    "if_list": ["Bụng dưới âm ỉ, lạnh bụng", "Tay chân lạnh, người ớn lạnh", "Lòng dễ chao, muốn được vỗ về", "Muốn tặng người thương một lời quan tâm"],
    "dongy": [("Ôn kinh, làm ấm bụng dưới", "Gừng, ngải cứu – hai vị ấm người xưa dùng để xua hàn."),
              ("Hoạt huyết, dưỡng huyết", "Ích mẫu, cỏ máu, táo đỏ giúp khí huyết lưu thông."),
              ("Những ngày ấy dịu dàng hơn", "Vị ngọt ấm tự nhiên từ táo đỏ và cam thảo.")],
    "formula": "Ích mẫu, ngải cứu làm chủ hoạt huyết, ôn kinh; cỏ máu và gừng tăng sức thông huyết, xua hàn; táo đỏ, mâm xôi, thiên niên kiện bồi bổ và giữ ấm; cam thảo điều hòa các vị.",
    "ings": [
      ("ich-mau", "Ích mẫu", "", "Quân", "", "Tính hơi hàn · hoạt huyết, vị thảo mộc quen của phụ nữ", "“Ích mẫu” nghĩa là có ích cho người mẹ"),
      ("ngai-cuu", "Ngải cứu", "", "Quân", "", "Tính ấm · ôn kinh, làm ấm bụng dưới", "Mặt dưới lá trắng bạc; giàu tinh dầu thơm ấm"),
      ("co-mau", "Cỏ máu", "", "Thần", "", "Tính ấm · bổ huyết, thông kinh lạc", "Còn gọi kê huyết đằng – lát cắt có vòng nhựa đỏ như máu"),
      ("gung", "Gừng", "", "Thần", "", "Tính ấm, vị cay · làm ấm cơ thể", "Vị ấm nồng của căn bếp Việt; gingerol tạo vị cay đặc trưng"),
      ("mam-xoi", "Mâm xôi", "", "Tá", "", "Tính bình, vị ngọt nhạt · hoạt huyết, bồi bổ", "Quả giàu acid hữu cơ và pectin"),
      ("tao-do", "Táo đỏ", "", "Tá", "", "Tính ấm, vị ngọt · bổ tỳ, dưỡng huyết", "Cho trà vị ngọt dịu, tự nhiên"),
      ("thien-nien-kien", "Thiên niên kiện", "", "Tá", "", "Tính ấm · mạnh gân cốt, giữ ấm", "“Thiên niên kiện” – nghìn năm khỏe mạnh"),
      ("cam-thao", "Cam thảo", "", "Sứ", "", "Tính bình, vị ngọt · điều hòa các vị", "Vị “quốc lão” của các công thức thảo mộc cổ; glycyrrhizin cho vị ngọt tự nhiên"),
    ],
    "habits": ["Giữ ấm bụng và bàn chân", "Hạn chế đồ uống lạnh những ngày ấy", "Nghỉ ngơi, vận động nhẹ nhàng"],
    "pair": ("duong-tam-an", "năm phút bình yên mỗi ngày"),
    "note": "QHUB khuyên: không dùng khi có thai, nghi có thai hoặc cho con bú. Người tăng huyết áp, bệnh tim, gan, thận hoặc đang dùng thuốc: hỏi ý kiến bác sĩ.",
    "ingredients_text": "Ích mẫu, mâm xôi, ngải cứu, cỏ máu, táo đỏ, gừng, cam thảo, thiên niên kiện.",
    "tcb": "32/ANH KHOI/2026", "gtin": "8936244311560",
    "usage_tip": "Pha nóng, uống khi còn ấm, nhất là những ngày bụng lạnh, cơ thể mệt; nghỉ ngơi và giữ ấm thật nhiều.",
  },
  {
    "slug": "la-oi-mix-la-sen", "tint": "#eef7d6", "benefits": ["Nhẹ bụng sau bữa ăn", "Kiện tỳ, tiêu thực", "Thanh nhiệt, giải nóng"], "pain_q": "Mâm cơm nhà là để thương nhau – đừng để đầy bụng làm mất vui.", "pain_txt": "Mẹ nấu nhiều món vì thương, cả nhà ăn thêm bát vì vui, rồi ai cũng ôm bụng no căng, ậm ạch. Một ấm trà lá ổi, lá sen thơm mát sau bữa cơm – để bụng nhẹ, người thư thái, cả nhà còn ngồi lại với nhau lâu hơn.", "pain_tag": "Đầy bụng · Ngán dầu mỡ · Bữa cơm gia đình", "cat": "Tiêu hóa", "no": "05", "name": "Trà Lá Ổi Mix Lá Sen", "short": "Lá Ổi Mix Lá Sen",
    "color": "#6f8f2e", "organ": "Tỳ – Vị · Hành Thổ",
    "tagline": "Cân bằng sau những bữa ngon.",
    "intro": "Người Việt thương nhau qua mâm cơm, nồi lẩu, những bữa tiệc kéo dài. Niềm vui ấy thật đáng giữ – chỉ cần cơ thể được cân bằng lại sau đó. Trà Lá Ổi Mix Lá Sen kết hợp búp ổi non, lá sen thơm mát và gạo lứt rang, cho cảm giác nhẹ bụng, thanh thoát sau mỗi bữa ngon.",
    "keys": ["Lá ổi 50%", "Lá sen 20%"],
    "when_see": "Đầy bụng, nặng nề sau bữa ăn",
    "for_who": "Người hay ăn ngoài, ăn tiệc",
    "time": "Sau bữa ăn 15–30 phút",
    "flavor": "Thanh, hơi chát nhẹ của búp ổi, hương lá sen thơm mát và mùi gạo lứt rang ấm áp",
    "if_list": ["Ăn xong hay đầy bụng, ậm ạch", "Bữa nhiều dầu mỡ là ngán", "Cả nhà hay ăn tối muộn", "Muốn thức uống thanh mát thay nước ngọt"],
    "dongy": [("Kiện tỳ, tiêu thực", "Lá ổi, gạo lứt rang giúp Tỳ Vị vận hóa nhẹ nhàng."),
              ("Thanh nhiệt, giải thử", "Lá sen thơm mát, “thăng thanh giáng trọc”."),
              ("Nhẹ bụng, thanh thoát sau bữa ăn", "Thức uống thanh mát cho cả gia đình.")],
    "formula": "Lá ổi 50% làm chủ kiện tỳ, thu liễm; lá sen 20% thanh nhiệt, lợi thấp; giảo cổ lam hỗ trợ thanh lọc, gạo lứt rang ấm Tỳ và cho hương ngũ cốc; cỏ ngọt điều vị.",
    "ings": [
      ("la-oi", "Lá ổi", "50%", "Quân", "Psidium guajava", "Tính bình, vị ngọt chát · kiện tỳ, làm se", "Giàu polyphenol (quercetin, catechin); trà lá ổi là thức uống quen thuộc ở Nhật"),
      ("la-sen", "Lá sen", "20%", "Thần", "Nelumbo nucifera", "Tính mát, vị đắng · thanh nhiệt, giải thử", "Hương thơm đồng quê; chứa alkaloid nuciferine và flavonoid"),
      ("giao-co-lam", "Giảo cổ lam", "", "Tá", "Gynostemma pentaphyllum", "Tính hàn, vị đắng · hỗ trợ thanh lọc", "Được gọi là “cỏ trường thọ”; chứa gypenoside – saponin cùng họ với nhân sâm"),
      ("gao-lut", "Gạo lứt rang", "", "Tá", "Oryza sativa", "Tính ấm khi rang · kiện tỳ, dễ tiêu", "Lớp cám giữ chất xơ, vitamin nhóm B và γ-oryzanol"),
      ("co-ngot", "Cỏ ngọt", "", "Sứ", "Stevia rebaudiana", "Tính bình, vị ngọt · điều vị", "Ngọt hơn đường nhiều lần mà hầu như không có năng lượng"),
    ],
    "habits": ["Ăn chậm, nhai kỹ", "Đi bộ nhẹ 10–15 phút sau bữa ăn", "Không nằm ngay sau khi ăn"],
    "pair": ("ca-gai-diep-ha-chau", "sau bữa tiệc có rượu bia"),
    "note": "Lá ổi có tính làm se: người hay táo bón nên dùng vừa phải.",
    "ingredients_text": "Lá ổi 50%, lá sen 20%, giảo cổ lam, gạo lứt, cỏ ngọt.",
    "tcb": "46/ANH KHOI/2026", "gtin": "8936244311546",
    "usage_tip": "Uống ấm sau bữa chính hoặc thay nước trong bữa tiệc; mùa hè pha xong để mát, giải nhiệt cả nhà.",
  },
  {
    "slug": "duong-tam-an", "tint": "#fde6f0", "benefits": ["Thư giãn, tâm an", "Thanh tâm, bớt bồn chồn", "Không caffeine"], "pain_q": "Em đã cố gắng nhiều rồi – giờ là lúc thương mình một chút.", "pain_txt": "Lo việc cơ quan, lo con, lo cả nhà – mà quên mất chính mình. Vai gáy cứng lại, lòng bồn chồn, có hôm chỉ muốn ngồi yên một mình. Năm phút với tách trà hoa cúc, tâm sen ấm áp, để lòng dịu lại và em được là em.", "pain_tag": "Căng thẳng · Bồn chồn · Quên chăm mình", "cat": "Thư thái", "no": "06", "name": "Trà Dưỡng Tâm An", "short": "Dưỡng Tâm An",
    "color": "#c2557a", "organ": "Tâm – Can",
    "tagline": "Thân khỏe, tâm an, tuệ sáng.",
    "intro": "Em lo cho công việc, cho con, cho cả nhà – còn ai lo cho em? Deadline, việc nhà, màn hình từ sáng đến tối, tâm trí hiếm khi được nghỉ. Trà Dưỡng Tâm An là năm phút QHUB xin dành riêng cho em: bốn vị thảo mộc dịu nhẹ để tâm lắng xuống, thân được nghỉ ngơi, và lòng nhẹ đi một chút.",
    "keys": ["Lạc tiên", "Tâm sen", "Đinh lăng", "Hoa cúc"],
    "when_see": "Căng thẳng, bồn chồn, cứng vai gáy",
    "for_who": "Phụ nữ 18–40, áp lực công việc",
    "time": "Chiều · khoảng lặng giữa ngày",
    "flavor": "Hương hoa cúc dịu, vị thanh của lạc tiên, hậu đắng nhẹ của tâm sen – thanh mà không gắt",
    "if_list": ["Căng thẳng như dây đàn", "Lòng bồn chồn, khó thả lỏng", "Dễ cáu rồi lại tự trách mình", "Lâu rồi chưa dành phút nào cho mình"],
    "dongy": [("Thân", "Khi đồng hồ sinh học trở lại đúng nhịp, cơ thể có thời gian phục hồi."),
              ("Tâm", "Hương cúc, vị thanh của tâm sen, lạc tiên giúp tâm lắng lại."),
              ("Tuệ", "Thân khỏe, tâm an thì trí mới sáng – sống chậm đủ để thấu hiểu.")],
    "formula": "Lạc tiên làm chủ dưỡng tâm, an thần; tâm sen thanh tâm hỏa; đinh lăng bồi bổ khí huyết; hoa cúc thanh nhiệt, bình can và cho hương thơm dịu – bốn vị, thanh mà không gắt.",
    "ings": [
      ("lac-tien", "Lạc tiên", "", "Quân", "Passiflora foetida", "Tính mát, vị ngọt hơi đắng · an thần, thanh nhiệt", "Dân gian quen hãm lạc tiên uống buổi tối cho dễ ngủ"),
      ("tam-sen", "Tâm sen", "", "Thần", "Nelumbo nucifera (embryo)", "Tính hàn, vị đắng · thanh tâm, an thần", "Mầm xanh giữa hạt sen; chứa các alkaloid tự nhiên như neferine"),
      ("dinh-lang", "Đinh lăng", "", "Tá", "Polyscias fruticosa", "Tính bình, vị ngọt · bồi bổ khí huyết", "Được ví là “nhân sâm của người nghèo”; giàu saponin"),
      ("hoa-cuc", "Hoa cúc vàng", "", "Sứ", "Chrysanthemum indicum", "Vị đắng cay · thanh nhiệt, nhẹ đầu, sáng mắt", "Hương thơm thanh mát; giàu flavonoid luteolin, apigenin"),
    ],
    "habits": ["Thở chậm 2 phút giữa giờ làm", "Rời màn hình 5 phút mỗi giờ", "Ngủ trước 23 giờ"],
    "pair": ("xau-ho-tim-tam-sen", "tối khó vào giấc"),
    "note": "Người dị ứng họ Cúc, người đang dùng thuốc ngủ hoặc thuốc an thần: hỏi ý kiến bác sĩ trước khi dùng.",
    "ingredients_text": "Lạc tiên, tâm sen, đinh lăng, hoa cúc.",
    "tcb": "36/ANH KHOI/2026", "gtin": "8936244311577",
    "usage_tip": "Bất cứ khi nào bạn cần một khoảng nghỉ – năm phút cho riêng mình, rời màn hình và hít thở chậm.",
  },  {
    "slug": "duong-nhan", "is_new": True, "tint": "#fde9e2", "benefits": ["Dưỡng huyết, điều hòa khí huyết", "Hành khí, lòng nhẹ nhõm", "Không thêm đường"], "pain_q": "Soi gương thấy mình kém tươi – vì bận chăm cả nhà mà quên chăm mình?", "pain_txt": "Thức khuya chạy deadline, trà sữa thay bữa phụ, màn hình từ sáng đến tối. Rồi một sáng soi gương thấy mình uể oải, kém tươi. Nét tươi tắn không nằm ở lớp phấn – nó đến từ những ngày ngủ đủ, ăn lành và năm phút được nâng niu chính mình.", "pain_tag": "Thức khuya · Đồ ngọt · Kém tươi", "cat": "Phái đẹp", "no": "07", "name": "Trà Dưỡng Nhan", "short": "Dưỡng Nhan",
    "color": "#b4584a", "organ": "Khí huyết · Tâm – Phế",
    "tagline": "Hương hoa dịu ngọt – nâng niu nét xuân.",
    "intro": "Nét tươi tắn không đến từ một lớp phấn, mà từ những ngày ngủ đủ, ăn lành và lòng nhẹ nhõm. Trà Dưỡng Nhan gói chín vị hoa và thảo mộc – hoa hồng, hoa nhài, táo đỏ, kỷ tử, đông trùng hạ thảo… – thành một tách trà hương hoa dịu ngọt, không thêm đường, để mỗi ngày người phụ nữ có năm phút nâng niu chính mình.",
    "keys": ["Hoa hồng", "Hoa nhài", "Táo đỏ · Kỷ tử", "Đông trùng hạ thảo"],
    "when_see": "Hay thức khuya, ăn ngọt, thấy mình kém tươi",
    "for_who": "Phụ nữ 18–40, yêu hương hoa",
    "time": "Sáng · giữa chiều",
    "flavor": "Hương hoa hồng, hoa nhài dịu ngọt, hậu ngọt thanh từ táo đỏ, kỷ tử và cỏ ngọt – thơm ngon cả khi uống nóng hay để mát",
    "if_list": ["Thức khuya, sáng dậy uể oải", "Soi gương thấy mình kém tươi", "Trà sữa, đồ ngọt thay bữa phụ", "Bận đến quên chăm chút bản thân"],
    "dongy": [("Dưỡng huyết", "Táo đỏ, kỷ tử, hoa hồng – nhóm vị người xưa quen dùng để nuôi dưỡng khí huyết, theo quan niệm “kỳ hoa tại diện”: khí huyết điều hòa thì sắc mặt tươi nhuận."),
              ("Hành khí", "Hoa hồng, hoa nhài, tía tô giúp khí cơ thông thuận, lòng nhẹ nhàng hơn sau những ngày bận rộn."),
              ("Thư thái", "Chín vị hòa thành hương hoa dịu ngọt – năm phút rời màn hình, dành riêng cho mình.")],
    "formula": "Hoa hồng hành khí, hòa huyết cùng kỷ tử bổ can thận làm chủ; táo đỏ dưỡng huyết, đông trùng hạ thảo bồi bổ hỗ trợ; hoa nhài, tía tô làm thông khí cơ, lá sen và hoa cúc giữ cho trà thanh mát; cỏ ngọt cho hậu vị ngọt dịu – chín vị, thơm hương hoa mà không gắt.",
    "ings": [
      ("hoa-hong", "Hoa hồng", "", "Quân", "Rosa spp. (nụ hoa)", "Tính ôn, vị ngọt hơi đắng · hành khí giải uất, hòa huyết", "Nụ hồng sấy – “mai khôi hoa” – vị trà quen của phái đẹp"),
      ("ky-tu", "Kỷ tử", "", "Quân", "Lycium barbarum", "Tính bình, vị ngọt · tư bổ can thận, sáng mắt", "Quả nhỏ đỏ mọng – vị quen trong món hầm, chè dưỡng nhan"),
      ("tao-do", "Táo đỏ", "", "Thần", "Ziziphus jujuba", "Tính ôn, vị ngọt · bổ tỳ ích khí, dưỡng huyết", "Cho trà vị ngọt dịu, tự nhiên"),
      ("dong-trung-ha-thao", "Đông trùng hạ thảo", "", "Thần", "Cordyceps militaris", "Tính bình, vị ngọt · bổ phế, ích thận, bồi bổ cơ thể", "Nấm dược liệu nuôi trồng, sợi màu cam vàng đặc trưng"),
      ("hoa-nhai", "Hoa nhài", "", "Tá", "Jasminum sambac", "Tính ôn, vị cay ngọt · lý khí, khai uất, hòa trung", "Hương nhài ướp trà – nét thanh lịch của trà Hà thành xưa"),
      ("tia-to", "Tía tô", "", "Tá", "Perilla frutescens", "Tính ấm, vị cay · hành khí khoan trung, hòa vị", "Rau thơm quen thuộc trong bữa cơm Việt – mặt dưới lá tím đặc trưng"),
      ("la-sen", "Lá sen", "", "Tá", "Nelumbo nucifera", "Tính mát, vị đắng · thanh thử, lợi thấp", "Hương lá sen thơm mát – hương vị đồng quê Việt"),
      ("hoa-cuc-vang", "Hoa cúc vàng", "", "Tá", "Chrysanthemum indicum", "Vị đắng cay · thanh nhiệt, nhẹ đầu, sáng mắt", "Hoa cúc nhỏ – hương trà thanh mát"),
      ("co-ngot", "Cỏ ngọt", "", "Sứ", "Stevia rebaudiana", "Tính bình, vị ngọt · điều vị, cho vị ngọt tự nhiên", "Ngọt hơn đường nhiều lần nhưng hầu như không cung cấp năng lượng"),
    ],
    "habits": ["Ngủ trước 23 giờ, đủ 7–8 tiếng", "Uống đủ nước, bớt trà sữa, nước ngọt", "Thêm rau, trái cây nhiều màu vào bữa ăn", "Rời màn hình 5 phút mỗi giờ", "Dành 10 phút mỗi ngày cho riêng mình"],
    "pair": ("duong-tam-an", "chiều nhiều áp lực"),
    "note": "Người dị ứng phấn hoa, họ Cúc nên thử lượng nhỏ trước. Người dùng thuốc chống đông (warfarin) hỏi bác sĩ vì kỷ tử có thể tương tác.",
    "ingredients_text": "Lá sen, tía tô, hoa hồng, hoa nhài, hoa cúc, táo đỏ, kỷ tử, đông trùng hạ thảo, cỏ ngọt.",
    "tcb": "39/ANH KHOI/2026", "gtin": "8936244311836",
    "usage_tip": "Một tách ấm buổi sáng thay cho đồ uống ngọt, hoặc giữa chiều – năm phút rời màn hình, hít hương hoa và thả lỏng. Có thể hãm thêm lần hai.",
  },
]

FAQ = [
  ("Chương trình mua 2 tặng 1 áp dụng thế nào?", "Cứ mua 2 hộp bất kỳ (có thể khác loại) là bạn được tặng thêm 1 hộp, tự chọn trong 7 loại. Cộng dồn: mua 4 tặng 2, mua 6 tặng 3… Bạn chọn hộp tặng ngay trong form đặt hàng; tính ra chỉ khoảng 70.000đ một hộp. Ưu đãi mua 2 tặng 1 chỉ có khi đặt hàng trực tiếp tại website qhubherbal.com; trên gian hàng Shopee, TikTok Shop là mua 3 tặng 1 (cũng được chọn hộp tặng khác vị). Ưu đãi website đã ở mức tối đa nên không cộng thêm mã giảm giá."),
  ("Trà QHUB HERBAL có phải là thuốc không?", "Không. Đây là thực phẩm – trà thảo mộc túi lọc đã được tự công bố theo quy định. Trà là người bạn chăm sóc hằng ngày, không phải là thuốc và không thay thế thuốc chữa bệnh."),
  ("Bao lâu thì tôi cảm nhận được?", "Thảo mộc làm việc từ tốn. QHUB mong bạn dùng đều đặn như một thói quen nhỏ, cùng giấc ngủ đủ, bữa ăn điều độ, vận động nhẹ nhàng – và lắng nghe cảm nhận của chính mình."),
  ("Phụ nữ có thai, cho con bú dùng được không?", "Không dùng Trà Ngày Dâu Về và Trà Nam Vương. Với các loại khác, bạn hãy hỏi ý kiến bác sĩ trước khi dùng nhé."),
  ("Trẻ em có uống được không?", "Không dùng Trà Nam Vương cho trẻ em. Với các loại khác, bạn vui lòng hỏi ý kiến bác sĩ trước khi cho bé dùng."),
  ("Đang dùng thuốc có uống được không?", "Bạn hãy hỏi ý kiến bác sĩ, nhất là khi đang dùng thuốc huyết áp, tim mạch, đái tháo đường, thuốc ngủ hoặc thuốc an thần."),
  ("Pha thế nào cho ngon?", "Hãm 1 túi lọc trong 200 ml nước đun sôi (95–100 °C), để 5 phút cho trà ngấm. Uống ấm, hoặc để nguội rồi cho vào tủ lạnh dùng trong ngày."),
  ("Trà có đường, có caffeine không?", "Không thêm đường; không có lá chè, cà phê hay nguyên liệu chứa caffeine. Vị ngọt dịu đến từ cỏ ngọt, táo đỏ, cam thảo."),
  ("Dùng nhiều loại cùng lúc được không?", "Được ạ. Bạn nên chọn một công thức theo nhu cầu chính, có thể thêm một loại khác ở thời điểm khác trong ngày."),
  ("Bảo quản thế nào?", "Nơi khô ráo, thoáng mát, tránh ánh nắng. Hạn dùng 24 tháng kể từ ngày sản xuất; số lô, NSX, HSD in ở đáy hộp."),
  ("Mua trà ở đâu?", "Bạn điền form đặt hàng ngay trên trang này, hoặc gọi/nhắn Hotline/Zalo 0941 255 055 – QHUB sẽ tư vấn chọn trà, chọn quà phù hợp và hướng dẫn bạn cách dùng."),
]

DAY = [
  ("07:00", "Thanh mát cho ngày mới", "ca-gai-diep-ha-chau", "Một tách thay nước lọc, cho người hay nóng trong."),
  ("09:30", "Bền sức cho ngày dài", "nam-vuong", "Cho buổi sáng làm việc vững vàng."),
  ("11:00", "Một tách hương hoa", "duong-nhan", "Thay cho ly đồ uống ngọt giữa buổi."),
  ("12:30", "Sau bữa trưa", "la-oi-mix-la-sen", "Nhẹ bụng, tỉnh táo cho buổi chiều."),
  ("15:30", "Khoảng lặng giữa chiều", "duong-tam-an", "Năm phút cho riêng mình."),
  ("21:00", "Trước giờ ngủ", "xau-ho-tim-tam-sen", "Để tâm lắng lại, giấc ngủ đến tự nhiên."),
  ("Hằng tháng", "Những ngày cần được sưởi ấm", "ngay-dau-ve", "Một tách ấm thay cho vòng tay."),
]

GIFTS = [
  ("Phong thái", "Cho chồng, cha, đối tác – bồi bổ phần gốc và thanh lọc sau những cuộc vui.", ["nam-vuong", "ca-gai-diep-ha-chau"]),
  ("Thương em", "Cho vợ, người yêu – hơi ấm những ngày ấy và tách trà hương hoa mỗi ngày.", ["ngay-dau-ve", "duong-nhan"]),
  ("An giấc", "Cho cha mẹ, người hay lo nghĩ – ngày thư thái, tối nhẹ lòng.", ["duong-tam-an", "xau-ho-tim-tam-sen"]),
  ("Sum vầy", "Cho gia đình hay tiệc tùng – nhẹ bụng sau bữa ngon, thanh mát sau cuộc vui.", ["la-oi-mix-la-sen", "ca-gai-diep-ha-chau"]),
]

TRUST = [
  ("Thứ không dám mời người nhà, QHUB không bán", "Mỗi công thức đều được tìm hiểu từ sách thảo mộc cổ, phối theo Quân – Thần – Tá – Sứ và sản xuất tại nhà máy đạt ISO 22000:2018 (GLOBALCERT, số GL 0561/2025-FSMS). Một tách trà QHUB, mình yên tâm rót cho cha mẹ."),
  ("Nói rõ từng vị, từng con số", "Vị chủ đạo in rõ phần trăm ngay trên hộp: cà gai leo 40%, diệp hạ châu 15%, xấu hổ tím 30%, tâm sen 10%, lá ổi 50%, lá sen 20%. Bạn biết mình đang uống gì – không có gì phải giấu."),
  ("Ngọt vì cỏ cây, không vì đường", "Vị ngọt dịu đến từ cỏ ngọt, táo đỏ, cam thảo. Không thêm đường, không lá chè, không cà phê – người lớn tuổi, người đang giữ dáng đều dùng được."),
  ("Giấy tờ đàng hoàng, tra được", "Mỗi sản phẩm có hồ sơ tự công bố riêng và mã vạch GS1 893… Số hồ sơ in trên hộp, liệt kê công khai trong bảng bên dưới."),
  ("Thật thà về giới hạn của trà", "Trà là thức uống chăm sóc mỗi ngày, không phải thuốc. Khi cơ thể có dấu hiệu bất thường, QHUB sẽ khuyên bạn đi khám trước – rồi mới nói chuyện trà."),
  ("Hỏi gì cũng được, cả sau khi mua", "Gọi hoặc nhắn Hotline/Zalo 0941 255 055: chọn trà nào, uống lúc nào, kết hợp ra sao – QHUB trả lời như trả lời người thân, không vội chốt đơn."),
]

# ===== Đẩy Trà Nam Vương (30/11/2026) – sản phẩm được tìm & xem nhiều nhất trên cả 2 website (GA4 13–29/11) =====
_NV = next(p for p in PRODUCTS if p['slug'] == 'nam-vuong')
_NV.update({
    "seo_title": "Trà Nam Vương – Trà thảo mộc cho nam giới, mua 2 tặng 1 | QHUB HERBAL",
    "seo_desc": "Trà Nam Vương chính hãng QHUB HERBAL: 7 vị thảo mộc phương Đông (ba kích, nhục thung dung, nấm ngọc cẩu…) cho nam giới bận rộn. 105.000đ/hộp 30 túi, mua 2 tặng 1, miễn phí giao hàng, nhận hàng mới trả tiền.",
    # từ khóa để chọn bài viết liên quan nhất hiện dưới trang sản phẩm
    "rel_kw": ["nam vương", "nam giới", "đàn ông", "phái mạnh", "con trai", "ba kích", "nhục thung dung", "ngọc cẩu", "mú từn",
               "kim tiền thảo", "thận", "lưng", "gối", "chồng", "người cha", "quà", "sức bền", "phong độ", "trung niên", "tuổi 40"],
    "gift": {
        "title": "Món quà cho người đàn ông của gia đình",
        "text": "Bố, chồng hay anh trai thường ít khi than mệt. Một hộp trà ấm mỗi sáng là cách nói “con thương bố”, “em lo cho anh” mà không cần nhiều lời.",
        "points": ["Hộp xanh navy ánh vàng, trang nhã khi biếu tặng",
                   "Mua 2 tặng 1: biếu bố một hộp, tặng chồng một hộp, thêm một hộp tự chọn",
                   "Giao tận nơi miễn phí toàn quốc, nhận hàng mới trả tiền"],
    },
    "faq": [
        ("Trà Nam Vương giá bao nhiêu?", "Giá ưu đãi 105.000đ/hộp 30 túi lọc (giá niêm yết 140.000đ). Đặt tại website qhubherbal.com được mua 2 tặng 1: trả 210.000đ nhận 3 hộp, hộp tặng được chọn vị khác. Miễn phí giao hàng toàn quốc, nhận hàng mới trả tiền."),
        ("Mua Trà Nam Vương chính hãng ở đâu?", "Đặt trực tiếp trên website qhubherbal.com hoặc gọi/nhắn Zalo 0941 255 055. Trà còn bán tại gian hàng QHUB HERBAL trên Shopee và TikTok Shop (ưu đãi trên sàn là mua 3 tặng 1). Hộp chính hãng in số tự công bố 24/ANH KHOI/2026 và mã vạch 8936244311553."),
        ("Trà Nam Vương gồm những thành phần gì?", "Bảy vị thảo mộc: ba kích, nhục thung dung, nấm ngọc cẩu, mú từn, kim tiền thảo, dứa dại và cỏ ngọt. Không thêm đường, không caffeine; vị ngọt nhẹ đến từ cỏ ngọt."),
        ("Uống Trà Nam Vương thế nào, lúc nào là hợp?", "Hãm 1 túi lọc với 200 ml nước sôi 95–100 °C trong 5 phút. Hợp uống buổi sáng hoặc đầu giờ chiều như một thói quen mỗi ngày; nên hạn chế uống sát giờ ngủ."),
        ("Một hộp Trà Nam Vương dùng được bao lâu?", "Mỗi hộp có 30 túi lọc. Nếu mỗi ngày dùng 1 túi, một hộp dùng được khoảng một tháng; mua 2 tặng 1 (3 hộp) đủ dùng đều đặn khoảng ba tháng."),
        ("Trà Nam Vương có phải là thuốc không?", "Không. Trà Nam Vương là thực phẩm (trà thảo mộc túi lọc), sản xuất tại nhà máy đạt ISO 22000:2018. Sản phẩm này không phải là thuốc và không có tác dụng thay thế thuốc chữa bệnh."),
        ("Ai không nên dùng Trà Nam Vương?", "Không dùng cho trẻ em, phụ nữ mang thai hoặc cho con bú, người mẫn cảm với bất kỳ thành phần nào. Người có bệnh thận, bệnh mạn tính hoặc đang dùng thuốc nên hỏi ý kiến bác sĩ trước khi dùng."),
        ("Có nên mua Trà Nam Vương làm quà biếu bố, biếu chồng không?", "Có thể. Hộp xanh navy ánh vàng, trang nhã khi biếu tặng; QHUB giao tận nơi miễn phí. Nếu muốn mix vị khác hoặc đổi hộp quà tặng, bạn cứ báo nhân viên khi được gọi xác nhận đơn."),
    ],
})

# Khối nổi bật trên trang chủ
SPOTLIGHT = {
    "slug": "nam-vuong",
    "eyebrow": "Được quan tâm nhiều nhất",
    "title": "Trà Nam Vương – vững vàng từ bên trong",
    "text": "Anh ít khi than mệt, nhưng đôi gối mỏi và những buổi sáng rã rời thì không giấu được. Trà Nam Vương phối bảy vị thảo mộc phương Đông – ba kích, nhục thung dung, nấm ngọc cẩu… – thành một tách trà ấm mỗi sáng cho người đàn ông của gia đình.",
}

# ===== Nội dung Trà Nam Vương trong đợt Ưu đãi sốc (build.py tự thay khi FLASH đang chạy) =====
NV_FLASH = {
    "seo_title": "Trà Nam Vương ưu đãi sốc 59.000đ/hộp, mua 3 tặng 1 | QHUB HERBAL",
    "seo_desc": "Trà Nam Vương chính hãng QHUB HERBAL: 7 vị thảo mộc phương Đông (ba kích, nhục thung dung, nấm ngọc cẩu…). Ưu đãi sốc 15–31/12/2026: 59.000đ/hộp 30 túi, mua 2 hộp freeship, mua 3 tặng 1. Nhận hàng mới trả tiền.",
    "gift_points": ["Hộp xanh navy ánh vàng, trang nhã khi biếu tặng",
                    "Ưu đãi sốc: mua 3 tặng 1 – biếu bố, tặng chồng, giữ một hộp cho mình, thêm một hộp tự chọn",
                    "Mua từ 2 hộp freeship toàn quốc, nhận hàng mới trả tiền"],
    "faq": {
        0: ("Trà Nam Vương giá bao nhiêu?", "Từ 15/12 đến hết 31/12/2026, Trà Nam Vương (và cả 7 vị trà QHUB HERBAL) đồng giá ưu đãi sốc 59.000đ/hộp 30 túi lọc, giá thường 105.000đ. Mua 1 hộp phí giao hàng 30.000đ; mua từ 2 hộp miễn phí giao hàng; mua 3 hộp (177.000đ) được tặng thêm 1 hộp tự chọn. Nhận hàng mới trả tiền."),
        4: ("Một hộp Trà Nam Vương dùng được bao lâu?", "Mỗi hộp có 30 túi lọc. Nếu mỗi ngày dùng 1 túi, một hộp dùng được khoảng một tháng; mua 3 tặng 1 (4 hộp) đủ dùng đều đặn khoảng bốn tháng."),
    },
}

# ===== Công dụng từng vị thảo mộc theo kinh nghiệm dân gian / quan niệm phương Đông (17/12/2026) =====
# Viết về VỊ THẢO MỘC, không phải tuyên bố tác dụng của trà (quy tắc R1 – claude/quy-tac-quang-cao-qhubherbal.md).
# key -> (công năng ngắn, đoạn mô tả)
HERB_USES = {
  "ca-gai-leo": ("Thanh nhiệt · giải độc · mát gan", "Vị thảo mộc Nam được người Việt tin dùng qua bao thế hệ, nhất là ở những nhà có người hay tiếp khách, bia rượu. Theo kinh nghiệm dân gian, cà gai leo giúp thanh nhiệt, giải độc, làm mát gan."),
  "diep-ha-chau": ("Thanh can · tiêu độc · lợi tiểu", "Cây “chó đẻ” mọc khắp vườn quê nhưng có tên trong Dược điển Việt Nam. Người xưa dùng diệp hạ châu khi nóng trong, mụn nhọt, nước tiểu vàng – một vị “làm mát” kinh điển của phương Đông."),
  "xa-den": ("Thanh nhiệt · tiêu độc", "Vị lá rừng của đồng bào Mường vùng Hòa Bình. Theo kinh nghiệm dân gian, xạ đen được nấu nước uống để thanh nhiệt, tiêu độc, làm dịu cảm giác nóng trong."),
  "an-xoa": ("Thanh nhiệt · giải độc", "Còn gọi là tổ kén cái, mọc ở trung du và Tây Nguyên. Bà con thường phối an xoa cùng cà gai leo – cặp đôi thanh nhiệt, giải độc quen thuộc của thảo mộc Việt."),
  "giao-co-lam": ("Thanh nhiệt · bồi bổ · tỉnh táo", "Được gọi là “cỏ trường thọ”, “sâm Nam”, chứa nhóm saponin gypenoside họ hàng với nhân sâm. Theo quan niệm phương Đông, giảo cổ lam vừa thanh nhiệt vừa bồi bổ, cho cảm giác tỉnh táo, nhẹ người."),
  "co-ngot": ("Ngọt tự nhiên · không thêm đường", "Lá cỏ ngọt ngọt hơn đường nhiều lần mà hầu như không có năng lượng – vị “Sứ” điều hòa giúp trà dễ uống, hậu ngọt thanh, không cần thêm một hạt đường nào."),
  "nhuc-thung-dung": ("Ôn bổ Thận dương · bồi bổ sức lực", "Được ví như “sâm của sa mạc”, là vị quý trong các bài bồi bổ cho phái mạnh của phương Đông. Theo quan niệm truyền thống, nhục thung dung ôn bổ Thận dương, nuôi dưỡng sức lực từ gốc."),
  "ba-kich": ("Bổ Thận dương · mạnh gân cốt, lưng gối", "Rễ ba kích tím – đặc sản núi rừng Quảng Ninh – là vị kinh điển của người đàn ông trong thảo mộc truyền thống: bổ Thận dương, mạnh gân cốt, vững lưng gối, bớt mỏi mệt."),
  "mu-tun": ("Bồi bổ sinh lực · mạnh gân cốt", "Dây leo quý của núi rừng Tây Bắc, bà con dân tộc Thái, H’Mông vẫn truyền tai nhau như “bảo vật” cho đàn ông. Theo kinh nghiệm dân gian, mú từn giúp bồi bổ sinh lực, mạnh gân cốt."),
  "nam-ngoc-cau": ("Ôn bổ Thận · vững lưng gối", "Còn gọi là tỏa dương – loài nấm hiếm mọc ký sinh trên rễ cây rừng già Hà Giang. Phương Đông xếp ngọc cẩu vào nhóm vị ôn bổ Thận, giúp lưng gối vững vàng, cơ thể ấm áp."),
  "kim-tien-thao": ("Lợi tiểu · thanh nhiệt", "Lá tròn như đồng tiền vàng, là vị thảo mộc Việt quen thuộc. Theo kinh nghiệm dân gian, kim tiền thảo lợi tiểu, thanh nhiệt, giúp đường tiểu thông thoáng, nhẹ nhõm."),
  "dua-dai": ("Lợi tiểu · thanh nhiệt", "Dứa dại mọc ven sông, ven biển miền Trung. Người xưa dùng rễ và quả dứa dại để lợi tiểu, thanh nhiệt, thường phối cùng các vị bồi bổ cho Thận."),
  "xau-ho-tim": ("An thần · dễ vào giấc", "Chiếc lá khép mình khi chạm nhẹ – cây trinh nữ hoa tím. Theo kinh nghiệm dân gian, xấu hổ được dùng cho người khó ngủ, ngủ chập chờn, hay trằn trọc về đêm."),
  "tam-sen": ("Thanh tâm · an thần", "Mầm xanh nằm giữa hạt sen – tinh túy của đầm sen Việt. Theo quan niệm phương Đông, tâm sen thanh tâm hỏa, an thần, là vị quen thuộc cho những đêm lòng nhiều suy nghĩ."),
  "lac-tien": ("An thần · thư giãn", "Cây chùm bao leo hàng rào quê, quả chín vàng thơm. Từ lâu dân gian đã nấu lạc tiên cho người hay hồi hộp, khó ngủ – một vị an thần dịu nhẹ của vườn nhà Việt."),
  "dinh-lang": ("Bồi bổ · dẻo dai · ăn ngủ tốt", "Được gọi là “nhân sâm của người nghèo”. Theo kinh nghiệm dân gian, đinh lăng bồi bổ cơ thể, giúp ăn ngon ngủ tốt, tăng sự dẻo dai, minh mẫn."),
  "hoa-cuc-vang": ("Thanh nhiệt · sáng mắt · thư thái", "Hoa cúc vàng nhỏ, hương dịu. Phương Đông dùng cúc hoa để thanh nhiệt, làm sáng mắt, dịu đầu óc sau một ngày dài trước màn hình."),
  "hoa-cuc": ("Thư giãn · thanh nhiệt", "Hương cúc dịu dàng là “liều thư giãn” quen thuộc của người Á Đông. Theo quan niệm truyền thống, hoa cúc thanh nhiệt, giúp tâm trí lắng lại, nhẹ nhõm."),
  "ich-mau": ("Hoạt huyết · điều kinh", "Đúng như tên gọi “có ích cho người mẹ”, ích mẫu là vị thảo mộc quý của phụ nữ trong y học truyền thống: hoạt huyết, điều kinh, giúp những ngày ấy nhẹ nhàng hơn."),
  "ngai-cuu": ("Ôn kinh · ấm bụng", "Vị lá quen trong căn bếp mẹ. Theo kinh nghiệm dân gian, ngải cứu ôn kinh, tán hàn, làm ấm bụng dưới – bà, mẹ vẫn dùng cho con gái mỗi khi bụng lạnh, đau âm ỉ."),
  "co-mau": ("Bổ huyết · hoạt huyết", "Cây cỏ máu, còn gọi là huyết đằng, thân cắt ra có nhựa đỏ như máu. Dân gian dùng cỏ máu để bổ huyết, hoạt huyết cho phụ nữ, nhất là sau những ngày mệt mỏi."),
  "gung": ("Ấm bụng · tán hàn", "Lát gừng cay ấm – “vị thuốc” trong mọi căn bếp Việt. Theo quan niệm phương Đông, gừng ôn trung, tán hàn, làm ấm bụng, ấm tay chân trong ngày se lạnh."),
  "mam-xoi": ("Bổ Can Thận · dưỡng âm", "Quả mâm xôi đỏ mọng của núi rừng. Phương Đông dùng mâm xôi để bổ Can Thận, dưỡng âm – một vị dịu dàng cho sức khỏe nữ giới."),
  "tao-do": ("Bổ huyết · an thần", "Đại táo ngọt thơm – vị “bổ khí huyết” nổi tiếng của phương Đông. Theo quan niệm truyền thống, táo đỏ bổ tỳ, dưỡng huyết, an thần, cho sắc mặt hồng hào, tươi tắn."),
  "thien-nien-kien": ("Ấm gân cốt · trừ phong thấp", "Thân rễ thơm cay ấm của rừng già. Theo kinh nghiệm dân gian, thiên niên kiện trừ phong thấp, mạnh gân cốt, giữ ấm cơ thể."),
  "cam-thao": ("Điều hòa các vị · vị ngọt dịu", "Vị “quốc lão” có mặt trong rất nhiều bài thảo mộc phương Đông: điều hòa các vị, cho trà hậu ngọt dịu, êm cổ."),
  "la-oi": ("Kiện tỳ · làm se · nhẹ bụng", "Búp ổi non – bài thuốc dân gian mà nhà nào cũng biết. Theo kinh nghiệm dân gian, lá ổi kiện tỳ, làm se, dùng khi đầy bụng, ăn uống không tiêu."),
  "la-sen": ("Thanh nhiệt · giải thử", "Lá sen hương mát của đầm sen Việt. Phương Đông dùng lá sen để thanh nhiệt, giải thử, làm dịu cái nóng bức và cảm giác ngán dầu mỡ."),
  "gao-lut": ("Ấm tỳ vị · thơm bùi", "Gạo lứt rang vàng cho nước trà thơm bùi như cơm mới. Theo quan niệm phương Đông, gạo lứt rang ấm tỳ vị, giữ cho bụng êm sau bữa ăn."),
  "tia-to": ("Hành khí · tán hàn", "Lá tía tô tím – vị rau thơm mà cũng là vị thảo mộc quen của chị em. Theo quan niệm phương Đông, tía tô hành khí, tán hàn, cho người nhẹ nhõm, thoáng đãng."),
  "hoa-hong": ("Hành khí giải uất · tươi tắn", "Nụ hồng thơm ngát. Phương Đông dùng hoa hồng để hành khí, giải uất, hoạt huyết – giúp lòng nhẹ nhõm, nét mặt tươi tắn hơn."),
  "ky-tu": ("Bổ Can Thận · sáng mắt · dưỡng nhan", "Hạt kỷ tử đỏ mọng – bí quyết “trú nhan” của các mỹ nhân phương Đông. Theo quan niệm truyền thống, kỷ tử bổ Can Thận, sáng mắt, giữ nét thanh xuân."),
  "dong-trung-ha-thao": ("Bồi bổ Phế Thận", "Vị quý hiếm của vùng núi cao. Theo quan niệm truyền thống phương Đông, đông trùng hạ thảo bồi bổ Phế, Thận, giúp cơ thể khỏe khoắn."),
  "hoa-nhai": ("Lý khí · hương thư thái", "Hương nhài thanh khiết, ngọt dịu. Phương Đông dùng hoa nhài để lý khí, khai uất – mùi hương khiến lòng dịu lại, đầu óc thư thái."),
}

# Khối "Công dụng nổi bật" mỗi sản phẩm: nói về BỘ THẢO MỘC trong công thức (không gán công dụng cho trà).
POWER = {
  "ca-gai-diep-ha-chau": ("Bộ ba thảo mộc “thanh nhiệt – giải độc” nổi tiếng nhất của người Việt", [
      ("ca-gai-leo", "40% cà gai leo làm chủ lực", "Vị thảo mộc Nam gắn với người hay bia rượu, tiếp khách – dân gian dùng để thanh nhiệt, giải độc, mát gan."),
      ("diep-ha-chau", "15% diệp hạ châu – vị “làm mát” kinh điển", "Theo quan niệm phương Đông: thanh can, tiêu độc, lợi tiểu – quen dùng khi nóng trong, mụn nhọt."),
      ("xa-den", "Xạ đen, an xoa, giảo cổ lam tiếp sức", "Ba vị cùng nhóm thanh nhiệt, tiêu độc, phối hài hòa để nước trà thanh, mát, dễ uống mỗi ngày."),
      ("co-ngot", "Hậu ngọt tự nhiên, không đường", "Cỏ ngọt điều vị đắng – uống thay nước lọc cả ngày mà không lo đường, không caffeine.")]),
  "nam-vuong": ("Bốn “bảo vật” núi rừng cho phong độ người đàn ông", [
      ("ba-kich", "Ba kích tím – vị kinh điển của phái mạnh", "Theo thảo mộc truyền thống: bổ Thận dương, mạnh gân cốt, vững lưng gối, bớt mỏi mệt."),
      ("nhuc-thung-dung", "Nhục thung dung – “sâm của sa mạc”", "Vị quý trong các bài bồi bổ của phương Đông, ôn bổ Thận dương, nuôi dưỡng sức lực từ gốc."),
      ("mu-tun", "Mú từn & nấm ngọc cẩu – báu vật Tây Bắc", "Bà con vùng cao truyền tai nhau để bồi bổ sinh lực, mạnh gân cốt, giữ cơ thể ấm áp, vững vàng."),
      ("kim-tien-thao", "Kim tiền thảo & dứa dại cân bằng", "Hai vị lợi tiểu, thanh nhiệt giúp công thức ôn bổ mà không nóng, uống đều đặn mỗi ngày.")]),
  "xau-ho-tim-tam-sen": ("Năm vị thảo mộc Việt quen dùng cho những đêm khó ngủ", [
      ("xau-ho-tim", "30% xấu hổ tím làm chủ", "Theo kinh nghiệm dân gian, lá xấu hổ được dùng cho người khó ngủ, ngủ chập chờn, hay trằn trọc."),
      ("tam-sen", "10% tâm sen – tinh túy đầm sen", "Phương Đông dùng tâm sen để thanh tâm, an thần cho những đêm lòng còn nhiều suy nghĩ."),
      ("lac-tien", "Lạc tiên & đinh lăng nâng đỡ", "Lạc tiên – vị an thần dịu nhẹ của vườn quê; đinh lăng – “nhân sâm người nghèo”, giúp ăn ngon ngủ tốt."),
      ("hoa-cuc-vang", "Hoa cúc vàng dịu đầu óc", "Hương cúc thanh nhiệt, giúp tâm trí lắng xuống sau một ngày dài – không caffeine, uống buổi tối thật yên tâm.")]),
  "ngay-dau-ve": ("Tám vị thảo mộc ấm áp – “bạn thân” của phụ nữ những ngày ấy", [
      ("ich-mau", "Ích mẫu – vị quý của người mẹ", "Y học truyền thống dùng ích mẫu để hoạt huyết, điều kinh, cho những ngày ấy nhẹ nhàng hơn."),
      ("ngai-cuu", "Ngải cứu & gừng làm ấm bụng", "Theo kinh nghiệm dân gian: ôn kinh, tán hàn, ấm bụng dưới, ấm tay chân khi trời trở lạnh."),
      ("co-mau", "Cỏ máu & táo đỏ dưỡng huyết", "Hai vị bổ huyết quen thuộc của phương Đông, giúp sắc mặt hồng hào, cơ thể bớt uể oải."),
      ("mam-xoi", "Mâm xôi, thiên niên kiện, cam thảo", "Bổ Can Thận, ấm gân cốt và điều hòa vị – tách trà ấm, thơm, hậu ngọt dịu.")]),
  "la-oi-mix-la-sen": ("Búp ổi, lá sen – bài thảo mộc “nhẹ bụng” của mọi nhà Việt", [
      ("la-oi", "50% búp ổi non làm chủ", "Theo kinh nghiệm dân gian, lá ổi kiện tỳ, làm se – dùng khi đầy bụng, ăn uống khó tiêu."),
      ("la-sen", "20% lá sen thơm mát", "Phương Đông dùng lá sen để thanh nhiệt, giải thử, làm dịu cảm giác ngán dầu mỡ sau bữa tiệc."),
      ("gao-lut", "Gạo lứt rang thơm bùi", "Ấm tỳ vị, cho nước trà thơm như cơm mới – uống ngay sau bữa ăn thật dễ chịu."),
      ("giao-co-lam", "Giảo cổ lam & cỏ ngọt", "“Cỏ trường thọ” thanh nhiệt, bồi bổ; cỏ ngọt cho hậu ngọt tự nhiên, không thêm đường.")]),
  "duong-tam-an": ("Bốn vị thảo mộc dịu dàng cho tâm trí được nghỉ ngơi", [
      ("lac-tien", "Lạc tiên – vị an thần của vườn quê", "Dân gian nấu lạc tiên cho người hay hồi hộp, bồn chồn, khó ngủ – dịu nhẹ, lành tính."),
      ("tam-sen", "Tâm sen thanh tâm", "Theo quan niệm phương Đông, tâm sen thanh tâm hỏa, an thần, giúp lòng lắng lại."),
      ("dinh-lang", "Đinh lăng – “nhân sâm người nghèo”", "Bồi bổ, giúp ăn ngon ngủ tốt, minh mẫn, dẻo dai cho người làm việc trí óc."),
      ("hoa-cuc", "Hoa cúc thư giãn", "Hương cúc dịu dàng – “liều thư giãn” quen thuộc của người Á Đông sau một ngày căng thẳng.")]),
  "duong-nhan": ("Chín vị hoa và thảo mộc – bí quyết “dưỡng nhan” của phụ nữ phương Đông", [
      ("hoa-hong", "Hoa hồng & hoa nhài – hương của sự tươi tắn", "Phương Đông dùng hai loài hoa này để hành khí, giải uất, giúp lòng nhẹ nhõm, nét mặt rạng rỡ."),
      ("ky-tu", "Kỷ tử – bí quyết “trú nhan”", "Theo quan niệm truyền thống: bổ Can Thận, sáng mắt, giữ nét thanh xuân."),
      ("tao-do", "Táo đỏ dưỡng huyết", "Vị bổ khí huyết nổi tiếng – nền tảng của sắc mặt hồng hào theo quan niệm phương Đông."),
      ("la-sen", "Lá sen, tía tô, hoa cúc thanh mát", "Thanh nhiệt, hành khí, cho nước trà thơm hương hoa, dịu ngọt mà không thêm đường.")]),
}
