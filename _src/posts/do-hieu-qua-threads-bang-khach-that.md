---
title: "Đo hiệu quả Threads bằng khách thật, không chỉ bằng lượt xem"
slug: do-hieu-qua-threads-bang-khach-that
topic: threads
keyword: "hiệu quả threads"
keywords: ["đo hiệu quả threads", "threads ra đơn không", "utm threads ga4", "mã giảm giá riêng threads", "threads insights link clicks"]
description: "Đo hiệu quả Threads bằng khách thật: link UTM về website, mã riêng, câu chào Zalo, câu hỏi biết shop qua đâu, GA4 và bảng tính hằng tuần 15 phút."
date: 2026-12-01
updated: 2026-12-01
summary:
  - "Hiệu quả Threads nên đo bằng số khách thật: lượt vào website có UTM, tin nhắn Zalo và inbox nhắc tới Threads, mã riêng được dùng, khách trả lời “biết shop qua Threads”."
  - "Threads Insights được làm lại nhiều lần từ 07/2025; theo Engadget, bản thống kê mới cuối năm 2026 thêm nhiều chi tiết nhưng không hiển thị lượt bấm link, nên phần khách phải tự đo."
  - "Không có cách nào đếm đủ 100%; ghép năm nguồn nhỏ (UTM, mã, câu chào, câu hỏi, tìm kiếm tên thương hiệu) vào một bảng tính hằng tuần là đủ để ra quyết định."
  - "Mã giảm giá riêng phải tính vào giới hạn khuyến mại; nơi ưu đãi đã chạm trần thì dùng mã ghi nhận nguồn, không giảm thêm."
faq:
  - q: "Threads có ra đơn không hay chỉ để xây thương hiệu?"
    a: "Có ra đơn, nhưng thường chậm và gián tiếp. Nhiều khách đọc Threads vài tuần rồi mới tìm tên thương hiệu trên sàn hoặc nhắn Zalo, không bấm link nào. Vì vậy phải đo bằng nhiều nguồn ghép lại, không chỉ nhìn lượt bấm link."
  - q: "Threads Insights có cho xem lượt bấm link không?"
    a: "Từ 05/2025 Threads từng có thống kê lượt bấm link trên hồ sơ. Đến cuối năm 2026, Engadget đưa tin Threads làm lại phần thống kê trong ứng dụng, thêm chi tiết nhưng lượt bấm link không còn hiển thị. Anh chị mở Insights của mình để kiểm tra, và dù thế nào cũng nên gắn UTM để tự đo trong Google Analytics 4."
  - q: "Đặt UTM cho link Threads thế nào cho gọn?"
    a: "Dùng chung utm_source=threads và utm_medium=social cho mọi link, utm_campaign theo chủ đề hoặc tháng, utm_content theo vị trí như bio, bai-viet, tra-loi. Viết chữ thường, không dấu, ghi quy ước vào một trang để cả đội dùng giống nhau."
  - q: "Không có website thì đo hiệu quả Threads thế nào?"
    a: "Vẫn đo được. Dùng link Zalo có câu chào soạn sẵn nhắc tới Threads, mã riêng cho khách từ Threads khi mua trên sàn nếu chính sách sàn cho phép, và hỏi mọi khách mới “anh chị biết shop qua đâu”. Ghi tất cả vào một bảng tính hằng tuần."
  - q: "Bao lâu thì biết Threads có đáng làm tiếp không?"
    a: "Đội QHUB thường nhìn sau 8 tuần đăng đều, vì 2–3 tuần đầu số rất nhiễu. Nếu sau 8 tuần có khách thật đều đặn mỗi tuần và chi phí thời gian trên mỗi khách chấp nhận được, nên giữ. Nếu gần như không có khách, đổi dạng bài hoặc điểm đến trước khi bỏ kênh."
sources:
  - title: "Threads is overhauling its in-app analytics with more details, except for link clicks – Engadget"
    url: "https://engadget.com/2251592/threads-is-overhauling-its-in-app-analytics-with-more-details-except-for-link-clicks"
  - title: "Threads adds improved content performance metrics for creators – TechCrunch (22/07/2025)"
    url: "https://techcrunch.com/2025/07/22/threads-adds-improved-content-performance-metrics-for-creators"
  - title: "Threads Insights API – Meta for Developers"
    url: "https://developers.facebook.com/docs/threads/insights/"
  - title: "Threads now lets creators add up to 5 links to profiles, track clicks – TechCrunch (15/5/2025)"
    url: "https://techcrunch.com/2025/05/15/threads-now-lets-creators-add-up-to-5-links-to-profiles-track-clicks"
  - title: "Threads users still barely click links – Engadget"
    url: "https://www.engadget.com/social-media/threads-users-still-barely-click-links-170139103.html"
  - title: "Threads adds separate link URL for Threads to help track referral traffic – Social Media Today"
    url: "https://www.socialmediatoday.com/news/threads-adds-separate-link-url-for-threads-to-help-track-referral-traffic/702085/"
---

**Đo hiệu quả Threads đúng nghĩa là đếm xem mỗi tuần có bao nhiêu khách thật đến từ Threads: người bấm link về website, người nhắn Zalo hay inbox, người dùng mã riêng, người trả lời “em biết shop qua Threads”.** Lượt xem, lượt thích chỉ cho biết bài có được đọc hay không. Chúng không trả lời câu hỏi chủ doanh nghiệp quan tâm nhất: thời gian bỏ ra cho Threads có mang về người mua không.

Đội QHUB đã viết riêng bài [đọc số liệu Threads](/kien-thuc/doc-so-lieu-threads/) để hiểu từng chỉ số trong Insights, và bài [kéo khách từ Threads về website, Zalo](/kien-thuc/keo-khach-tu-threads-ve-website-zalo/) để thiết kế đường đi của khách. Bài này đi tiếp một bước: ghép các dấu vết nhỏ thành con số khách thật trong một bảng tính hằng tuần. Thông tin về tính năng Threads tổng hợp đến 01/12/2026.

## Vì sao đo hiệu quả Threads bằng lượt xem, lượt thích là chưa đủ?

Lượt xem trên Threads lên xuống rất mạnh. Một bài than chuyện nghề có thể được vài chục nghìn lượt xem vì chạm đúng cảm xúc, nhưng người đọc lại không phải khách của anh chị. Ngược lại, một bài hướng dẫn chọn quà chỉ vài trăm lượt xem mà có ba người nhắn hỏi giá.

Có ba lý do khiến số trong ứng dụng không đủ:

- **Khách Threads ít bấm link.** Engadget từng dẫn số liệu cho thấy người dùng Threads bấm link khá ít so với lượng xem. Nhiều người đọc xong rồi tự tìm tên thương hiệu trên sàn hoặc trên Google, không để lại dấu vết nào trong Insights.
- **Đường mua kéo dài.** Người ta có thể đọc tài khoản của anh chị ba tuần, rồi mới mua vào dịp lễ. Lượt thích của tuần đầu không nối được với đơn của tuần thứ tư nếu không có cách ghi nhận.
- **Lượt thích dễ đến từ đồng nghiệp, không phải khách.** Số đẹp nhưng không ra tiền.

Vì vậy đội mình chia số liệu Threads làm hai tầng: **tín hiệu nội dung** (lượt xem, trả lời, người theo dõi mới) để sửa cách viết, và **tín hiệu khách thật** (lượt vào website, tin nhắn, mã, câu trả lời của khách) để quyết định có đầu tư tiếp hay không. Bài này tập trung vào tầng hai.

## Threads Insights hiện cho biết gì về khách, và thiếu gì?

Insights là mục thống kê có sẵn trong ứng dụng và bản web của Threads. Vài mốc thay đổi liên quan trực tiếp tới việc đo khách:

| Thời điểm | Thay đổi | Ảnh hưởng tới việc đo khách |
| --- | --- | --- |
| 15/5/2025 | Theo TechCrunch, hồ sơ cho gắn tối đa 5 link và xem được lượt bấm từng link | Lần đầu biết link nào trên hồ sơ được bấm nhiều |
| 22/7/2025 | Theo TechCrunch, Threads bổ sung số liệu hiệu quả bài chi tiết hơn cho người sáng tạo | Biết bài được xem từ đâu, nhưng chưa biết ai mua |
| Cuối 2026 | Theo Engadget, Threads làm lại phần thống kê trong ứng dụng, thêm chi tiết nhưng không hiển thị lượt bấm link | Muốn biết khách sang website phải tự đo bằng UTM |

Ngoài ứng dụng, Meta có Threads Insights API (giao diện lập trình để phần mềm khác lấy số liệu). Tài liệu API trên Meta for Developers liệt kê các chỉ số như lượt xem, lượt thích, trả lời, đăng lại, trích dẫn, chia sẻ và người theo dõi. Đây vẫn là số về nội dung, không phải số về đơn hàng.

Kết luận thực tế: Insights trả lời câu hỏi “bài có được đọc không”. Câu hỏi “bài có mang về khách không” phải trả lời bằng công cụ của chính anh chị. Đội mình chưa xác nhận được ngày bản thống kê mới cuối 2026 áp dụng cho mọi tài khoản ở Việt Nam, nên anh chị cứ mở Insights để xem tài khoản mình đang có gì.

## Năm cách đếm khách thật từ Threads

Không có cách nào đếm đủ 100% khách. Bí quyết là dùng nhiều nguồn nhỏ, mỗi nguồn bắt được một nhóm khách, rồi cộng lại.

| Cách đo | Bắt được nhóm khách nào | Công sức | Độ chính xác |
| --- | --- | --- | --- |
| Link có UTM + GA4 | Người bấm link về website | Thấp, làm một lần | Cao với khách bấm link |
| Mã riêng cho Threads | Người mua có nhập mã | Trung bình | Cao, nhưng chỉ bắt người dùng mã |
| Câu chào Zalo, inbox soạn sẵn | Người nhắn tin từ link Threads | Thấp | Khá, khách có thể xóa câu chào |
| Hỏi “anh chị biết shop qua đâu” | Khách mua mà không qua link nào | Trung bình, cần người hỏi | Phụ thuộc trí nhớ khách |
| Theo dõi tìm kiếm tên thương hiệu | Người đọc rồi tự tìm | Thấp | Chỉ là xu hướng, không đếm từng người |

### Cách 1: link có UTM về website, đọc trong GA4

UTM là đoạn tham số gắn vào cuối đường link để công cụ đo lường biết lượt truy cập đến từ đâu. Quy ước đặt tên đội mình dùng đã có bảng chi tiết trong bài kéo khách từ Threads, ở đây chỉ nhắc ba nguyên tắc:

1. Mọi link từ Threads đều có `utm_source=threads`, kể cả link trên hồ sơ.
2. `utm_content` ghi vị trí (bio, bai-viet, tra-loi, tin-nhan) để biết chỗ nào kéo khách tốt.
3. Ghi quy ước vào một trang dùng chung. Một người viết “Threads”, người khác viết “threads” là GA4 tách thành hai nguồn.

Theo Social Media Today, Threads từng thêm đường link chuyển hướng riêng để công cụ đo lường tách lượt truy cập từ Threads khỏi Instagram. Dù vậy, khách mở link trong ứng dụng có thể vẫn bị tính là truy cập trực tiếp, nên UTM vẫn là cách chắc nhất.

Trong Google Analytics 4 (GA4, công cụ đo lường website miễn phí của Google), anh chị xem báo cáo thu nạp lưu lượng truy cập, lọc nguồn là threads. Ba con số cần chép ra mỗi tuần: số phiên truy cập, số người thêm vào giỏ hoặc gửi form, số đơn hoặc doanh thu nếu website đã cài sự kiện mua hàng. Chưa cài GA4 thì xem bài [Google Analytics 4 cho website bán hàng](/kien-thuc/google-analytics-4-cho-website-ban-hang/).

### Cách 2: mã riêng cho khách từ Threads

Mã riêng, ví dụ THREADS hoặc THREADS12, chỉ xuất hiện trên Threads. Mỗi lần mã được dùng là một đơn chắc chắn có dính tới Threads. Cách này bắt được cả khách không bấm link: họ nhớ mã, rồi tự vào website gõ.

Hai lưu ý quan trọng:

- **Mã giảm giá phải nằm trong giới hạn khuyến mại.** Theo quy định khuyến mại hiện hành, mức giảm tối đa cho hàng hóa được khuyến mại thường là 50% giá trước khi giảm. Nếu sản phẩm đã có ưu đãi sâu, cộng thêm mã có thể vượt trần.
- **Có thể dùng mã ghi nhận nguồn, không giảm thêm.** Ví dụ với thương hiệu trà [QHUB HERBAL](/qhub-herbal.html) do QHUB tự xây, ưu đãi trên website qhubherbal.com là mua 2 tặng 1, tổng ưu đãi đã đúng 50% nên không chồng thêm mã giảm giá. Trường hợp như vậy, mã chỉ nên là một ô “bạn biết shop qua đâu” khách điền khi đặt hàng, không kèm giảm giá.

Trên sàn, mã riêng cho một kênh bên ngoài cần làm theo đúng công cụ voucher của sàn. Tuyệt đối không dùng Threads để mời khách đang mua trên sàn chuyển sang mua ngoài.

### Cách 3: câu chào soạn sẵn cho Zalo và inbox

Với Zalo, không có UTM. Đội mình dùng link mở khung chat kèm câu chào mặc định như “Mình xem bài trên Threads, muốn hỏi về…”. Người trực chat thấy câu đó là gắn nhãn nguồn Threads cho khách.

Cách làm để số liệu không thất lạc:

- Tạo nhãn khách “Nguồn: Threads” trong Zalo OA (tài khoản chính thức của doanh nghiệp) hoặc phần mềm quản lý tin nhắn đang dùng.
- Mỗi cuối ngày, người trực chat đếm số cuộc trò chuyện mới có nhãn này và số cuộc đã chốt đơn.
- Với inbox Instagram hay tin nhắn Threads, làm tương tự: hễ khách nhắc tới bài viết nào thì ghi luôn tên bài.

### Cách 4: hỏi thẳng “anh chị biết shop qua đâu”

Nghe đơn giản nhưng đây là cách bắt được nhóm khách khó đo nhất: người đọc Threads lâu ngày rồi tự tìm đến. Có ba chỗ để hỏi:

1. **Form đặt hàng trên website:** thêm một ô chọn không bắt buộc, gồm Threads, TikTok, Facebook, Google, bạn bè giới thiệu, khác.
2. **Kịch bản chat:** sau khi chốt đơn, người trực chat hỏi nhẹ một câu, không hỏi trước khi tư vấn.
3. **Cuộc gọi xác nhận đơn:** nếu có gọi xác nhận, thêm câu hỏi này vào cuối.

Câu trả lời của khách không chính xác tuyệt đối, vì người ta hay nhớ kênh cuối cùng. Nhưng khi một tỷ lệ đều đặn khách nói “Threads”, đó là tín hiệu mạnh hơn mọi lượt thích.

### Cách 5: theo dõi lượng tìm kiếm tên thương hiệu

Khách đọc Threads rồi tự gõ tên thương hiệu trên Google hoặc trên sàn. Anh chị không đếm được từng người, nhưng nhìn được xu hướng trong Google Search Console và phần phân tích của sàn. Con số này tăng sau một loạt bài Threads, trong khi các kênh khác không đổi, là bằng chứng gián tiếp.

## Bảng tính hằng tuần: đo hiệu quả Threads trong 15 phút

Mọi cách trên chỉ có ích khi được ghi lại cùng một chỗ. Đội QHUB dùng một bảng tính đơn giản, mỗi dòng là một tuần:

| Cột | Lấy số ở đâu | Ghi chú |
| --- | --- | --- |
| Số bài đã đăng | Đếm trên tài khoản | Tách bài bán hàng và bài cho giá trị |
| Tổng lượt xem | Threads Insights | Chỉ để tham chiếu |
| Người theo dõi mới | Threads Insights | Tín hiệu nội dung |
| Phiên truy cập từ Threads | GA4, nguồn threads | Tín hiệu khách thật |
| Đơn hoặc form từ Threads | GA4 hoặc hệ thống đơn | Tín hiệu khách thật |
| Tin nhắn Zalo, inbox nhãn Threads | Người trực chat | Ghi cả số đã chốt |
| Số lần dùng mã riêng | Hệ thống đơn | Nếu có mã |
| Khách trả lời “biết qua Threads” | Form và kịch bản chat | Đếm theo đơn |
| Giờ công bỏ ra | Người viết tự ghi | Viết, trả lời bình luận, làm ảnh |

Từ bảng này, đội mình tính ba chỉ số:

**1. Khách thật mỗi tuần = Đơn từ Threads + Tin nhắn có nhãn Threads + Khách trả lời “biết qua Threads” (trừ phần trùng)**

Phần trùng là khách vừa nhắn Zalo vừa đặt hàng. Mỗi khách chỉ đếm một lần, theo số điện thoại.

**2. Khách trên 10.000 lượt xem = Khách thật ÷ Tổng lượt xem × 10.000**

Chỉ số này cho biết lượt xem của anh chị có chạm đúng người mua không. Nó tăng khi anh chị viết đúng tệp khách, kể cả khi lượt xem giảm.

**3. Giờ công trên mỗi khách = Giờ công ÷ Khách thật**

Threads gần như không tốn tiền quảng cáo, nhưng tốn thời gian. Nhân giờ công với chi phí một giờ của người làm là ra chi phí thật trên mỗi khách, để so với chi phí mỗi khách của quảng cáo hay KOC.

Ví dụ minh họa với **số giả định**, không phải số liệu tài khoản thật: một tuần đăng 10 bài, 25.000 lượt xem, 6 đơn website từ Threads, 9 cuộc trò chuyện Zalo có nhãn Threads (chốt 3), 2 khách nói biết qua Threads khi mua trên sàn, 1 khách bị trùng. Khách thật là 6 + 9 + 2 − 1 = 16 người. Khách trên 10.000 lượt xem là 6,4. Nếu bỏ ra 8 giờ công, mỗi khách tốn 0,5 giờ.

## Đọc kết quả sau 4–8 tuần: khi nào giữ, khi nào đổi cách?

Đừng kết luận sau một tuần. Tài khoản nhỏ có số rất nhiễu, đội mình chỉ so trung bình 4 tuần với 4 tuần trước.

| Sau 4–8 tuần thấy gì | Có thể đang xảy ra | Nên làm gì |
| --- | --- | --- |
| Lượt xem tăng, khách thật không tăng | Đang viết cho người cùng ngành hoặc người tò mò | Viết về nỗi lo của khách mua, không phải chuyện nghề nội bộ |
| Lượt xem thấp, khách thật đều | Tệp nhỏ nhưng đúng người | Giữ dạng bài, tăng tần suất vừa phải |
| Nhiều phiên truy cập, ít đơn | Trang đích không khớp bài viết | Đổi link về đúng trang sản phẩm, rút gọn bước đặt hàng |
| Nhiều tin nhắn, ít chốt | Trả lời chậm hoặc kịch bản yếu | Rút thời gian phản hồi, soạn lại câu trả lời mẫu |
| Khách nói “biết qua Threads” nhưng không có UTM nào | Khách tự tìm đến | Ghim bài giới thiệu, đặt link rõ hơn trên hồ sơ |
| Gần như không có khách sau 8 tuần | Sai tệp, sai điểm đến hoặc đăng chưa đều | Đổi một biến mỗi lần: chủ đề, dạng bài hoặc điểm đến |

Nguyên tắc “đổi một biến mỗi lần” rất quan trọng. Đổi cả chủ đề, giờ đăng, giọng văn cùng lúc thì không biết cái nào có tác dụng. Cách viết bài khiến người đọc muốn tìm hiểu tiếp mà không thấy bị bán hàng có trong bài [bán hàng mềm trên Threads mà không bị ghét](/kien-thuc/ban-hang-mem-tren-threads-ma-khong-bi-ghet/).

## Kinh nghiệm thực tế từ đội vận hành và lỗi hay gặp

Nhiều tài khoản thương hiệu đội mình từng vận hành mắc chung mấy lỗi sau khi đo hiệu quả Threads:

1. **Chỉ báo cáo lượt xem lên cấp trên.** Lượt xem đẹp vài tháng, rồi một ngày bị hỏi “Threads ra bao nhiêu đơn” mà không có số nào. Từ tuần đầu tiên hãy có cột khách thật, kể cả khi nó bằng 0.
2. **Gắn UTM cho link trong bài nhưng quên link trên hồ sơ.** Hồ sơ thường là chỗ được bấm nhiều nhất. Thiếu UTM ở đây là mất phần lớn dữ liệu.
3. **Người trực chat không ghi nguồn.** Ngày sale tin nhắn dồn dập, cuối tháng mọi khách thành “không rõ nguồn”. Hãy biến việc gắn nhãn thành bước bắt buộc trước khi báo giá.
4. **Mã riêng bị chia sẻ lên các trang tổng hợp mã.** Khi đó mã không còn đo được Threads. Nên đổi mã theo tháng, và để ý số lần dùng tăng đột biến không khớp với bài nào.
5. **Đếm trùng khách.** Một người nhắn Zalo, sau đó đặt trên website bằng mã riêng, rồi trả lời “biết qua Threads”, bị tính thành ba khách. Luôn khử trùng theo số điện thoại.
6. **Bỏ kênh quá sớm.** Threads là kênh chậm. Bỏ sau 3 tuần vì “không có đơn” thường là kết luận vội, nhất là khi chưa có cách đo nào ngoài lượt bấm link.

Một điều đội mình rút ra: con số khách thật từ Threads thường nhỏ hơn mong đợi, nhưng khách đến từ đây hay hỏi kỹ, ít hủy đơn và dễ quay lại. Vì vậy khi so với quảng cáo, nên nhìn thêm tỷ lệ mua lại sau 60–90 ngày chứ không chỉ chi phí mỗi đơn đầu tiên.

## Việc cần làm ngay tuần này

1. Gắn UTM cho mọi link trên hồ sơ Threads và trong các bài đang ghim, đặt nguồn là threads.
2. Tạo link Zalo có câu chào nhắc tới Threads, báo cho người trực chat gắn nhãn “Nguồn: Threads”.
3. Thêm ô “Anh chị biết shop qua đâu” vào form đặt hàng trên website, có lựa chọn Threads.
4. Quyết định có dùng mã riêng không; nếu ưu đãi đã chạm trần khuyến mại, dùng mã ghi nhận nguồn không giảm thêm.
5. Lập bảng tính theo mẫu ở trên, điền số của tuần này làm mốc, hẹn 15 phút mỗi thứ Hai để cập nhật.
6. Đặt lịch xem lại sau 8 tuần, so khách thật và giờ công trên mỗi khách với các kênh khác.

Các bài khác về nền tảng này nằm trong chủ đề [Threads](/kien-thuc/chu-de/threads/). QHUB Commerce (qhub.com.vn) vận hành gian hàng đa sàn, có đội media, đội vận hành sàn, đội KOC và đội host livestream, nên đội mình luôn đo mạng xã hội bằng khách và đơn hàng thật.
