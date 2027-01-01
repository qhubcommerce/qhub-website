# -*- coding: utf-8 -*-
"""Ngày 1 chuỗi 'chính hãng – mã vạch': 7 bài, mỗi sản phẩm 1 bài. Chạy từ _qhubherbal."""
import sys, os
sys.path.insert(0, '.')
import data
P = {p['slug']: p for p in data.PRODUCTS}
S = data.SITE
vnd = lambda n: f"{n:,}".replace(',', '.') + 'đ'

def check_steps(g):
    d = [int(c) for c in g]
    odd = d[0:12:2]; even = d[1:12:2]
    so, se = sum(odd), sum(even)
    tot = so + se * 3
    c = (10 - tot % 10) % 10
    return ("| Bước | Cách làm với mã " + g + " | Kết quả |\n|---|---|---|\n"
            f"| 1 | Cộng 6 chữ số ở vị trí lẻ (1, 3, 5, 7, 9, 11): {' + '.join(map(str, odd))} | {so} |\n"
            f"| 2 | Cộng 6 chữ số ở vị trí chẵn (2, 4, 6, 8, 10, 12): {' + '.join(map(str, even))} | {se} |\n"
            f"| 3 | Nhân kết quả bước 2 với 3 | {se * 3} |\n"
            f"| 4 | Cộng bước 1 và bước 3 | {tot} |\n"
            f"| 5 | Số cần thêm để {tot} tròn chục | {c} |\n"
            f"| 6 | So với chữ số cuối in trên hộp | {g[-1]} – {'khớp' if c == int(g[-1]) else 'KHÔNG khớp'} |\n"), c

X = {
'nam-vuong': dict(s='nam-vuong', N='Trà Nam Vương', kw='trà Nam Vương chính hãng',
  open="Anh Tuấn, 41 tuổi, kỹ sư xây dựng ở Hà Đông, định mua hai hộp Trà Nam Vương biếu bố vợ dịp Tết. Gõ tên trà lên mạng, anh thấy cả chục kết quả: hộp màu khác nhau, giá chênh nhau gần gấp đôi, có shop còn ghi “Nam Vương Trà” chứ không phải “Trà Nam Vương”. Anh nhắn hỏi một người bạn làm bán lẻ, câu trả lời gọn lỏn: “Lật hộp lên, đọc mã vạch với số tự công bố, đối chiếu với hãng là biết.”",
  close="Cuối cùng anh Tuấn đặt hàng qua website, nhận hộp, lật mặt bên thấy đúng mã 8936244311553, số tự công bố 24/ANH KHOI/2026, bảng dinh dưỡng và số chăm sóc khách hàng 0941 255 055. Anh chụp lại một tấm, gửi vào nhóm gia đình kèm dòng chữ: “Hàng chuẩn, cả nhà yên tâm.”",
  box="Hộp Trà Nam Vương chính hãng có nền xanh navy, chữ và họa tiết ép nhũ vàng, tên “TRÀ NAM VƯƠNG” in kiểu chữ có chân ở mặt trước, logo QHUB HERBAL phía trên, dòng “Trà thảo mộc túi lọc – Khối lượng tịnh 90 g – 30 túi × 3 g” ở chân hộp. Mặt bên in khối chăm sóc khách hàng QHUB COMMERCE kèm mã QR Zalo và số 0941 255 055, bên dưới là bảng giá trị dinh dưỡng trong 100 g sản phẩm (năng lượng 193 kcal; chất đạm 6,57 g; carbohydrat 33,4 g; chất béo 3,66 g; natri 90,8 mg).",
  confuse="Tên “Nam Vương” khá dễ nhớ nên trên mạng có không ít sản phẩm dùng tên na ná, đổi thứ tự chữ hoặc thêm chữ phía trước. Có bài đăng còn gắn tên trà với một đơn vị khác, khiến người mua tưởng là cùng một sản phẩm. Trà Nam Vương của QHUB HERBAL là trà thảo mộc túi lọc 7 vị, do CÔNG TY TNHH QHUB COMMERCE chịu trách nhiệm đưa ra thị trường, sản xuất tại nhà máy đạt ISO 22000:2018 ở Thanh Hóa. Nếu hộp không ghi đúng tên tổ chức chịu trách nhiệm này, không có mã 8936244311553 và số 24/ANH KHOI/2026 thì đó không phải Trà Nam Vương của QHUB HERBAL, dù tên gọi giống đến đâu.",
  extra="Với Trà Nam Vương, người mua thường chọn làm quà biếu nên càng cần kỹ: quà biếu mà bị phát hiện hàng không rõ nguồn gốc thì mất lòng hơn là mất tiền. Hãy giữ lại hóa đơn hoặc tin nhắn xác nhận đơn hàng, và nếu mua làm quà Tết số lượng nhiều, nhắn Zalo để được xác nhận lô hàng trước khi giao.",
  who="nam giới trưởng thành muốn có một thức uống thảo mộc ấm, vị ngọt nhẹ của rễ củ, uống thay nước hằng ngày hoặc làm quà biếu",
  caution="Không dùng cho trẻ em, phụ nữ có thai hoặc cho con bú. Người có bệnh thận, bệnh mạn tính hoặc đang dùng thuốc nên hỏi ý kiến bác sĩ trước khi dùng.",
  links=[('cach-phan-biet-ba-kich-that-gia', 'cách phân biệt ba kích thật – giả'), ('nhuc-thung-dung-la-gi', 'nhục thung dung là gì')],
  faq=[("Mã vạch Trà Nam Vương chính hãng là bao nhiêu?", "Mã vạch EAN-13 của Trà Nam Vương QHUB HERBAL là 8936244311553, in ở mặt bên hộp. Đầu 893 là mã quốc gia Việt Nam do GS1 cấp; chữ số cuối 3 là số kiểm tra, bạn có thể tự tính lại để thấy khớp."),
       ("Số tự công bố của Trà Nam Vương là gì?", "Trà Nam Vương có số hồ sơ tự công bố 24/ANH KHOI/2026, in trên hộp. Đây là thực phẩm thông thường tự công bố theo Nghị định 15/2018/NĐ-CP, không phải thực phẩm bảo vệ sức khỏe."),
       ("Trà Nam Vương là của công ty nào?", "Trà Nam Vương là sản phẩm thương hiệu QHUB HERBAL của CÔNG TY TNHH QHUB COMMERCE (MST 5400570349), sản xuất tại nhà máy đạt chứng nhận ISO 22000:2018 ở Thanh Hóa."),
       ("Mua Trà Nam Vương chính hãng ở đâu?", "Đặt tại website qhubherbal.com (giá 105.000đ/hộp, mua 2 tặng 1), gọi hoặc nhắn Zalo 0941 255 055, hoặc mua tại gian hàng QHUB HERBAL chính thức trên Shopee và TikTok Shop."),
       ("Quét mã vạch ra đúng tên là chắc chắn hàng thật chưa?", "Chưa. Mã vạch có thể bị in lại trên hộp giả. Hãy kiểm tra thêm số tự công bố, tên tổ chức chịu trách nhiệm, chất lượng in, túi lọc bên trong và quan trọng nhất là mua đúng kênh chính thức.")]),
'ca-gai-diep-ha-chau': dict(s='ca-gai-leo', N='Trà Cà Gai – Diệp Hạ Châu', kw='trà cà gai leo chính hãng',
  open="Chị Hạnh, 38 tuổi, kế toán ở Thủ Đức, đi siêu thị thấy cả một kệ “trà cà gai leo”: gói giấy, hộp nhựa, túi zip, giá từ vài chục đến vài trăm nghìn. Chồng chị hay đi tiếp khách nên chị muốn tìm một loại trà cà gai leo có nguồn gốc rõ ràng để anh uống thay nước. Vấn đề là chị không biết dựa vào đâu để tin.",
  close="Chị Hạnh chọn Trà Cà Gai – Diệp Hạ Châu sau khi đối chiếu được mã 8936244311522 và số 35/ANH KHOI/2026 với thông tin hãng công bố. Điều làm chị yên tâm nhất không phải lời quảng cáo, mà là việc mọi con số trên hộp đều tra lại được.",
  box="Hộp Trà Cà Gai – Diệp Hạ Châu chính hãng có nền xanh lá đậm, logo QHUB HERBAL và chữ ép nhũ vàng, tên trà in ở mặt trước, dòng “Trà thảo mộc túi lọc – Khối lượng tịnh 90 g – 30 túi × 3 g”. Mặt bên/mặt sau in thành phần, hướng dẫn pha, số tự công bố 35/ANH KHOI/2026, mã vạch 8936244311522, ngày sản xuất, hạn sử dụng và số chăm sóc khách hàng 0941 255 055.",
  confuse="“Trà cà gai leo” là tên gọi chung của rất nhiều sản phẩm từ nhiều cơ sở khác nhau, nên gõ cụm từ này lên mạng sẽ ra hàng trăm kết quả không cùng một nhà sản xuất. Sản phẩm của QHUB HERBAL có tên đầy đủ là Trà Cà Gai – Diệp Hạ Châu, công thức 6 vị với cà gai leo 40% và diệp hạ châu 15%, kèm xạ đen, an xoa, giảo cổ lam và cỏ ngọt. Một gói chỉ ghi “trà cà gai leo” mà không có đủ 6 vị, không có mã 8936244311522 thì không phải sản phẩm này – có thể là sản phẩm hợp pháp của hãng khác, nhưng không phải Trà Cà Gai – Diệp Hạ Châu của QHUB HERBAL.",
  extra="Một mẹo nhỏ: tỷ lệ cà gai leo 40% và diệp hạ châu 15% được ghi rõ trong thành phần trên nhãn. Hàng nhái thường chép tên vị nhưng bỏ sót tỷ lệ, hoặc liệt kê sai thứ tự. Đọc kỹ dòng thành phần là cách kiểm tra rẻ nhất mà nhiều người bỏ qua.",
  who="người hay ăn uống bên ngoài, tiếp khách, thức khuya, muốn một thức uống thảo mộc vị đắng nhẹ, hậu ngọt để uống thay nước",
  caution="Diệp hạ châu, giảo cổ lam có tính mát: người hay lạnh bụng nên dùng vừa phải. Phụ nữ có thai, cho con bú, người đang dùng thuốc hoặc có bệnh gan đang theo dõi nên hỏi ý kiến bác sĩ.",
  links=[('nhan-biet-ca-gai-leo-that-va-cay-giong', 'nhận biết cà gai leo thật'), ('diep-ha-chau-la-gi', 'diệp hạ châu là gì')],
  faq=[("Mã vạch Trà Cà Gai – Diệp Hạ Châu chính hãng là bao nhiêu?", "Mã vạch EAN-13 của Trà Cà Gai – Diệp Hạ Châu QHUB HERBAL là 8936244311522. Đầu 893 là mã Việt Nam do GS1 cấp, chữ số cuối 2 là số kiểm tra tính được từ 12 số trước."),
       ("Số tự công bố của trà cà gai leo QHUB HERBAL là gì?", "Số hồ sơ tự công bố là 35/ANH KHOI/2026, in trên hộp. Sản phẩm là thực phẩm thông thường tự công bố theo Nghị định 15/2018/NĐ-CP."),
       ("Trà cà gai leo QHUB HERBAL có những vị gì?", "6 vị: cà gai leo 40%, diệp hạ châu 15%, xạ đen, an xoa, giảo cổ lam và cỏ ngọt; không thêm đường, không lá chè, không caffeine."),
       ("Mua trà cà gai leo chính hãng QHUB HERBAL ở đâu?", "Tại website qhubherbal.com (105.000đ/hộp, mua 2 tặng 1), hotline/Zalo 0941 255 055, hoặc gian hàng QHUB HERBAL chính thức trên Shopee và TikTok Shop."),
       ("Trà cà gai leo nào cũng giống nhau phải không?", "Không. Mỗi hãng có công thức, nguyên liệu và nhà máy khác nhau. Muốn đúng sản phẩm của QHUB HERBAL, hãy đối chiếu tên đầy đủ, 6 vị trên nhãn, mã vạch 8936244311522 và số 35/ANH KHOI/2026.")]),
'xau-ho-tim-tam-sen': dict(s='xau-ho-tim', N='Trà Xấu Hổ Tím – Tâm Sen', kw='trà xấu hổ tím chính hãng',
  open="Minh, 29 tuổi, lập trình viên ở Đà Nẵng, hay làm việc đến khuya và muốn có một tách trà ấm không caffeine trước giờ đi ngủ. Một người đồng nghiệp gợi ý trà xấu hổ tím. Minh lên sàn tìm thì thấy có loại là cây xấu hổ phơi khô bán theo ký, có loại đóng túi lọc, có loại chỉ ghi “trà xấu hổ” mà không rõ hãng.",
  close="Minh đặt Trà Xấu Hổ Tím – Tâm Sen, kiểm tra đúng mã 8936244311539, số 28/ANH KHOI/2026 và đủ 6 vị trên nhãn. Giờ mỗi tối, tách trà ấm hương cúc là tín hiệu để anh gập máy tính lại.",
  box="Hộp Trà Xấu Hổ Tím – Tâm Sen chính hãng có nền tím, logo QHUB HERBAL và chữ ép nhũ vàng, tên trà ở mặt trước, dòng “Trà thảo mộc túi lọc – Khối lượng tịnh 90 g – 30 túi × 3 g”. Mặt bên/mặt sau in thành phần (xấu hổ tím 30%, tâm sen 10%, đinh lăng, lạc tiên, hoa cúc vàng, cỏ ngọt), hướng dẫn pha, số tự công bố 28/ANH KHOI/2026, mã vạch 8936244311539, NSX/HSD và số chăm sóc khách hàng 0941 255 055.",
  confuse="“Trà xấu hổ” hay “trà cây xấu hổ” là tên gọi chung: có nơi bán cây phơi khô, có nơi đóng túi lọc chỉ một vị. Trà Xấu Hổ Tím – Tâm Sen của QHUB HERBAL là công thức 6 vị, xấu hổ tím 30% làm chủ, tâm sen 10%, phối lạc tiên, đinh lăng, hoa cúc vàng và cỏ ngọt. Sản phẩm không có tâm sen, không có tỷ lệ ghi trên nhãn hoặc không có mã 8936244311539 thì không phải sản phẩm của QHUB HERBAL.",
  extra="Vì đây là trà hay được uống buổi tối, nhiều người mua theo thùng để dùng dài ngày. Khi nhận hàng số lượng lớn, hãy kiểm tra ngẫu nhiên vài hộp: mã vạch, số tự công bố và hạn sử dụng phải đồng nhất giữa các hộp cùng lô.",
  who="người làm việc trí óc, hay lo nghĩ, muốn một tách trà ấm không caffeine vào buổi tối như một nghi thức thư giãn",
  caution="Người dị ứng họ Cúc, người đang dùng thuốc ngủ hoặc thuốc an thần nên hỏi ý kiến bác sĩ trước khi dùng. Phụ nữ có thai, cho con bú nên hỏi bác sĩ.",
  links=[('lac-tien-la-gi', 'lạc tiên là gì'), ('tam-sen-la-gi', 'tâm sen là gì')],
  faq=[("Mã vạch Trà Xấu Hổ Tím – Tâm Sen chính hãng là bao nhiêu?", "Mã vạch EAN-13 của Trà Xấu Hổ Tím – Tâm Sen QHUB HERBAL là 8936244311539. Đầu 893 là mã Việt Nam; chữ số cuối 9 là số kiểm tra."),
       ("Số tự công bố của trà xấu hổ tím QHUB HERBAL là gì?", "Số hồ sơ tự công bố là 28/ANH KHOI/2026, in trên hộp; sản phẩm là thực phẩm thông thường tự công bố theo Nghị định 15/2018/NĐ-CP."),
       ("Trà xấu hổ tím QHUB HERBAL gồm những vị gì?", "6 vị: xấu hổ tím 30%, tâm sen 10%, đinh lăng, lạc tiên, hoa cúc vàng, cỏ ngọt; không thêm đường, không caffeine."),
       ("Mua trà xấu hổ tím chính hãng ở đâu?", "Tại website qhubherbal.com (105.000đ/hộp, mua 2 tặng 1), hotline/Zalo 0941 255 055 hoặc gian hàng QHUB HERBAL chính thức trên Shopee, TikTok Shop."),
       ("Cây xấu hổ phơi khô bán theo ký có phải là trà này không?", "Không. Đó là nguyên liệu đơn vị, không phải sản phẩm Trà Xấu Hổ Tím – Tâm Sen 6 vị đóng hộp 30 túi lọc của QHUB HERBAL.")]),
'ngay-dau-ve': dict(s='ngay-dau-ve', N='Trà Ngày Dâu Về', kw='trà Ngày Dâu Về chính hãng',
  open="Lan, 24 tuổi, nhân viên văn phòng ở Cầu Giấy, thấy một video giới thiệu Trà Ngày Dâu Về và muốn mua tặng em gái. Bấm vào bình luận, cô thấy vài tài khoản rao bán “hàng xách tay, giá rẻ hơn hãng”. Lan chột dạ: một hộp trà thảo mộc thì “xách tay” từ đâu?",
  close="Lan đặt hàng trực tiếp qua Zalo 0941 255 055, nhận hộp màu đỏ, đối chiếu đúng mã 8936244311560 và số 32/ANH KHOI/2026. Món quà nhỏ ấy giờ có thêm một điều quý: cô biết chắc nó đến từ đâu.",
  box="Hộp Trà Ngày Dâu Về chính hãng có nền đỏ, họa tiết và chữ ép nhũ vàng, tên “TRÀ NGÀY DÂU VỀ” ở mặt trước kèm câu “Thương em, thương đến mềm lòng”, dòng “Trà thảo mộc túi lọc – Khối lượng tịnh 90 g – 30 túi × 3 g”. Mặt bên/mặt sau in thành phần 8 vị, lưu ý đối tượng, số tự công bố 32/ANH KHOI/2026, mã vạch 8936244311560, NSX/HSD và số chăm sóc khách hàng 0941 255 055.",
  confuse="Ngày Dâu Về là tên riêng của QHUB HERBAL, nhưng sản phẩm hay được chia sẻ qua video ngắn nên dễ bị người bán không chính thức “mượn” hình ảnh để rao bán. Lời rao “hàng xách tay” với một sản phẩm sản xuất trong nước là dấu hiệu đáng ngờ. Trà Ngày Dâu Về chính hãng là công thức 8 vị: ích mẫu, mâm xôi, ngải cứu, cỏ máu, táo đỏ, gừng, cam thảo, thiên niên kiện. Thiếu vị, sai mã 8936244311560 hay sai số 32/ANH KHOI/2026 đều là dấu hiệu không phải hàng của QHUB HERBAL.",
  extra="Trà Ngày Dâu Về có lưu ý đối tượng rất rõ trên hộp (không dùng khi có thai, nghi có thai, cho con bú). Hộp giả thường in sơ sài, bỏ qua phần lưu ý này – đây là chi tiết dễ kiểm tra và rất quan trọng với người dùng.",
  who="phụ nữ trưởng thành thích vị ấm của gừng, táo đỏ, muốn một tách trà thảo mộc ấm áp, hoặc người muốn tặng quà cho chị em",
  caution="Không dùng khi có thai, nghi có thai hoặc cho con bú. Người tăng huyết áp, bệnh tim, gan, thận, người ra kinh nhiều hoặc đang dùng thuốc (nhất là thuốc chống đông) nên hỏi ý kiến bác sĩ.",
  links=[('mua-tra-ngay-dau-ve-chinh-hang', 'mua Trà Ngày Dâu Về chính hãng ở đâu'), ('ich-mau-la-gi', 'ích mẫu là gì')],
  faq=[("Mã vạch Trà Ngày Dâu Về chính hãng là bao nhiêu?", "Mã vạch EAN-13 của Trà Ngày Dâu Về QHUB HERBAL là 8936244311560. Đầu 893 là mã Việt Nam; chữ số cuối 0 là số kiểm tra."),
       ("Số tự công bố Trà Ngày Dâu Về là gì?", "Số hồ sơ tự công bố là 32/ANH KHOI/2026, in trên hộp; sản phẩm là thực phẩm thông thường tự công bố theo Nghị định 15/2018/NĐ-CP."),
       ("Trà Ngày Dâu Về có những vị gì?", "8 vị: ích mẫu, mâm xôi, ngải cứu, cỏ máu, táo đỏ, gừng, cam thảo, thiên niên kiện; không thêm đường, không caffeine."),
       ("Trà Ngày Dâu Về có hàng xách tay không?", "Không. Đây là sản phẩm sản xuất trong nước, phân phối qua website qhubherbal.com, hotline/Zalo 0941 255 055 và gian hàng QHUB HERBAL chính thức trên Shopee, TikTok Shop. Lời rao “xách tay” là dấu hiệu nên cảnh giác."),
       ("Ai không nên dùng Trà Ngày Dâu Về?", "Phụ nữ có thai, nghi có thai, cho con bú không dùng. Người có bệnh tim mạch, gan, thận, ra kinh nhiều hoặc đang dùng thuốc chống đông nên hỏi bác sĩ trước.")]),
'la-oi-mix-la-sen': dict(s='la-oi', N='Trà Lá Ổi Mix Lá Sen', kw='trà lá ổi, trà búp ổi chính hãng',
  open="Cô Thu, 52 tuổi, nội trợ ở Biên Hòa, nghe hàng xóm khen trà búp ổi nên lên mạng tìm mua. Kết quả hiện ra đủ loại: búp ổi sấy khô đóng túi nilon, trà lá ổi túi lọc, trà lá ổi kèm những lời hứa hẹn nghe rất kêu. Cô Thu chỉ muốn một loại trà có nhãn mác đàng hoàng, uống sau bữa cơm cho dễ chịu.",
  close="Cô Thu chọn Trà Lá Ổi Mix Lá Sen vì nhãn ghi rõ lá ổi 50%, lá sen 20%, mã 8936244311546 và số 46/ANH KHOI/2026 – và vì hãng không hứa hẹn những điều quá đà. Với cô, một hộp trà thật thà đáng tin hơn mọi lời quảng cáo.",
  box="Hộp Trà Lá Ổi Mix Lá Sen chính hãng có nền xanh lá non, logo QHUB HERBAL và chữ ép nhũ vàng, tên trà ở mặt trước, dòng “Trà thảo mộc túi lọc – Khối lượng tịnh 90 g – 30 túi × 3 g”. Mặt bên/mặt sau in thành phần (lá ổi 50%, lá sen 20%, giảo cổ lam, gạo lứt, cỏ ngọt), hướng dẫn pha, số tự công bố 46/ANH KHOI/2026, mã vạch 8936244311546, NSX/HSD và số chăm sóc khách hàng 0941 255 055.",
  confuse="“Trà lá ổi”, “trà búp ổi” là tên gọi chung của rất nhiều sản phẩm, từ búp ổi sấy bán theo cân đến các loại túi lọc một vị. Sản phẩm của QHUB HERBAL có tên Trà Lá Ổi Mix Lá Sen, dùng búp và lá ổi non (50%) phối lá sen (20%), giảo cổ lam, gạo lứt rang và cỏ ngọt. Hãy đặc biệt cảnh giác với những trang hứa hẹn “vóc dáng thần tốc”: QHUB HERBAL không hứa hẹn tác dụng về cân nặng cho trà này, nên một trang bán hàng gắn tên QHUB HERBAL với lời hứa như vậy là không đúng thông tin của hãng.",
  extra="Người tìm “trà búp ổi chính hãng” thường muốn biết có đúng là búp ổi non hay không. Trên nhãn hàng thật, lá ổi đứng đầu danh sách thành phần với tỷ lệ 50% – theo quy định ghi nhãn, thành phần được liệt kê theo thứ tự khối lượng giảm dần, nên vị đứng đầu là vị chiếm nhiều nhất.",
  who="người hay ăn tiệc, ăn ngoài, thích vị thanh hơi chát của búp ổi và hương lá sen, muốn một thức uống thảo mộc sau bữa ăn",
  caution="Lá ổi có tính làm se: người hay táo bón nên dùng vừa phải hoặc tạm ngưng. Phụ nữ có thai, cho con bú, người đang dùng thuốc nên hỏi ý kiến bác sĩ.",
  links=[('la-oi-la-gi', 'lá ổi là gì'), ('la-sen-la-gi', 'lá sen là gì')],
  faq=[("Mã vạch trà lá ổi QHUB HERBAL chính hãng là bao nhiêu?", "Mã vạch EAN-13 của Trà Lá Ổi Mix Lá Sen QHUB HERBAL là 8936244311546. Đầu 893 là mã Việt Nam; chữ số cuối 6 là số kiểm tra."),
       ("Số tự công bố trà lá ổi QHUB HERBAL là gì?", "Số hồ sơ tự công bố là 46/ANH KHOI/2026, in trên hộp; sản phẩm là thực phẩm thông thường tự công bố theo Nghị định 15/2018/NĐ-CP."),
       ("Trà búp ổi QHUB HERBAL có những vị gì?", "5 vị: lá ổi (búp ổi non) 50%, lá sen 20%, giảo cổ lam, gạo lứt rang, cỏ ngọt; không thêm đường, không caffeine."),
       ("Trà lá ổi QHUB HERBAL có giúp giảm cân không?", "Không. QHUB HERBAL không hứa hẹn tác dụng về cân nặng cho trà này. Đây là thức uống thảo mộc thanh mát dùng hằng ngày; cân nặng phụ thuộc chế độ ăn, vận động và tư vấn của bác sĩ."),
       ("Mua trà lá ổi chính hãng ở đâu?", "Tại website qhubherbal.com (105.000đ/hộp, mua 2 tặng 1), hotline/Zalo 0941 255 055 hoặc gian hàng QHUB HERBAL chính thức trên Shopee, TikTok Shop.")]),
'duong-tam-an': dict(s='duong-tam-an', N='Trà Dưỡng Tâm An', kw='trà Dưỡng Tâm An chính hãng',
  open="Ngọc, 33 tuổi, trưởng nhóm marketing ở quận 3, được bạn tặng một hộp Trà Dưỡng Tâm An và rất thích vị cúc dịu của nó. Khi muốn mua thêm, cô thấy trên sàn có shop bán rẻ hơn hẳn nhưng ảnh sản phẩm mờ, tên shop lạ. Ngọc tự hỏi: rẻ hơn thì có sao không?",
  close="Ngọc quyết định mua qua website, nhận hộp hồng đúng mã 8936244311577 và số 36/ANH KHOI/2026. Cô nói vui: “Trà tên là Dưỡng Tâm An, thì mua cũng phải được an tâm đã.”",
  box="Hộp Trà Dưỡng Tâm An chính hãng có nền hồng, logo QHUB HERBAL và chữ ép nhũ vàng, tên trà ở mặt trước, dòng “Trà thảo mộc túi lọc – Khối lượng tịnh 90 g – 30 túi × 3 g”. Mặt bên/mặt sau in thành phần (lạc tiên, tâm sen, đinh lăng, hoa cúc), hướng dẫn pha, số tự công bố 36/ANH KHOI/2026, mã vạch 8936244311577, NSX/HSD và số chăm sóc khách hàng 0941 255 055.",
  confuse="Dưỡng Tâm An là công thức 4 vị gọn gàng nhất của QHUB HERBAL: lạc tiên, tâm sen, đinh lăng và hoa cúc. Vì ít vị nên có người lầm tưởng “trà nào có lạc tiên, tâm sen cũng như nhau”. Thực tế mỗi hãng có tỷ lệ, nguồn nguyên liệu và nhà máy khác nhau. Nếu hộp ghi thêm vị lạ, thiếu một trong bốn vị, hoặc không có mã 8936244311577 thì không phải Trà Dưỡng Tâm An của QHUB HERBAL.",
  extra="Giá rẻ bất thường là lời cảnh báo đầu tiên. Giá bán tại website là 105.000đ/hộp, mua 2 tặng 1; một shop bán thấp hơn nhiều mà không phải chương trình của hãng thì nên hỏi lại qua Zalo 0941 255 055 trước khi đặt.",
  who="người hay căng thẳng vì công việc, thích hương hoa cúc dịu, muốn một tách trà thảo mộc thanh nhẹ không caffeine vào buổi chiều tối",
  caution="Người dị ứng họ Cúc, người đang dùng thuốc ngủ hoặc thuốc an thần nên hỏi ý kiến bác sĩ trước khi dùng. Phụ nữ có thai, cho con bú nên hỏi bác sĩ.",
  links=[('mua-tra-duong-tam-an-chinh-hang', 'mua Trà Dưỡng Tâm An chính hãng ở đâu'), ('dinh-lang-la-gi', 'đinh lăng là gì')],
  faq=[("Mã vạch Trà Dưỡng Tâm An chính hãng là bao nhiêu?", "Mã vạch EAN-13 của Trà Dưỡng Tâm An QHUB HERBAL là 8936244311577. Đầu 893 là mã Việt Nam; chữ số cuối 7 là số kiểm tra."),
       ("Số tự công bố Trà Dưỡng Tâm An là gì?", "Số hồ sơ tự công bố là 36/ANH KHOI/2026, in trên hộp; sản phẩm là thực phẩm thông thường tự công bố theo Nghị định 15/2018/NĐ-CP."),
       ("Trà Dưỡng Tâm An gồm những vị gì?", "4 vị: lạc tiên, tâm sen, đinh lăng, hoa cúc; không thêm đường, không caffeine."),
       ("Vì sao có shop bán Trà Dưỡng Tâm An rẻ hơn nhiều?", "Giá tại website là 105.000đ/hộp (mua 2 tặng 1). Shop bán thấp bất thường mà không thuộc chương trình của hãng thì nên nhắn Zalo 0941 255 055 để xác nhận trước khi mua."),
       ("Mua Trà Dưỡng Tâm An chính hãng ở đâu?", "Website qhubherbal.com, hotline/Zalo 0941 255 055 hoặc gian hàng QHUB HERBAL chính thức trên Shopee và TikTok Shop.")]),
'duong-nhan': dict(s='duong-nhan', N='Trà Dưỡng Nhan', kw='trà Dưỡng Nhan chính hãng',
  open="Vy, 27 tuổi, thiết kế đồ họa ở Hải Phòng, mê các loại trà hoa. Gõ “trà dưỡng nhan”, cô thấy hàng loạt túi “chè dưỡng nhan” tự trộn, ảnh đẹp nhưng không nhãn mác, không hạn dùng. Cô muốn một hộp trà hoa thơm để uống mỗi chiều ở văn phòng, nhưng phải là thứ cô biết rõ ai làm ra.",
  close="Vy chọn Trà Dưỡng Nhan, đối chiếu đúng mã 8936244311836 và số 39/ANH KHOI/2026. Mỗi chiều, chiếc túi lọc hương hồng, hương nhài trong cốc nước nóng là mười phút cô dành riêng cho mình.",
  box="Hộp Trà Dưỡng Nhan chính hãng có nền hồng đất (san hô trầm), logo QHUB HERBAL và chữ ép nhũ vàng, tên trà ở mặt trước, dòng “Trà thảo mộc túi lọc – Khối lượng tịnh 90 g – 30 túi × 3 g”. Mặt bên/mặt sau in thành phần 9 vị, hướng dẫn pha, lưu ý đối tượng, số tự công bố 39/ANH KHOI/2026, mã vạch 8936244311836, NSX/HSD và số chăm sóc khách hàng 0941 255 055.",
  confuse="“Trà dưỡng nhan” hay “chè dưỡng nhan” là tên gọi chung của cả một nhóm món trà hoa, chè hạt mà nhiều nơi tự phối trộn. Trà Dưỡng Nhan của QHUB HERBAL là trà túi lọc đóng hộp, công thức 9 vị: lá sen, tía tô, hoa hồng, hoa nhài, hoa cúc, táo đỏ, kỷ tử, đông trùng hạ thảo và cỏ ngọt. Một túi trà trộn tự do, không nhãn, không mã 8936244311836 thì không phải sản phẩm của QHUB HERBAL. Lưu ý thêm: hãng không hứa hẹn trắng da, đẹp da hay chống lão hóa cho trà này – trang nào gắn tên QHUB HERBAL với những lời hứa đó là không đúng thông tin của hãng.",
  extra="Trà Dưỡng Nhan là sản phẩm mới nhất của QHUB HERBAL, mã vạch có phần cuối khác các vị ra mắt trước (…11836 thay vì …1152x – …1157x). Đây là điều bình thường: mã sản phẩm được cấp theo thời điểm đăng ký, không phải dấu hiệu bất thường.",
  who="người yêu hương hoa, muốn một tách trà thơm dịu, hậu ngọt tự nhiên, uống nóng hay để mát đều ngon",
  caution="Người dị ứng phấn hoa, họ Cúc nên thử lượng nhỏ trước. Người dùng thuốc chống đông (warfarin) nên hỏi bác sĩ vì kỷ tử có thể tương tác. Phụ nữ có thai, cho con bú nên hỏi bác sĩ.",
  links=[('ky-tu-la-gi', 'kỷ tử là gì'), ('che-duong-nhan-la-gi', 'chè dưỡng nhan là gì')],
  faq=[("Mã vạch Trà Dưỡng Nhan chính hãng là bao nhiêu?", "Mã vạch EAN-13 của Trà Dưỡng Nhan QHUB HERBAL là 8936244311836. Đầu 893 là mã Việt Nam; chữ số cuối 6 là số kiểm tra."),
       ("Số tự công bố Trà Dưỡng Nhan là gì?", "Số hồ sơ tự công bố là 39/ANH KHOI/2026, in trên hộp; sản phẩm là thực phẩm thông thường tự công bố theo Nghị định 15/2018/NĐ-CP."),
       ("Trà Dưỡng Nhan QHUB HERBAL có những vị gì?", "9 vị: lá sen, tía tô, hoa hồng, hoa nhài, hoa cúc, táo đỏ, kỷ tử, đông trùng hạ thảo, cỏ ngọt; không thêm đường, không caffeine."),
       ("Chè dưỡng nhan tự trộn có phải Trà Dưỡng Nhan QHUB HERBAL không?", "Không. Trà Dưỡng Nhan QHUB HERBAL là trà túi lọc đóng hộp 30 túi × 3 g, có số tự công bố 39/ANH KHOI/2026 và mã vạch 8936244311836."),
       ("Mua Trà Dưỡng Nhan chính hãng ở đâu?", "Website qhubherbal.com (105.000đ/hộp, mua 2 tặng 1), hotline/Zalo 0941 255 055 hoặc gian hàng QHUB HERBAL chính thức trên Shopee và TikTok Shop.")]),
}

def article(slug):
    p, x = P[slug], X[slug]
    g, t, N = p['gtin'], p['tcb'], x['N']
    steps, c = check_steps(g)
    ings = p['ingredients_text']
    links = ' và '.join(f"[{a}](/kien-thuc/{u}/)" for u, a in x['links'])
    title = f"{N} chính hãng: cách nhận biết bằng mã vạch {g}"
    seo = f"{N} chính hãng: nhận biết bằng mã vạch"
    desc = f"Cách nhận biết {N} chính hãng: mã vạch {g}, số tự công bố {t}, nhãn hộp, túi lọc và kênh mua chính thức của QHUB HERBAL."
    fm = "+++\n" + f"title: {title}\nseo_title: {seo}\ndesc: {desc}\n" + "\n".join(f"- {q} :: {a}" for q, a in x['faq']) + "\n+++\n"
    body = f"""{x['open']}

Câu trả lời ngắn cho câu hỏi “làm sao biết {N} là chính hãng?” nằm ngay trên hộp trà. Bài này hướng dẫn từng bước, từ đọc mã vạch, tự tính số kiểm tra, đến đối chiếu số tự công bố và chọn đúng nơi bán.

## {N} chính hãng nhận biết thế nào?

**{N} chính hãng có mã vạch EAN-13 là {g} và số hồ sơ tự công bố {t}, do CÔNG TY TNHH QHUB COMMERCE (thương hiệu QHUB HERBAL) chịu trách nhiệm.** Hộp chuẩn gồm 30 túi lọc × 3 g (khối lượng tịnh 90 g), thành phần ghi trên nhãn: {ings} Sản phẩm được bán chính thức tại website qhubherbal.com, qua hotline/Zalo {S['hotline']} và gian hàng QHUB HERBAL chính thức trên Shopee, TikTok Shop.

Nói gọn, một hộp {N} chính hãng phải khớp cùng lúc năm điều:

| Lớp kiểm tra | Thông tin đúng của {N} | Cách kiểm tra |
|---|---|---|
| Mã vạch | {g} | Đọc dãy số dưới vạch, tự tính số kiểm tra, quét bằng điện thoại |
| Số tự công bố | {t} | Đọc trên hộp, đối chiếu thông tin hãng công bố |
| Tổ chức chịu trách nhiệm | CÔNG TY TNHH QHUB COMMERCE – MST {S['mst']} | Đọc nhãn mặt sau/mặt bên |
| Quy cách, thành phần | 30 túi × 3 g; {ings.rstrip('.')} | So từng vị, từng tỷ lệ trên nhãn |
| Nơi mua | qhubherbal.com, {S['hotline']}, gian hàng chính thức trên Shopee, TikTok Shop | Kiểm tra tên shop, xác nhận qua Zalo khi nghi ngờ |

Chỉ cần một lớp lệch, bạn nên dừng lại hỏi hãng trước khi dùng.

## Vì sao người mua {N} cần biết cách kiểm tra?

{x['confuse']}

Hàng giả, hàng nhái không chỉ là chuyện của mỹ phẩm hay sữa. Báo chí đã nhiều lần phản ánh tình trạng cơ sở làm ăn bất chính thu gom vỏ bao bì thật rồi trà trộn ruột giả, in cả tem và mã QR giả để tạo lòng tin. Với một hộp trà thảo mộc, rủi ro không chỉ là mất tiền: bạn không biết thứ mình pha mỗi ngày được làm từ nguyên liệu gì, ở đâu, có được kiểm soát an toàn thực phẩm hay không.

{x['extra']}

## Giải mã dãy số {g} trên hộp {N}

Mã vạch trên hộp {N} là loại **EAN-13** – dãy 13 chữ số, loại mã vạch phổ biến nhất trên hàng tiêu dùng tại Việt Nam. Theo quy định quản lý mã số mã vạch, mã quốc gia là ba chữ số đầu do tổ chức GS1 cấp cho quốc gia thành viên, và **mã quốc gia của Việt Nam là 893**. Ngay sau đó là mã doanh nghiệp (dài từ bốn đến bảy chữ số tùy loại mã được cấp), rồi đến mã sản phẩm do doanh nghiệp tự đặt, và cuối cùng là **một chữ số kiểm tra**.

Áp vào {N}:

- **893** – mã quốc gia Việt Nam. Nếu hộp bạn cầm in đầu số khác (ví dụ 690–695 là mã của Trung Quốc), đó chắc chắn không phải {N} của QHUB HERBAL.
- **6244311…** – phần mã doanh nghiệp và mã sản phẩm. Cả 7 vị trà QHUB HERBAL đều dùng chung phần đầu **8936244311**; chỉ ba chữ số cuối khác nhau theo từng vị. Đây là “dấu vân tay” dễ nhớ: một hộp tự nhận là QHUB HERBAL mà không bắt đầu bằng 8936244311 thì cần nghi ngờ ngay.
- **{g[-1]}** – số kiểm tra, tính được từ 12 chữ số đứng trước.

Bảng tra nhanh mã vạch của cả bộ sản phẩm, để bạn đối chiếu khi mua nhiều vị:

| Sản phẩm | Mã vạch | Số tự công bố |
|---|---|---|
""" + "".join(f"| {q['name']} | {q['gtin']} | {q['tcb']} |\n" for q in data.PRODUCTS) + f"""
## Tự tính số kiểm tra của mã {g} trong 30 giây

Số kiểm tra là chữ số thứ 13, được tính từ 12 chữ số trước theo một công thức cố định; máy quét trong siêu thị cũng dùng đúng công thức này để phát hiện mã in sai. Bạn có thể tự làm bằng máy tính trên điện thoại:

{steps}
Kết quả tính ra **{c}**, trùng với chữ số cuối in trên hộp {N} chính hãng. Nếu bạn tính ra một số khác với số in trên hộp đang cầm, mã đó được in sai hoặc bịa ra – đừng dùng sản phẩm, hãy liên hệ hãng.

Cần nói rõ giới hạn của phép thử này: số kiểm tra đúng chỉ chứng minh dãy số được tạo đúng quy tắc. Kẻ làm giả hoàn toàn có thể chép nguyên mã thật lên hộp giả. Vì vậy phép tính là bước loại trừ nhanh những hộp in mã bừa, chứ không phải bước kết luận cuối cùng.

## Quét mã vạch {N} bằng điện thoại: thấy gì, hiểu thế nào?

Có hai cách phổ biến:

1. **Ứng dụng quét mã vạch** (iCheck hoặc ứng dụng tương tự): mở camera quét mã {g}. Ứng dụng sẽ hiển thị quốc gia đăng ký mã và, nếu có dữ liệu, thông tin sản phẩm, doanh nghiệp.
2. **Tra cứu trên hệ thống của GS1 Việt Nam**: nhập đủ 13 số để xem thông tin doanh nghiệp đăng ký mã và tình trạng của mã.

Hai điều nhiều người hiểu nhầm:

- **Ứng dụng không hiện thông tin chưa chắc là hàng giả.** Các ứng dụng chủ yếu “đọc hộ” dữ liệu do doanh nghiệp cung cấp; doanh nghiệp không đưa dữ liệu lên ứng dụng thì ứng dụng không có gì để hiện, điều đó không đồng nghĩa với sản phẩm giả.
- **Ứng dụng hiện đúng tên cũng chưa chắc là hàng thật.** Quét một mã thật in trên hộp giả vẫn ra thông tin thật.

Cách dùng thông minh nhất: coi kết quả quét là một mảnh ghép, rồi so với bảng mã ở trên và các lớp kiểm tra tiếp theo.

## Vì sao mã vạch đúng vẫn chưa đủ để kết luận hàng thật?

Nhiều tư vấn pháp lý lưu ý rằng kiểm tra mã vạch chỉ là phương pháp tương đối, cần kết hợp với kiểm tra bao bì, mua ở nơi uy tín và chính sách đổi trả rõ ràng. Mã số mã vạch giống như “chứng minh thư” của sản phẩm – nó định danh, giúp quản lý, nhưng bản thân nó dễ bị sao chép. Báo chí cũng ghi nhận tình trạng mã số mã vạch bị lợi dụng để hợp thức hóa hàng không rõ nguồn gốc.

Vì thế, với {N}, hãy kiểm tra thêm bốn lớp còn lại.

### Lớp 2: số tự công bố {t}

{N} là **thực phẩm thông thường**, được tự công bố theo Nghị định 15/2018/NĐ-CP – cơ chế dành cho thực phẩm đã qua chế biến bao gói sẵn. Doanh nghiệp tự công bố sản phẩm trên trang thông tin của mình hoặc niêm yết tại trụ sở và nộp hồ sơ tới cơ quan quản lý; cơ quan tiếp nhận lưu hồ sơ và đăng tải tên tổ chức, tên sản phẩm tự công bố. Ngay sau khi tự công bố, tổ chức được quyền sản xuất, kinh doanh và **chịu trách nhiệm hoàn toàn về an toàn của sản phẩm**.

Số hồ sơ của {N} là **{t}**. Hãy đọc kỹ con số này trên hộp: hộp giả thường in thiếu, in sai năm hoặc dùng số của sản phẩm khác. Lưu ý: tự công bố không phải là “Bộ Y tế cấp phép”. Trang bán hàng nào ghi “được Bộ Y tế chứng nhận” cho {N} là ghi sai bản chất hồ sơ.

### Lớp 3: nhãn và bao bì

{x['box']}

Bao bì thật có thiết kế rõ nét, thông tin đầy đủ, in chính xác, không mờ nhòe; hàng giả thường dùng vật liệu rẻ, in ẩu, thông tin sai lệch hoặc thiếu chi tiết quan trọng. Với {N}, hãy chú ý ba điểm: phần ép nhũ vàng sắc cạnh, không bong tróc; chữ tiếng Việt có dấu đầy đủ, không lỗi chính tả; ngày sản xuất và hạn sử dụng in rõ, hạn dùng 24 tháng tính từ ngày sản xuất.

### Lớp 4: túi lọc và cảm quan khi pha

Mở hộp, bạn thấy các túi lọc được đóng gói đồng đều, mỗi túi 3 g. Pha 1 túi với khoảng 200 ml nước sôi 95–100°C, đậy nắp 5 phút. Vị của {N} chính hãng được hãng mô tả là: *{p['flavor'].lower()}*. Trà không thêm đường, không lá chè, không caffeine – nếu nước trà ngọt gắt như có đường, có mùi hương liệu nồng hoặc mùi ẩm mốc, hãy ngừng dùng và báo hãng.

### Lớp 5: nơi mua

Đây là lớp quan trọng nhất, vì nó chặn rủi ro từ đầu. Mua đúng kênh chính thức thì bốn lớp kia chỉ còn là bước xác nhận.

## Mua {N} chính hãng ở đâu?

| Kênh | Thông tin | Ưu đãi |
|---|---|---|
| Website | qhubherbal.com | Giá niêm yết {vnd(S['price_list'])}, giá bán {vnd(S['price_sale'])}/hộp; mua 2 tặng 1 (trả {vnd(S['price_sale'] * 2)} nhận 3 hộp), hộp tặng tự chọn vị |
| Hotline/Zalo | {S['hotline']} | Đặt hàng, tư vấn, xác nhận gian hàng khi nghi ngờ |
| Shopee | Gian hàng QHUB HERBAL chính thức (shopee.vn/qhubherbal) | Mua 3 tặng 1, giá theo giỏ hàng trên sàn |
| TikTok Shop | Gian hàng QHUB HERBAL chính thức (@qhubherbal.com) | Mua 3 tặng 1, giá theo giỏ hàng trên sàn |

Một vài nguyên tắc khi mua online:

- **Kiểm tra đúng tên gian hàng**, đừng chỉ nhìn ảnh sản phẩm. Ảnh có thể bị sao chép.
- **Cảnh giác với giá rẻ bất thường** hoặc lời rao “hàng xách tay”, “hàng thanh lý” cho một sản phẩm sản xuất trong nước.
- **Đọc nhận xét của người mua trước**; những phản hồi như “không đúng mô tả”, “mùi lạ” là dấu hiệu cảnh báo.
- **Không chắc thì hỏi**: nhắn tên shop và ảnh sản phẩm vào Zalo {S['hotline']} để được xác nhận.

## Nghi mua phải {N} không chính hãng thì làm gì?

1. **Ngừng dùng** sản phẩm đáng ngờ.
2. **Chụp ảnh** mặt trước, mặt có mã vạch, số tự công bố, ngày sản xuất – hạn sử dụng, túi lọc bên trong.
3. **Giữ lại** hóa đơn, tin nhắn đặt hàng, đường link gian hàng.
4. **Gửi thông tin** cho QHUB HERBAL qua Zalo {S['hotline']} để đối chiếu.
5. Nếu mua trên sàn, **gửi yêu cầu trả hàng/hoàn tiền** trong thời hạn của sàn và phản ánh gian hàng vi phạm.

Luật Bảo vệ quyền lợi người tiêu dùng năm 2023 (hiệu lực từ 01/7/2024) bảo đảm quyền được cung cấp thông tin chính xác và quyền khiếu nại, kể cả với giao dịch trên không gian mạng – lưu đầy đủ chứng từ là cách tự bảo vệ hiệu quả nhất.

## {N} hợp với ai?

{N} hợp với {x['who']}. Công thức: {p['formula']} Các mô tả công năng là của **từng vị thảo mộc** theo quan niệm phương Đông, không phải lời hứa về công dụng của sản phẩm.

**Lưu ý khi dùng:** {x['caution']}

Muốn tìm hiểu sâu hơn về nguyên liệu, bạn có thể đọc thêm {links}.

[[buy:{slug}]]

## Checklist 1 phút trước khi dùng {N}

- ☐ Mã vạch là **{g}**, bắt đầu bằng 8936244311
- ☐ Tự tính số kiểm tra ra **{c}**
- ☐ Số tự công bố **{t}**
- ☐ Tổ chức chịu trách nhiệm: **CÔNG TY TNHH QHUB COMMERCE**
- ☐ 30 túi × 3 g, đủ thành phần: {ings.rstrip('.')}
- ☐ NSX/HSD rõ ràng, còn hạn
- ☐ Mua tại qhubherbal.com, {S['hotline']} hoặc gian hàng QHUB HERBAL chính thức

Đủ 7 ô là bạn có thể yên tâm pha tách trà đầu tiên. Muốn đối chiếu nhanh hơn, hãy nhập 13 số mã vạch vào trang [Kiểm tra hàng QHUB HERBAL chính hãng](/chinh-hang/) – trang sẽ báo mã có hợp lệ và thuộc vị trà nào.

## Lời kết

{x['close']}

Mua đúng hàng không cần may mắn – chỉ cần biết nhìn vào đâu. Mã vạch {g}, số {t} và một kênh mua rõ ràng là đủ để bạn chọn {N} một cách chắc chắn.

*Thông tin mang tính tham khảo; công năng nêu trong bài là của từng vị thảo mộc theo quan niệm phương Đông.*

*Nhân vật trong bài là nhân vật minh họa.*
"""
    stub = f"""+++
slug: {x['s'] and 'tra-' + x['s'] + '-chinh-hang-ma-vach'}
title: {title}
desc: {desc}
cat: san-pham
products: {slug}
date: 2026-12-31
+++
Hướng dẫn nhận biết {N} chính hãng qua mã vạch {g}, số tự công bố {t} và kênh mua chính thức.

[[buy:{slug}]]
"""
    return 'tra-' + x['s'] + '-chinh-hang-ma-vach', fm + body, stub

if __name__ == '__main__':
    stubs = []
    for slug in ['nam-vuong', 'ca-gai-diep-ha-chau', 'xau-ho-tim-tam-sen', 'ngay-dau-ve', 'la-oi-mix-la-sen', 'duong-tam-an', 'duong-nhan']:
        s, txt, stub = article(slug)
        open(f'content/long/{s}.md', 'w', encoding='utf-8').write(txt)
        stubs.append(stub)
        print(s, len(txt.split('+++')[-1].split()))
    open('content/posts/60-chinh-hang.md', 'w', encoding='utf-8').write('\n'.join(stubs))
