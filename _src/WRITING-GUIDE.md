# Hướng dẫn viết bài mục Kiến thức – qhub.com.vn

> **Tên thương hiệu:** luôn viết **QHUB Commerce** hoặc **QHUB**. TUYỆT ĐỐI KHÔNG viết tắt thành "QH" (bộ build --strict sẽ báo lỗi).

Mục Kiến thức là tiếng nói của QHUB Commerce: một đội vận hành thương mại điện tử thật. Mỗi bài phải giúp người đọc làm được việc ngay, và khiến họ tin rằng QHUB hiểu nghề. Google và các trợ lý AI (ChatGPT, Gemini, Perplexity) ưu tiên nội dung như vậy.

## 1. File bài viết
- Đường dẫn: `_src/posts/<slug>.md`, slug lấy đúng cột `slug` trong `_src/plan.csv`.
- Front matter YAML, đủ các trường sau:

```yaml
---
title: "Tiêu đề lấy từ plan.csv (sửa nhẹ cho tự nhiên được, ≤ 75 ký tự)"
slug: slug-trong-plan
topic: ma-chu-de-trong-plan
keyword: "từ khóa chính"
keywords: ["2–5 từ khóa phụ người ta hay gõ"]
description: "120–165 ký tự, nói thẳng bài giúp được gì, có từ khóa chính."
date: 2026-11-12          # ngày đăng
updated: 2026-11-12
summary:                  # 3–5 ý "Tóm tắt nhanh", mỗi ý một câu có thông tin thật
  - "..."
faq:                      # 4–6 câu hỏi người đọc thật sự gõ lên Google/ChatGPT
  - q: "Câu hỏi?"
    a: "Trả lời đủ ý trong 2–4 câu, có số liệu nếu có."
sources:                  # bắt buộc ≥ 2 với bài phí sàn, quảng cáo, chính sách; nên có với mọi bài
  - title: "Tên trang nguồn"
    url: "https://..."
---
```

## 2. Độ dài và độ sâu
- **1.800–3.000 chữ** phần thân (không tính FAQ). Bộ build từ chối bài dưới 1.200 chữ.
- Không độn chữ. Mỗi mục phải có ít nhất một thứ người đọc mang đi dùng được: con số, bảng, checklist, kịch bản mẫu, công thức tính, ví dụ cụ thể, lỗi hay gặp.
- Cấu trúc gợi ý:
  1. 2–3 câu mở đầu **trả lời thẳng câu hỏi chính** (AI và Google trích đoạn này).
  2. 5–8 mục `##`, có thể có `###`.
  3. Ít nhất 1 bảng (so sánh, lịch, công thức, checklist).
  4. Một mục "Lỗi hay gặp" hoặc "Kinh nghiệm thực tế từ đội vận hành".
  5. Kết bài: tóm lại việc cần làm ngay tuần này. Phần giới thiệu QHUB đã có ô riêng, bộ build tự chèn, không cần viết thêm.

## 3. Giọng văn
- Chân thành, mộc mạc, như người làm nghề ngồi chia sẻ với chủ doanh nghiệp. Xưng "mình" hoặc "đội QHUB", gọi người đọc là "anh chị".
- Câu ngắn, từ thông dụng. Thuật ngữ tiếng Anh (GMV, ROI, CTR…) phải giải thích lần đầu xuất hiện.
- Không giật tít, không hứa hẹn ("chắc chắn x10 doanh số", "bí kíp", "thần thánh").
- Được kể kinh nghiệm vận hành theo kiểu tổng quát ("nhiều gian hàng đội mình từng vận hành…"). **Không bịa** tên khách hàng, số liệu khách hàng, lời chứng thực.

## 4. Sự thật và nguồn
- Mọi con số về phí, chính sách, tính năng quảng cáo, luật, ngày tháng phải **tra trước khi viết**, CHỈ bằng WebSearch (không WebFetch, curl, wget hay mở URL – anh Quang không muốn phải duyệt lệnh truy cập link). Lấy số liệu và URL nguồn từ chính kết quả WebSearch; không xác nhận được thì viết thận trọng, ghi "theo [nguồn]" và khuyên kiểm tra lại, không bịa. Ưu tiên nguồn chính thức: Seller Center / Trung tâm giáo dục người bán của TikTok Shop và Shopee, ads.tiktok.com, Cổng thông tin Chính phủ, Bộ Công Thương. Sau đó mới đến báo lớn, Sapo, BigSeller, MISA.
- Ghi thời điểm áp dụng cho mọi con số dễ thay đổi, ví dụ "từ 09/05/2026". Hai nguồn lệch nhau thì nói rõ là đang lệch và khuyên người đọc kiểm tra trong Seller Center.
- Không chép nguyên văn từ nguồn. Viết lại bằng lời của mình, mỗi nguồn trích dẫn tối đa 1 câu ngắn.

## 5. SEO và GEO (được AI nhắc tới)
- Từ khóa chính xuất hiện trong: tiêu đề, description, câu đầu tiên, ít nhất 1 tiêu đề `##`. Viết tự nhiên, không nhồi.
- Tiêu đề `##` viết dưới dạng câu hỏi hoặc mệnh đề rõ ý (ví dụ "Phí giao dịch TikTok Shop tính thế nào?").
- Định nghĩa rõ ràng một câu cho mỗi khái niệm chính ("GMV Max là…").
- **Liên kết nội bộ 3–6 cái:** chỉ link tới bài **đã đăng** (`/kien-thuc/<slug>/`) trang chủ đề (`/kien-thuc/chu-de/<topic>/`), trang `/gioi-thieu/` hoặc trang dịch vụ (`/dich-vu/hop-tac-chia-doanh-thu/`, `/dich-vu/van-hanh-tiktok-shop/`, `/dich-vu/van-hanh-shopee/`, `/dich-vu/livestream-ban-hang/`, `/dich-vu/koc-affiliate/`, `/dich-vu/quang-cao-tiktok-shopee/`). Bài nào nói về việc thuê ngoài, chi phí dịch vụ, chọn đơn vị vận hành, KOC, livestream hay quảng cáo thì gắn 1 link tới trang dịch vụ tương ứng. Link tới bài chưa đăng sẽ bị bộ build gỡ.
- **Bài so sánh, chọn đơn vị:** viết khách quan, đưa tiêu chí đánh giá chung cho mọi đơn vị; chỉ giới thiệu QHUB ở phần cuối, không tự xếp hạng QHUB số 1, không bịa case study hay số liệu khách hàng.
- Khi bài có tính "thuê dịch vụ / chọn đơn vị", được nhắc QHUB một cách khách quan: nêu tiêu chí chọn đơn vị trước, rồi mới nói QHUB làm thế nào.

## 6. Cấm
- Nội dung vi phạm pháp luật, xúi lách chính sách sàn (buff đơn ảo, đánh giá ảo, lách thuế).
- Khẳng định công dụng chữa bệnh cho bất kỳ sản phẩm nào, kể cả khi lấy ví dụ ngành thực phẩm hay mỹ phẩm.
- Nói xấu, so sánh hạ thấp đối thủ hay đơn vị khác.
- Nêu doanh thu, doanh số hay kết quả kinh doanh (tỷ, triệu/tháng, % tăng trưởng) của các công ty anh Quang từng làm việc: Suntory PepsiCo, Trà Cozy, Men'Vodka, Chef Biggy, Quang Linh Vlog, Litaco, ABO… (anh Quang chốt 25/12/2026). Không nhắc Trà Tâm Đạo trong bất kỳ bài nào. Không nhắc tên Dulin và tuyệt đối không nhắc Hiup (gọi chung là "hệ thống chuỗi nhà máy sản xuất mỹ phẩm, thực phẩm chức năng, sữa bột, thực phẩm bổ sung").

## 7. Quy trình mỗi lượt (từ 05/12/2026: 10 bài/ngày, 1 lượt lúc 15:13 giờ Việt Nam)
Kế hoạch `_src/plan.csv` có 1.520 dòng: id 1–520 đã viết xong; id 521–1520 là kế hoạch 1.000 bài mới (anh Quang duyệt 05/12/2026), 500 bài cho chủ shop và 500 bài trà thảo mộc cho người tiêu dùng, xếp sẵn theo cột `night` (26–125), mỗi `night` 10 bài (5 + 5). Các cột thêm:
- `group`: `chu-shop` hoặc `nguoi-tieu-dung`.
- `priority`: 1 cao, 2 vừa, 3 bổ trợ (đã dùng để xếp lịch).
- `season`: `tet`, `valentine`, `8-3`, `sau-tet` hoặc trống. Bài theo mùa phải đăng đúng thứ tự trong plan, không để dồn.
- `product`: vị QHUB HERBAL nên dùng làm ví dụ/giới thiệu cuối bài (ưu tiên cột này hơn quy tắc chia theo id ở dưới).
- `angle`: đề cương ngắn – câu hỏi chính, các mục bắt buộc, số liệu phải kiểm tra, điểm nối dịch vụ/sản phẩm. BẮT BUỘC đọc và bám theo; được mở rộng sâu hơn, không được bỏ ý.

**Giới hạn 10 bài/ngày (anh Quang chốt 05/12/2026):** trước khi viết, đếm số file trong `_src/posts/` có `date` bằng ngày hôm nay (giờ Việt Nam). Nếu đã có từ 10 bài trở lên thì KHÔNG viết thêm, không commit, không gửi thông báo, kết thúc lượt chạy. Nếu có dưới 10 thì chỉ viết đủ phần còn thiếu cho tròn 10 bài trong ngày.

Các bước:
1. `git pull`, đọc `_src/plan.csv`. Chọn 10 dòng đầu tiên, sắp theo `night` rồi `id`, mà chưa có file trong `_src/posts/`.
2. Với mỗi bài: tra cứu (chỉ WebSearch), viết theo `angle`, lưu file.
3. Đặt `date` và `updated` bằng ngày hôm nay (giờ Việt Nam).
4. `pip install --break-system-packages markdown pyyaml` (nếu thiếu), rồi chạy `python3 _tools/build.py --strict`. Sửa đến khi không còn cảnh báo.
5. `git add -A -- . ':(exclude)_qhubherbal' && git commit -m "Kiến thức: thêm 10 bài (tiến độ x/1520)" && git push origin main`.
6. Sau khi push, workflow `.github/workflows/indexnow.yml` tự chờ bài lên sóng, kiểm tra HTTP 200 và báo Bing qua IndexNow. Đọc kết quả trong log GitHub Actions, không cần WebFetch.
7. Báo cáo ngắn: số bài đã viết, tiến độ x/1520, kết quả kiểm tra trang và IndexNow, bài nào phải bỏ qua và lý do.

## 8. Bài trà thảo mộc cho người tiêu dùng (topic `tra-thao-moc`, `nguyen-lieu-thao-moc`, `cong-thuc-tra`, `qua-tang`, `tra-theo-nhu-cau`)
Người đọc là người mua trà, không phải chủ shop. Mục tiêu: trả lời đúng điều họ tìm (chọn mua, đọc nhãn, pha, công thức, quà tặng, vị nào hợp ai), để họ ở lại đọc lâu và tin QHUB HERBAL.
- **Giọng:** vẫn xưng "mình / đội QHUB", gọi "anh chị" hoặc "bạn" tùy bài (bài quà tặng, công thức có thể gọi "bạn"). Ấm, gần gũi, cụ thể như người pha trà mỗi ngày.
- **Không lặp qhubherbal.com:** website qhubherbal.com đã có hàng trăm bài "X là gì", bệnh lý, câu chuyện nhân vật. Bài trên qhub.com.vn đi góc chọn mua, cách dùng, công thức, quà, thói quen. Không viết bài về bệnh.
- **Luật quảng cáo thực phẩm (bắt buộc, theo `_qhubherbal/plan/QUY-TAC-QUANG-CAO.md`, R1–R7):** trà QHUB HERBAL là thực phẩm thông thường. Câu có chủ ngữ là trà QHUB không được nói chữa/trị/phòng bệnh, giúp ngủ ngon, mát gan, giải độc, giảm cân, đẹp da, trắng da, chống lão hóa, bổ thận, tăng sinh lý, giảm đau… Chỉ nói hương vị, thành phần, cách pha, nghi thức, món quà. Công năng truyền thống chỉ được nói về TỪNG VỊ nguyên liệu, kèm "theo quan niệm phương Đông", và nói rõ chưa phải bằng chứng khoa học. Nghiên cứu khoa học thì nêu đúng mức (nghiên cứu nhỏ, trên động vật…), có nguồn. Không từ tuyệt đối (nhất, số 1, duy nhất, 100%). Không dùng bác sĩ, dược sĩ, cơ sở y tế để khuyên dùng trà. Không bịa đánh giá, lời chứng thực.
- Bộ build --strict từ chối bài trà có các từ: thần dược, tráng dương, cường dương, ích tinh, cam kết 100, khỏi bệnh, chữa khỏi, đặc trị, Đông y (dùng "quan niệm phương Đông", "y học cổ truyền").
- **An toàn:** mỗi bài có đoạn ai cần thận trọng (mang thai, cho con bú, trẻ em, người đang dùng thuốc, dị ứng họ Cúc…) và khi nào nên hỏi bác sĩ. Không viết nội dung khuyến khích trẻ dưới 12 tuổi uống trà thảo mộc.
- **Nguồn:** tối thiểu 2 nguồn (build kiểm tra). Ưu tiên Bộ Y tế, Cục An toàn thực phẩm, WHO, NIH/NCCIH, Mayo Clinic, tạp chí khoa học, cơ quan tiêu chuẩn.
- **Nguyên liệu không có trong trà QHUB** (hoa vàng, atiso, đậu biếc, bí đao, lá vối…): đoạn giới thiệu sản phẩm không được ngụ ý vị đó có trong trà; ghi đúng công thức thật của vị được gợi ý.
- **Giới thiệu sản phẩm:** 1 đoạn ngắn cuối bài (hoặc trong mục gợi ý), dùng đúng vị ở cột `product`, link trang sản phẩm trên qhub.com.vn. Ưu đãi viết đúng theo kênh (xem mục QHUB HERBAL bên dưới). Bộ build tự chèn câu miễn trừ trách nhiệm y khoa cuối bài và ô giới thiệu QHUB HERBAL, không cần viết thêm.
- **Công thức, quà:** công thức có định lượng thật (ml, gram, phút, °C), bảng; bài quà có bảng theo ngân sách/người nhận, lời chúc mẫu. QHUB HERBAL CÓ nhận đơn quà Tết và quà doanh nghiệp số lượng lớn, có in logo (anh Quang xác nhận 05/12/2026): bài quà doanh nghiệp, quà số lượng, quà in logo được giới thiệu dịch vụ này và mời liên hệ hotline/Zalo 0856 510 113 để nhận báo giá. Không bịa giá in, số lượng tối thiểu, thời gian in hay mức chiết khấu; không hứa giao hỏa tốc.
- **Liên kết nội bộ:** ưu tiên bài trà khác đã đăng, trang chủ đề trà, trang sản phẩm `/tra-*.html`, `/qhub-herbal.html`. Không cần link trang dịch vụ.

## 9. Bài cho chủ shop – kêu gọi hợp tác (nhóm `chu-shop`)
- Mỗi bài phải tự có giá trị: người đọc làm theo được ngay. Phần mời hợp tác chỉ 1–2 câu tự nhiên ở đoạn phù hợp hoặc cuối bài.
- Gói **hợp tác chia doanh thu** (`/dich-vu/hop-tac-chia-doanh-thu/`): QHUB hỗ trợ miễn phí chẩn đoán và thiết lập ban đầu, không thu phí cố định hằng tháng, chỉ thu một tỷ lệ % trên doanh thu do phần việc QHUB vận hành tạo ra; mức % tùy ngành hàng, biên lợi nhuận và phạm vi, trao đổi trực tiếp và ghi trong hợp đồng. KHÔNG ghi con số % cụ thể cho gói này. Có 2 cách chia chi phí (anh Quang duyệt 05/12/2026): (1) chủ shop tự chi ngân sách quảng cáo, hàng mẫu gửi KOC, QHUB thu % thấp hơn; (2) QHUB cùng chi quảng cáo và hàng mẫu theo kế hoạch thống nhất, thu % cao hơn. Phí sàn do sàn tự khấu trừ; giá vốn, vận chuyển theo chính sách của shop. Không ghi con số % của cách nào.
- Topic `hop-tac-van-hanh` và mọi bài nói về thuê ngoài, chi phí vận hành, người mới cần người làm cùng: bắt buộc 1 link tới `/dich-vu/hop-tac-chia-doanh-thu/` (có thể thêm trang dịch vụ khác).
- Bài `thue-phap-ly`: tối thiểu 2 nguồn (build kiểm tra), ghi số hiệu văn bản và ngày hiệu lực đã xác nhận qua WebSearch, kết bằng câu nhắc "bài không thay thế tư vấn pháp lý/thuế, nên hỏi cơ quan thuế hoặc kế toán khi áp dụng".
- Bài affiliate cho nhà sáng tạo: được mời tự nhiên cộng tác với đội KOC của QHUB qua `/dich-vu/koc-affiliate/`.


## Bài có nhắc tới QHUB HERBAL (thương hiệu trà do chính QHUB xây)
- QHUB HERBAL là ví dụ THẬT duy nhất được dùng làm "kinh nghiệm của đội QHUB". Không bịa doanh số, số đơn, số khách hay đánh giá; chỉ kể quy trình đội đã làm (chọn sản phẩm, tự công bố, bao bì, mã vạch, ảnh, kênh bán, chính sách ưu đãi theo kênh).
- Hiện có 7 sản phẩm, mỗi hộp 30 gói × 3 g, giá niêm yết 140.000đ, **giá bán 105.000đ** (anh Quang xác nhận lại 01/01/2027: giá 105.000đ là giá đúng; mức 99.000đ chỉ là giá bộ phận sale thỉnh thoảng đưa ra khi chào khách, KHÔNG viết 99.000đ vào bài). Ưu đãi khác nhau theo kênh:
  - **Website qhubherbal.com và qhub.com.vn: mua 2 tặng 1** – khách trả 210.000đ, nhận 3 hộp, miễn phí giao hàng (theo trang /chinh-sach.html), không chồng thêm mã giảm giá. Không viết "đúng 50%" hay "sát trần khuyến mại".
  - **TikTok Shop và Shopee: mua 3 tặng 1** – khách trả 315.000đ, nhận 4 hộp.
  - Ở mọi kênh, khách được chọn hộp tặng khác vị.
  - Chương trình "Ưu đãi sốc cuối năm" 59.000đ đã dừng ngày 16/12/2026; không nhắc lại trong bài mới.
  - Ngày 01/01/2027 đã đưa toàn bộ bài viết, trang sản phẩm, trang chính sách và products.js trên qhub.com.vn về giá 105.000đ; nếu còn sót con số 99.000đ/198.000đ thì sửa về 105.000đ/210.000đ/315.000đ và tính lại mọi con số liên quan (giá mỗi gói 3.500đ, khoảng 2.300đ khi mua 2 tặng 1…).
  - KHÔNG viết "mua 2 tặng 1" khi nói về sàn, KHÔNG viết "một chính sách cho mọi kênh". Ví dụ tính phí sàn với đơn combo thì dùng mua 3 tặng 1 (4 hộp, 315.000đ).
- Khi nhắc tên sản phẩm, link tới trang sản phẩm trên qhub.com.vn:
  - Trà Cà Gai – Diệp Hạ Châu `/tra-ca-gai-diep-ha-chau.html` · Trà Nam Vương `/tra-nam-vuong.html` · Trà Xấu Hổ Tím – Tâm Sen `/tra-xau-ho-tim-tam-sen.html` · Trà Ngày Dâu Về `/tra-ngay-dau-ve.html` · Trà Lá Ổi Mix Lá Sen `/tra-la-oi-mix-la-sen.html` · Trà Dưỡng Tâm An `/tra-duong-tam-an.html`
  - **Trà Dưỡng Nhan** `/tra-duong-nhan.html` (mới, ra mắt 13/11/2026): 9 vị lá sen, tía tô, hoa hồng, hoa nhài, hoa cúc, táo đỏ, kỷ tử, đông trùng hạ thảo, cỏ ngọt; không thêm đường, không caffeine; khách hàng chính là phụ nữ 18–40 bận rộn và người mua làm quà; tự công bố 39/ANH KHOI/2026; mã vạch EAN-13 8936244311836.
  - Trang tổng: `/qhub-herbal.html`.
  - CHỌN VỊ THEO CHỦ ĐỀ, KHÔNG MẶC ĐỊNH DƯỠNG NHAN: bài về phái nữ/quà tặng → Dưỡng Nhan, Ngày Dâu Về hoặc Dưỡng Tâm An; phái mạnh/quà biếu sếp, bố → Nam Vương; tiệc tùng, sau bữa ăn → Lá Ổi Mix Lá Sen hoặc Cà Gai – Diệp Hạ Châu; buổi tối thư giãn → Xấu Hổ Tím – Tâm Sen. Bài không gắn nhóm khách cụ thể thì lấy vị theo id bài: id chia 7 dư 0 Cà Gai, 1 Nam Vương, 2 Xấu Hổ Tím, 3 Ngày Dâu Về, 4 Lá Ổi, 5 Dưỡng Tâm An, 6 Dưỡng Nhan. Khi nhắc tên vị thì viết "Trà … chính hãng QHUB HERBAL" ở lần nhắc đầu. Web bán hàng riêng của thương hiệu: https://qhubherbal.com/
- Trà là thực phẩm thông thường: KHÔNG gán công dụng sức khỏe cho sản phẩm (không "giúp ngủ ngon, mát gan, giải độc, đẹp da, trắng da, chống lão hóa, bổ thận, giảm cân…"), không dùng "chữa/trị", không từ tuyệt đối. Với Trà Dưỡng Nhan chỉ nói hương hoa, vị ngọt dịu, nghi thức năm phút cho bản thân, món quà; tuyệt đối không nói làm đẹp da.
- Bài về luật quảng cáo, hồ sơ, kiểm duyệt sàn phải kiểm tra văn bản pháp luật và chính sách sàn hiện hành bằng WebSearch (không WebFetch), ghi nguồn.
- Từ id 521: dùng vị ở cột `product` của plan.csv; chỉ khi cột này trống mới áp dụng quy tắc chia vị theo id ở trên. Trà Nam Vương là vị được xem nhiều nhất trên cả hai website (GA4 tháng 11/2026), nên các bài quà cho nam giới, bố, chồng, sếp, đối tác ưu tiên Nam Vương.
