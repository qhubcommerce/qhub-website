---
title: "Website bị tụt hạng Google: nguyên nhân và cách xử lý"
slug: website-bi-tut-hang-google-nguyen-nhan-va-cach-xu-ly
topic: website-seo
keyword: "website tụt hạng"
keywords: ["website bị tụt hạng google", "tụt traffic google", "mất thứ hạng sau core update", "cách khôi phục thứ hạng website", "kiểm tra tụt hạng bằng search console"]
description: "Website tụt hạng Google: cách xác định tụt thật hay dao động, đối chiếu đợt cập nhật 2025–2026, bảng kiểm tra trong Search Console và kế hoạch phục hồi 30 ngày."
date: 2026-11-29
updated: 2026-11-29
summary:
  - "Trước khi sửa gì, hãy xác nhận website tụt hạng thật: so 28 ngày gần nhất với 28 ngày trước và cùng kỳ năm ngoái trong Google Search Console, tách theo trang, truy vấn, thiết bị."
  - "Tụt đột ngột cả site thường do lỗi kỹ thuật (noindex, robots.txt, đổi tên miền, đổi URL không chuyển hướng 301) hoặc thao tác thủ công; tụt dần một nhóm trang thường do nội dung, đối thủ hoặc đợt cập nhật lõi."
  - "Năm 2026 Google đã chạy cập nhật lõi tháng 3, tháng 5, tháng 11 và các đợt cập nhật spam tháng 3, 6, 8, 9; mốc chính xác nên đối chiếu trên Google Search Status Dashboard."
  - "Có trường hợp thứ hạng giữ nguyên mà lượt nhấp giảm vì trang kết quả có thêm AI Overviews, nên cần đọc cả lượt hiển thị, CTR và vị trí trung bình."
faq:
  - q: "Website tụt hạng bao lâu thì lên lại?"
    a: "Không có mốc cố định. Lỗi kỹ thuật như lỡ chặn index thường hồi lại sau vài ngày đến vài tuần khi sửa xong và Google thu thập lại. Tụt do cập nhật lõi thì Google nói cải thiện nội dung có thể cần nhiều tháng mới thấy, có khi phải chờ tới đợt cập nhật lõi kế tiếp."
  - q: "Làm sao biết website bị Google phạt?"
    a: "Mở mục Thao tác thủ công (Manual actions) trong Google Search Console. Nếu có hình phạt thủ công, Google sẽ ghi rõ ở đây kèm lý do. Tụt hạng sau cập nhật lõi không phải là hình phạt, nên mục này sẽ trống và anh chị cần xem lại chất lượng nội dung."
  - q: "Thứ hạng không đổi nhưng lượt nhấp giảm là vì sao?"
    a: "Thường do trang kết quả thay đổi: có thêm AI Overviews, quảng cáo, khối sản phẩm hoặc video đẩy kết quả tự nhiên xuống dưới. Cũng có thể do mùa vụ, người tìm ít đi. Anh chị so lượt hiển thị và CTR theo từng truy vấn trong Search Console để phân biệt."
  - q: "Có nên xóa hết bài cũ khi website tụt hạng không?"
    a: "Không nên xóa hàng loạt. Hãy phân loại: bài còn giá trị thì cập nhật, bài trùng ý thì gộp và chuyển hướng 301 về bài mạnh hơn, chỉ bỏ những bài thật sự không ai cần. Xóa vội có thể làm mất cả liên kết và lượt truy cập đang có."
  - q: "Đổi tên miền có làm website tụt hạng không?"
    a: "Có thể tụt tạm thời nếu làm thiếu bước. Cần chuyển hướng 301 từng URL cũ sang URL mới tương ứng, dùng công cụ Thay đổi địa chỉ trong Search Console và giữ chuyển hướng ít nhất một năm như Google khuyên."
sources:
  - title: "Debugging drops in Google Search traffic – Google Search Central"
    url: "https://developers.google.cn/search/docs/monitor-debug/debugging-search-traffic-drops?hl=en"
  - title: "Google Search's core updates and your website – Google Search Central"
    url: "https://developers.google.com/search/updates/core-updates"
  - title: "Google Search Status Dashboard – lịch sử cập nhật xếp hạng"
    url: "https://status.search.google.com/products/rGHU1u87FJnkP6W2GwMi/history?authuser=3"
  - title: "Google algorithm updates 2025 in review: 3 core updates and 1 spam update – Search Engine Land"
    url: "https://searchengineland.com/google-algorithm-updates-2025-in-review-3-core-updates-and-1-spam-update-466450"
  - title: "Google's March 2026 Broad Core Update Has Completed Rolling Out – Search Engine Roundtable"
    url: "https://www.seroundtable.com/google-march-2026-core-update-complete-41145.html"
  - title: "Google May 2026 core update rollout is now complete – Search Engine Land"
    url: "https://searchengineland.com/google-may-2026-core-update-rollout-is-now-complete-479119"
  - title: "Google June 2026 spam update done rolling out – Search Engine Land"
    url: "https://searchengineland.com/google-june-2026-spam-update-done-rolling-out-481063"
  - title: "Google August 2026 spam update done rolling out – Search Engine Land"
    url: "https://searchengineland.com/google-august-2026-spam-update-done-rolling-out-485471"
  - title: "Google September 2026 spam update done rolling out – Search Engine Land"
    url: "https://searchengineland.com/google-september-2026-spam-update-done-rolling-out-493550"
  - title: "Google November 2026 core update – Search Engine Roundtable"
    url: "https://www.seroundtable.com/google-november-2026-core-update-42504.html"
  - title: "Google's core update shifts rankings for up to 2 weeks before Black Friday – PPC Land"
    url: "https://ppc.land/googles-core-update-shifts-rankings-for-up-to-2-weeks-before-black-friday/"
  - title: "How to move a site – Google Search Central"
    url: "https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes?authuser=4"
  - title: "Change of Address tool – Search Console Help"
    url: "https://support.google.com/webmasters/answer/9370220"
  - title: "Google: Keep 301 redirects in place for a year – Search Engine Journal"
    url: "https://www.searchenginejournal.com/google-keep-301-redirects-in-place-for-a-year/"
  - title: "Update: AI Overviews Reduce Clicks by 58% – Ahrefs"
    url: "https://ahrefs.com/blog/ai-overviews-reduce-clicks-update"
  - title: "AI Overviews cut organic clicks 38%, field study finds – Search Engine Journal"
    url: "https://www.searchenginejournal.com/ai-overviews-cut-organic-clicks-38-field-study-finds/"
  - title: "Google's most advanced search mode now supports Vietnamese – VietNamNet"
    url: "https://vietnamnet.vn/en/google-s-most-advanced-search-mode-now-supports-vietnamese-2450386.html"
---

**Website tụt hạng Google thường do một trong năm nhóm nguyên nhân: lỗi kỹ thuật làm Google không đọc được trang, hình phạt thủ công, đợt cập nhật thuật toán, đối thủ làm tốt hơn, hoặc trang kết quả thay đổi (ví dụ có thêm AI Overviews) khiến ít người bấm vào hơn. Cách xử lý đúng là chẩn đoán trước, sửa sau: xác nhận tụt thật, khoanh vùng trang bị ảnh hưởng, đối chiếu mốc thời gian, rồi mới chọn cách sửa.**

Bài này là quy trình đội QHUB dùng mỗi khi một website bán hàng báo "tự nhiên rớt top", kèm bảng kiểm tra trong Google Search Console và kế hoạch phục hồi 30 ngày. Nếu anh chị chưa cài Search Console, hãy làm theo bài [cài đặt và đọc báo cáo Google Search Console](/kien-thuc/google-search-console-cai-dat-va-doc-bao-cao/) trước.

## Website tụt hạng thật hay chỉ dao động?

**Tụt hạng là khi vị trí của các trang trên Google giảm rõ rệt và kéo dài, làm lượt nhấp từ Google giảm theo.** Dao động là khi vị trí lên xuống vài bậc trong vài ngày rồi trở lại. Google cho biết họ thay đổi hệ thống xếp hạng liên tục, ngoài các đợt cập nhật lớn có công bố.

Ba cách phân biệt nhanh:

- **So đúng khoảng thời gian.** Trong báo cáo Hiệu suất (Performance) của Search Console, so 28 ngày gần nhất với 28 ngày trước đó và với cùng kỳ năm ngoái. Năm nào tháng này cũng giảm thì đó là mùa vụ.
- **Xem đủ bốn chỉ số.** Lượt nhấp, lượt hiển thị, CTR (Click-Through Rate, tỷ lệ nhấp = lượt nhấp chia lượt hiển thị) và vị trí trung bình. Lượt nhấp giảm mà vị trí giữ nguyên thì vấn đề nằm ở trang kết quả hoặc nhu cầu tìm kiếm.
- **Đối chiếu với Google Analytics 4.** GA4 báo giảm mạnh mà Search Console vẫn ổn thì nhiều khả năng mã đo bị gỡ hoặc banner cookie làm mất dữ liệu.

Ngưỡng đội mình hay dùng: lượt nhấp giảm dưới 15% trong một tuần thì theo dõi tiếp. Giảm trên 30% kéo dài từ hai tuần, hoặc rơi trên 50% trong một hai ngày, thì chẩn đoán ngay. Đây là ngưỡng kinh nghiệm, không phải con số Google công bố.

## Quy trình 5 bước chẩn đoán khi website tụt hạng

Tài liệu về gỡ lỗi giảm lượt truy cập của Google Search Central chia nguyên nhân thành vài nhóm: lỗi kỹ thuật, bảo mật, vi phạm chính sách spam, thay đổi thuật toán, thay đổi nhu cầu tìm kiếm và chuyển website. Quy trình dưới đây bám theo cách chia đó.

### Bước 1: Xem hình dạng cú tụt

- **Rơi thẳng đứng trong 1–2 ngày:** nghi lỗi kỹ thuật, hình phạt thủ công hoặc bị tấn công.
- **Giảm dần trong 1–3 tuần rồi đứng ở mức thấp:** nghi đợt cập nhật thuật toán hoặc đối thủ vượt lên.
- **Giảm theo chu kỳ hằng năm:** mùa vụ.

### Bước 2: Khoanh vùng tụt cả site hay vài trang

Trong báo cáo Hiệu suất, bật so sánh rồi mở lần lượt tab Trang, Truy vấn, Thiết bị.

- **Cả site cùng tụt:** thường do lỗi kỹ thuật toàn site hoặc đánh giá chung về chất lượng.
- **Chỉ một thư mục (ví dụ toàn bộ /blog/):** xem lại nội dung và cấu trúc nhóm đó. Bài [cấu trúc website chuẩn SEO](/kien-thuc/cau-truc-website-chuan-seo-danh-muc-trang-tru-cot-cum-bai/) giúp anh chị sắp lại trang trụ cột và cụm bài.
- **Chỉ vài trang mạnh nhất:** thường do đối thủ vượt lên, hoặc trang vừa bị sửa sai.
- **Chỉ trên điện thoại:** kiểm tra giao diện và tốc độ di động.

### Bước 3: Đối chiếu với các đợt cập nhật của Google

Ghi lại ngày bắt đầu tụt, rồi so với lịch Google công bố trên Google Search Status Dashboard. Các đợt đội mình tổng hợp qua tìm kiếm ngày 29/11/2026:

| Thời gian | Đợt cập nhật | Ghi chú |
| --- | --- | --- |
| Năm 2025 | Cập nhật lõi tháng 3, tháng 6, tháng 12; cập nhật spam tháng 8 | Đợt spam tháng 8/2025 kéo dài khoảng bốn tuần |
| Tháng 2/2026 | Cập nhật lõi riêng cho Google Discover | Chỉ ảnh hưởng nguồn Discover |
| Tháng 3/2026 | Cập nhật spam và cập nhật lõi tháng 3 | Đợt lõi chạy khoảng 12 ngày |
| Tháng 5/2026 | Cập nhật lõi tháng 5 | Ra cùng dịp Google I/O, dao động mạnh |
| Tháng 6, 8, 9/2026 | Ba đợt cập nhật spam | Cả ba đã hoàn tất |
| Giữa tháng 11/2026 | Cập nhật lõi tháng 11 | Được đưa tin từ khoảng 12/11/2026, dự kiến chạy tới 2 tuần |

Đến 29/11/2026, đội mình chưa thấy nguồn nào xác nhận đợt lõi tháng 11 đã xong. Ngày chính xác của từng đợt, anh chị xem thẳng trên Search Status Dashboard.

**Cập nhật lõi (core update) là thay đổi lớn trong cách Google đánh giá mức độ hữu ích của nội dung trên toàn bộ kết quả tìm kiếm.** Nó không phải hình phạt: theo tài liệu của Google, trang bị tụt không nhất thiết có lỗi, có thể chỉ là trang khác được đánh giá phù hợp hơn. **Cập nhật spam** thì nhắm vào hành vi vi phạm như nội dung hàng loạt, mua bán liên kết. Đừng kết luận khi đợt cập nhật đang chạy; chờ hoàn tất thêm khoảng một tuần rồi mới so sánh.

### Bước 4: Kiểm tra kỹ thuật, thao tác thủ công và bảo mật

Mở các mục Thao tác thủ công (Manual actions), Vấn đề bảo mật (Security issues), Lập chỉ mục trang (Page indexing), Sơ đồ trang web (Sitemaps) và Số liệu thống kê thu thập dữ liệu (Crawl stats, trong Cài đặt).

### Bước 5: Nhìn trang kết quả và đối thủ

Mở trình duyệt ẩn danh, gõ 5–10 từ khóa tụt mạnh nhất. Ghi lại ai đang đứng trên mình và trang kết quả có AI Overviews, quảng cáo, khối sản phẩm, video hay không.

## Nguyên nhân kỹ thuật làm website tụt hạng đột ngột

Lỗi kỹ thuật thường gây kiểu tụt "rơi thẳng đứng", nhưng sửa xong thì hồi nhanh hơn các nhóm khác.

- **Lỡ gắn thẻ noindex.** Noindex là lệnh bảo Google đừng đưa trang vào kết quả. Hay xảy ra khi chuyển từ bản thử nghiệm sang bản chính mà quên tắt tùy chọn "ngăn công cụ tìm kiếm" của WordPress.
- **robots.txt chặn nhầm.** robots.txt là tệp chỉ dẫn trình thu thập dữ liệu được vào thư mục nào. Một dòng `Disallow: /` là đủ chặn cả website. Cách khai báo đúng có trong bài [sitemap, robots.txt và llms.txt](/kien-thuc/sitemap-robots-txt-va-llms-txt-khai-bao-cho-google-va-ai/).
- **Sitemap lỗi** hoặc chứa URL đã xóa, URL chuyển hướng.
- **Đổi URL không chuyển hướng 301.** Chuyển hướng 301 báo cho Google rằng trang đã chuyển vĩnh viễn sang địa chỉ mới. Đổi cấu trúc đường dẫn hay đổi nền tảng mà thiếu 301 thì thứ hạng và liên kết của URL cũ coi như mất.
- **Chuyển tên miền thiếu bước.** Google hướng dẫn chuyển hướng từng URL cũ sang URL mới tương ứng và dùng công cụ Thay đổi địa chỉ (Change of Address) trong Search Console; John Mueller của Google khuyên giữ chuyển hướng ít nhất một năm.
- **Canonical trỏ sai.** Canonical là thẻ chỉ ra bản chính khi có nhiều trang giống nhau. Trỏ mọi trang sản phẩm về trang chủ là lỗi hay gặp sau khi đổi giao diện.
- **Máy chủ chậm, lỗi 5xx.** Lỗi máy chủ liên tục khiến Google ghé ít đi. Tốc độ chậm hiếm khi là nguyên nhân chính của cú tụt mạnh, nhưng làm trải nghiệm kém; xem bài [tốc độ website và Core Web Vitals](/kien-thuc/toc-do-website-va-core-web-vitals/).
- **Website bị tấn công,** chèn trang rác hoặc chuyển hướng người dùng sang trang lạ.

## Nội dung, liên kết, đối thủ và trang kết quả thay đổi

Nhóm này gây kiểu tụt "giảm dần", thường trùng một đợt cập nhật lõi hoặc spam.

**Nội dung mỏng, trùng, lỗi thời.** Trang danh mục chỉ có lưới sản phẩm, mô tả chép của nhà cung cấp, năm bài cùng một ý tự cạnh tranh nhau, bài "bảng giá 2024" để nguyên đến cuối 2026.

**Nội dung AI đăng hàng loạt.** Google không cấm dùng AI. Thứ Google xử lý là nội dung tạo hàng loạt chủ yếu để thao túng thứ hạng, bất kể người hay máy viết. Website đăng hàng trăm bài AI chưa ai duyệt dễ dính ở một đợt cập nhật nào đó. Xem thêm bài [nội dung AI và SEO: Google nói gì](/kien-thuc/noi-dung-ai-va-seo-google-noi/).

**Liên kết.** Mất liên kết tốt làm thứ hạng giảm dần; mua liên kết hàng loạt là vi phạm chính sách spam. Báo cáo Liên kết (Links) trong Search Console cho thấy trang nào đang nhận liên kết từ bên ngoài.

**Đối thủ làm tốt hơn.** Trang đứng trên có bảng so sánh, ảnh thật, kinh nghiệm dùng thử, mới cập nhật. Tự hỏi thật lòng: nếu là khách, mình chọn trang nào?

**Trang kết quả có AI Overviews.** AI Overviews (Tổng quan do AI tạo) là đoạn trả lời AI của Google tổng hợp ở đầu trang kết quả. Tìm kiếm AI của Google đã có ở Việt Nam, và theo VietNamNet, Chế độ AI (AI Mode) đã hỗ trợ tiếng Việt. Ahrefs công bố bản cập nhật nghiên cứu cho thấy AI Overviews làm giảm khoảng 58% lượt nhấp; một nghiên cứu thực địa được Search Engine Journal đưa tin ghi nhận mức giảm khoảng 38%. Con số khác nhau theo cách đo và ngành, chỉ nên dùng để hình dung xu hướng. Dấu hiệu: vị trí giữ nguyên mà CTR giảm ở truy vấn dạng câu hỏi. Cách xử lý: viết câu trả lời ngắn, rõ ở đầu bài để có cơ hội được trích dẫn, và dồn sức cho từ khóa có ý định mua.

## Bảng chẩn đoán: triệu chứng, nguyên nhân, cách kiểm tra và cách xử lý

| Triệu chứng | Nguyên nhân khả nghi | Kiểm tra trong Search Console | Cách xử lý |
| --- | --- | --- | --- |
| Rơi trên 50% trong 1–2 ngày, cả site | noindex, robots.txt chặn, lỗi máy chủ | Lập chỉ mục trang: trang bị loại vì noindex hoặc bị robots.txt chặn tăng vọt | Gỡ noindex, sửa robots.txt, yêu cầu lập chỉ mục lại trang chính |
| Tụt sau đổi tên miền, đổi nền tảng | Thiếu 301, sitemap cũ | Lỗi 404 tăng; URL cũ mất lượt nhấp, URL mới không lên | Lập bảng URL cũ sang mới, cài 301 từng trang, gửi sitemap mới, dùng Thay đổi địa chỉ |
| Tụt mạnh, có thông báo từ Google | Hình phạt thủ công | Mục Thao tác thủ công | Sửa đúng lỗi được nêu, gửi yêu cầu xem xét lại |
| Truy vấn lạ, trang lạ xuất hiện | Bị tấn công | Vấn đề bảo mật | Dọn mã độc, cập nhật plugin, đổi mật khẩu |
| Giảm dần trùng đợt cập nhật lõi | Nội dung kém hữu ích hơn đối thủ | Hiệu suất: so trước và sau theo nhóm trang | Cải thiện nhóm trang tụt, gộp bài trùng |
| Vài trang mạnh tụt | Đối thủ vượt lên, trang bị sửa sai | Lọc theo trang xem truy vấn mất vị trí; Kiểm tra URL | Cập nhật nội dung, thêm liên kết nội bộ từ trang mạnh |
| Nhiều trang "Đã thu thập dữ liệu, hiện chưa được lập chỉ mục" | Trang mỏng, trùng lặp | Lập chỉ mục trang | Gộp trang, làm nội dung sâu hơn |
| Vị trí giữ nguyên, CTR giảm | AI Overviews, quảng cáo, khối sản phẩm | So CTR theo truy vấn | Viết lại tiêu đề, mô tả; trả lời ngắn ở đầu bài |

## Kế hoạch phục hồi website tụt hạng trong 30 ngày

Lỗi kỹ thuật thường chỉ cần tuần đầu. Tụt do nội dung thì đi đủ bốn tuần và theo dõi tiếp.

| Thời gian | Việc chính | Kết quả cần có |
| --- | --- | --- |
| Ngày 1–3 | Xác nhận tụt thật, khoanh vùng, đối chiếu lịch cập nhật, ghi chú ngày tụt lên biểu đồ Search Console | Một trang tóm tắt: tụt từ ngày nào, nhóm trang nào, nghi nguyên nhân gì |
| Ngày 4–7 | Rà noindex, robots.txt, sitemap, canonical, chuyển hướng, lỗi máy chủ, bảo mật; sửa ngay | Không còn lỗi kỹ thuật nghiêm trọng |
| Ngày 8–14 | Kiểm kê nhóm trang tụt: giữ, cập nhật, gộp hay bỏ; so từng trang với 3 trang đứng đầu | Danh sách 10–20 trang ưu tiên kèm việc cụ thể |
| Ngày 15–21 | Cập nhật trang ưu tiên: trả lời rõ ở đầu bài, số liệu mới có nguồn, ảnh thật, bảng; gộp bài trùng và cài 301 | Trang ưu tiên có ngày cập nhật mới |
| Ngày 22–30 | Thêm liên kết nội bộ sang trang vừa sửa, viết lại tiêu đề trang CTR thấp, ghi nhật ký thay đổi | Bảng theo dõi tuần: lượt nhấp, hiển thị, CTR, vị trí |

Về kỳ vọng: với tụt do cập nhật lõi, Google nói cải thiện nội dung có thể cần nhiều tháng mới phản ánh vào thứ hạng, có khi phải đợi đợt lõi kế tiếp. Ba mươi ngày là để làm xong phần việc đúng, không phải để thấy top quay lại ngay.

## Lỗi hay gặp khi xử lý website tụt hạng

Từ các website đội mình từng hỗ trợ, đây là những lỗi gặp lại nhiều lần:

- **Sửa khi đợt cập nhật đang chạy,** nên không biết thay đổi nào có tác dụng.
- **Đổi nhiều thứ cùng lúc:** giao diện, URL, nội dung trong một tuần. Hãy sửa theo đợt và ghi nhật ký.
- **Xóa hàng loạt bài cũ** không chuyển hướng, mất luôn liên kết đang có.
- **Đổ hết cho thuật toán.** Nhiều cú tụt do một lần cập nhật plugin hay đổi hosting ngay trước đó. Luôn hỏi: tuần trước đã thay đổi gì?
- **Mua liên kết hoặc đăng ồ ạt bài AI để bù,** dễ dính đợt cập nhật spam kế tiếp.

## Việc cần làm ngay tuần này

1. Mở Search Console, so 28 ngày gần nhất với 28 ngày trước và cùng kỳ năm ngoái; ghi lại ngày bắt đầu tụt.
2. Kiểm tra Thao tác thủ công, Vấn đề bảo mật, Lập chỉ mục trang; lỗi noindex hoặc robots.txt thì sửa ngay hôm nay.
3. Đối chiếu ngày tụt với Search Status Dashboard; nếu đợt lõi tháng 11/2026 chưa xong, chỉ ghi số liệu, chưa sửa nội dung.
4. Lập danh sách 10 trang mất lượt nhấp nhiều nhất, gõ thử từ khóa chính để xem ai đứng trên và có AI Overviews không.
5. In bảng chẩn đoán và kế hoạch 30 ngày, ghi tên người phụ trách từng việc.

Các bài nền tảng khác về SEO website có trong chuyên mục [Website và SEO](/kien-thuc/chu-de/website-seo/). QHUB Commerce chủ yếu vận hành gian hàng đa sàn, nhưng đội mình cũng tự làm SEO cho website của chính mình, nên nếu anh chị muốn trao đổi cách kéo khách từ Google về website, cứ nhắn đội QHUB.
