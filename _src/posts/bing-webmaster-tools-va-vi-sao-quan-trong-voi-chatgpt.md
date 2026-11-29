---
title: "Bing Webmaster Tools và vì sao quan trọng với ChatGPT"
slug: bing-webmaster-tools-va-vi-sao-quan-trong-voi-chatgpt
topic: website-seo
keyword: "bing webmaster tools"
keywords: ["bing webmaster tools là gì", "indexnow bing", "báo cáo ai performance bing", "chatgpt có dùng bing không", "xác minh website trên bing"]
description: "Bing Webmaster Tools là gì, liên quan thế nào tới ChatGPT và Copilot; cách xác minh site, gửi sitemap, cài IndexNow, đọc AI Performance, kèm checklist."
date: 2026-11-30
updated: 2026-11-30
summary:
  - "Bing Webmaster Tools là công cụ miễn phí của Microsoft cho biết Bing thu thập, lập chỉ mục và hiển thị trang của website ra sao, tương tự Google Search Console."
  - "Trang trợ giúp của OpenAI cho biết ChatGPT search có gửi truy vấn đã ẩn danh tới nhà cung cấp tìm kiếm bên thứ ba như Bing; Copilot của Microsoft thì dựa trên chỉ mục Bing. Vì vậy trang chưa vào chỉ mục Bing là mất một cửa để được AI tìm thấy."
  - "Cài đặt cơ bản mất khoảng 30 phút: nhập website từ Google Search Console, gửi sitemap, cài IndexNow, kiểm tra vài URL bằng URL Inspection và rà robots.txt cho Bingbot, OAI-SearchBot."
  - "Từ 02/2026, Bing Webmaster Tools có báo cáo AI Performance (bản xem trước) đếm số lần trang được trích dẫn trong Copilot và tóm tắt AI của Bing; báo cáo này không đo ChatGPT."
faq:
  - q: "Bing Webmaster Tools có mất phí không?"
    a: "Không. Anh chị đăng nhập bằng tài khoản Microsoft, Google hoặc Facebook là dùng được. Mọi báo cáo, kể cả AI Performance đang ở dạng xem trước, đều miễn phí tính đến 11/2026."
  - q: "ChatGPT có dùng Bing để tìm kiếm không?"
    a: "Trang trợ giúp ChatGPT search của OpenAI cho biết ChatGPT dùng nhà cung cấp tìm kiếm bên thứ ba và có gửi truy vấn đã ẩn danh tới các nhà cung cấp như Bing, cùng nội dung từ đối tác. Một số thử nghiệm độc lập năm 2025–2026 còn ghi nhận dấu hiệu ChatGPT dùng kết quả từ Google. Tóm lại Bing là một nguồn, không phải nguồn duy nhất, và OpenAI không công bố đầy đủ danh sách."
  - q: "Đã có Google Search Console thì có cần Bing Webmaster Tools không?"
    a: "Nên có. Google Search Console chỉ cho biết tình trạng trên Google, còn Copilot và một phần câu trả lời của ChatGPT đi qua Bing. Nhập website từ Search Console sang Bing chỉ mất vài phút, không cần thêm file xác minh."
  - q: "IndexNow có giúp trang lên Google nhanh hơn không?"
    a: "Không. Tính đến 11/2026, Google không tham gia IndexNow. Giao thức này báo URL mới cho Bing và các công cụ tham gia khác như Yandex, Naver, Seznam. Với Google anh chị vẫn dùng sitemap và Search Console."
  - q: "Báo cáo AI Performance của Bing có cho biết ChatGPT trích dẫn website mình không?"
    a: "Không. Theo blog Bing Webmaster tháng 02/2026, báo cáo đếm lượt trích dẫn trong Microsoft Copilot, tóm tắt AI trên Bing và một số đối tác được chọn. Muốn biết khách từ ChatGPT sang website, anh chị lọc nguồn chatgpt.com trong Google Analytics 4."
sources:
  - title: "ChatGPT search – OpenAI Help Center"
    url: "https://help.openai.com/en/articles/9237897-chatgpt-search"
  - title: "Overview of OpenAI Crawlers – OpenAI"
    url: "https://developers.openai.com/api/docs/bots"
  - title: "Introducing AI Performance in Bing Webmaster Tools Public Preview – Bing Webmaster Blog"
    url: "https://blogs.bing.com/webmaster/February-2026/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview"
  - title: "New AI Visibility Insights in Bing Webmaster Tools: Intents, Topics, Citation Share, Compare – Bing Blog"
    url: "https://blogs.bing.com/search/June-2026/New-AI-Visibility-Insights-in-Bing-Webmaster-Tools-Intents-Topics-Citation-Share-Compare"
  - title: "Bing Webmaster Tools updates AI reporting with intents, topics, citation share and compare – Search Engine Land"
    url: "https://searchengineland.com/bing-webmaster-tools-updates-ai-reporting-with-intents-topics-citation-share-and-compare-480277"
  - title: "Easily Verify Your Site in Bing Webmaster Tools by Importing from Google Search Console – Bing Webmaster Blog"
    url: "https://blogs.bing.com/webmaster/september-2019/Import-sites-from-Search-Console-to-Bing-Webmaster-Tools"
  - title: "IndexNow Documentation – indexnow.org"
    url: "https://www.indexnow.org/documentation"
  - title: "Bing's new URL Inspection tool: What it does and why to use it – Search Engine Land"
    url: "https://searchengineland.com/bings-new-url-inspection-tool-what-it-does-and-why-to-use-it-338454"
  - title: "Keeping Content Discoverable with Sitemaps in AI Powered Search – Bing Webmaster Blog"
    url: "https://blogs.bing.com/webmaster/July-2025/Keeping-Content-Discoverable-with-Sitemaps-in-AI-Powered-Search"
  - title: "Announcing new options for webmasters to control usage of their content in Bing Chat – Bing Webmaster Blog"
    url: "https://blogs.bing.com/webmaster/september-2023/Announcing-new-options-for-webmasters-to-control-usage-of-their-content-in-Bing-Chat"
  - title: "ChatGPT using Google search – Search Engine Land"
    url: "https://searchengineland.com/guide/chatgpt-using-google-search"
---

**Bing Webmaster Tools là công cụ miễn phí của Microsoft cho anh chị biết Bing đã thu thập, lập chỉ mục và hiển thị trang web của mình ra sao; nó quan trọng với ChatGPT vì OpenAI xác nhận ChatGPT search có dùng nhà cung cấp tìm kiếm bên thứ ba như Bing, còn Copilot của Microsoft thì dựa trên chỉ mục Bing.** Trang chưa vào chỉ mục Bing là mất một cửa để trợ lý AI tìm thấy. Cài đặt cơ bản chỉ mất khoảng 30 phút nếu anh chị đã có Google Search Console.

Ở Việt Nam, Bing chỉ chiếm phần nhỏ lượt tìm kiếm. Nhưng khi khách bắt đầu hỏi ChatGPT, Copilot thay vì gõ Google, chỉ mục Bing có thêm vai trò mới. Phần liên hệ với AI dưới đây mình viết đúng mức nguồn xác nhận, tính đến 11/2026.

## Bing Webmaster Tools là gì và khác Google Search Console ở đâu?

Bing Webmaster Tools là bảng điều khiển dành cho chủ website trên công cụ tìm kiếm Bing. Anh chị đăng nhập bằng tài khoản Microsoft, Google hoặc Facebook, thêm website, xác minh quyền sở hữu, rồi xem số liệu.

Nếu anh chị đã quen [Google Search Console](/kien-thuc/google-search-console-cai-dat-va-doc-bao-cao/), Bing Webmaster Tools gần như cùng một bộ khung.

| Việc cần làm | Google Search Console | Bing Webmaster Tools |
|---|---|---|
| Xem lượt hiển thị, lượt nhấp, vị trí | Báo cáo Hiệu suất | Search Performance |
| Kiểm tra một URL đã vào chỉ mục chưa | Kiểm tra URL | URL Inspection |
| Gửi sitemap | Có | Có, nhập được từ Search Console |
| Báo URL mới ngay lập tức | Không có giao thức mở | IndexNow, URL Submission |
| Số liệu về câu trả lời AI | Báo cáo AI trong Search Console (Google) | AI Performance cho Copilot và tóm tắt AI của Bing (xem trước từ 02/2026) |
| Liên quan tới trợ lý AI nào | Gemini, AI Overviews | Copilot, một phần ChatGPT search |

Hai công cụ không thay thế nhau. Website bán hàng nên có cả hai.

## Chỉ mục Bing liên quan thế nào tới ChatGPT và Copilot?

Phần này dễ bị nói quá, nên mình tách rõ cái đã được xác nhận và cái còn là suy đoán.

**Điều OpenAI xác nhận.** Trang trợ giúp ChatGPT search của OpenAI (tính đến 11/2026) cho biết ChatGPT dùng nhà cung cấp tìm kiếm bên thứ ba, cùng nội dung do đối tác cung cấp, và có gửi truy vấn đã được ẩn danh tới các nhà cung cấp như Bing. Nghĩa là Bing là một nguồn mà ChatGPT dùng để tìm trang.

**Điều OpenAI không nói.** OpenAI không công bố danh sách đầy đủ các nhà cung cấp, cũng không nói Bing chiếm bao nhiêu phần. Một số thử nghiệm độc lập năm 2025–2026, được Search Engine Land và vài hãng công cụ SEO đăng lại, ghi nhận dấu hiệu ChatGPT còn dùng kết quả từ Google. Vậy cách nói đúng là: **Bing là một trong các nguồn**, không phải nguồn duy nhất.

**Bot riêng của OpenAI.** Ngoài nguồn tìm kiếm, ChatGPT còn có bot riêng là OAI-SearchBot. Theo tài liệu về các bot của OpenAI, trang chặn OAI-SearchBot sẽ không hiện trong câu trả lời tìm kiếm của ChatGPT, chỉ có thể hiện dạng link điều hướng. Nên dù trang đã vào chỉ mục Bing, chặn OAI-SearchBot vẫn làm anh chị vắng mặt.

**Copilot thì rõ hơn.** Microsoft Copilot là sản phẩm của Microsoft, lấy thông tin web qua Bing. Báo cáo AI Performance trong Bing Webmaster Tools đo chính lượt trích dẫn trên Copilot và tóm tắt AI của Bing.

Nguyên tắc đội QHUB dùng: trang không vào chỉ mục Bing thì mất một cửa trên ChatGPT và gần như mất cửa trên Copilot. Có trong chỉ mục Bing cũng không bảo đảm được AI nhắc tới, vì còn tùy nội dung có trả lời đúng câu hỏi, có đáng tin không. Phần nội dung đó đội mình đã viết trong bài [GEO là gì](/kien-thuc/geo-la-gi-toi-uu-de-chatgpt-gemini-nhac-toi-thuong-hieu/).

## Cài Bing Webmaster Tools từng bước

### Bước 1: Thêm và xác minh website

Bing có nhiều cách xác minh: nhập từ Google Search Console, file XML đặt ở thư mục gốc, thẻ meta trong phần head, hoặc bản ghi CNAME trong DNS (hệ thống tên miền).

Cách nhanh nhất là **nhập từ Google Search Console**. Bing có tính năng này từ 09/2019. Anh chị đăng nhập Google, cho phép Bing đọc danh sách website đã xác minh, chọn website cần thêm. Bing nhập luôn sitemap đã khai trong Search Console. Không cần đặt thêm file hay sửa mã nguồn.

Chưa có Search Console thì dùng file XML hoặc thẻ meta. Đội mình thích file XML hơn, vì đổi giao diện mà mất thẻ meta là mất xác minh.

### Bước 2: Gửi sitemap

Sitemap là file liệt kê các URL anh chị muốn công cụ tìm kiếm lập chỉ mục. Nếu đã nhập từ Search Console, kiểm tra lại trong mục Sitemaps xem Bing đã đọc chưa, có báo lỗi gì không.

Blog Bing Webmaster tháng 07/2025 nhấn mạnh vai trò của sitemap trong thời tìm kiếm bằng AI, đặc biệt trường `lastmod` (ngày sửa cuối). Ngày này phải đúng ngày nội dung thay đổi thật. Cách viết sitemap chi tiết có trong bài [sitemap, robots.txt và llms.txt](/kien-thuc/sitemap-robots-txt-va-llms-txt-khai-bao-cho-google-va-ai/).

### Bước 3: Cài IndexNow

IndexNow là giao thức mở do Microsoft Bing và Yandex khởi xướng năm 2021, cho phép website chủ động báo cho công cụ tìm kiếm URL nào vừa thêm, sửa hoặc xóa. Theo indexnow.org, URL gửi cho một công cụ tham gia sẽ được chia sẻ cho các công cụ tham gia khác. Google không tham gia, tính đến 11/2026.

Cách cài gồm ba việc:

1. Tạo một khóa (key) là chuỗi ký tự ngẫu nhiên, theo tài liệu IndexNow dài từ 8 đến 128 ký tự.
2. Lưu khóa thành file `<khóa>.txt` ở thư mục gốc website, nội dung file đúng bằng khóa.
3. Mỗi khi có trang mới hoặc sửa, gửi danh sách URL tới địa chỉ IndexNow. Theo tài liệu, một lần gửi được tối đa 10.000 URL.

Mã trả về: 200 là đã nhận, 202 là đã nhận nhưng còn chờ xác minh khóa, 403 là khóa không hợp lệ, 429 là gửi quá dày. WordPress có plugin làm sẵn; website tự code xem ví dụ qhub.com.vn ở phần sau.

### Bước 4: Kiểm tra vài URL bằng URL Inspection

URL Inspection cho biết một URL đã vào chỉ mục Bing chưa, Bingbot thấy gì khi đọc trang, có lỗi gì không. Công cụ này ra mắt cùng bản Bing Webmaster Tools làm mới năm 2020.

Đội mình kiểm tra năm trang mẫu: trang chủ, một danh mục, một sản phẩm, một bài mới, một bài cũ nhiều lượt xem. Trang nào báo "đã phát hiện nhưng chưa thu thập" thì xem lại liên kết nội bộ và chất lượng nội dung, đừng gửi lại liên tục.

## Báo cáo AI Performance: xem website được Copilot trích dẫn bao nhiêu lần

Theo blog Bing Webmaster tháng 02/2026, Bing đưa báo cáo AI Performance vào dạng xem trước công khai (public preview). Báo cáo đếm số lần nội dung website được trích dẫn trong Microsoft Copilot, các bản tóm tắt AI trên Bing và một số đối tác được chọn. Các chỉ số chính gồm tổng lượt trích dẫn, số trang được trích dẫn, các truy vấn mà AI dùng để tìm nội dung (Bing gọi là grounding queries), và xu hướng theo thời gian của từng trang.

Đến 06/2026, theo thông báo trên blog Bing và tin của Search Engine Land, báo cáo có thêm bốn góc nhìn: **Intents** (nhóm truy vấn theo ý định), **Topics** (nhóm theo chủ đề), **Citation Share** (tỷ lệ trích dẫn của website) và **Compare** (so sánh). Tên mục và cách tính có thể còn thay đổi vì vẫn là bản xem trước. Anh chị xem trực tiếp trong tài khoản để biết bản hiện hành.

Ba điều cần nhớ khi đọc báo cáo này:

- **Nó không đo ChatGPT.** Báo cáo chỉ nói về hệ sinh thái của Microsoft. Muốn biết khách từ ChatGPT, lọc nguồn `chatgpt.com` trong Google Analytics 4.
- **Trích dẫn không phải lượt nhấp.** Trang được trích dẫn nhiều mà ít người bấm sang là chuyện bình thường. Đừng lấy số trích dẫn làm doanh thu.
- **Grounding queries là mỏ ý tưởng.** Đó là các câu mà AI tự đặt ra khi tìm thông tin. Truy vấn nào liên quan sản phẩm mà website chưa có trang trả lời rõ, đó là bài nên viết tiếp.

Website mới, ít bài, có thể chưa thấy số liệu nào. Cứ cài sớm để có mốc so sánh về sau.

## robots.txt cho Bingbot và OAI-SearchBot: mở đúng cửa

robots.txt là file đặt ở gốc website, nói với bot thư mục nào được đọc, thư mục nào không. Liên quan tới bài này có hai bot phải chú ý:

- **Bingbot**: bot thu thập của Bing. Chặn Bingbot là tự rời khỏi chỉ mục Bing, kéo theo Copilot.
- **OAI-SearchBot**: bot tìm kiếm của ChatGPT. Chặn bot này thì theo OpenAI, trang không hiện trong câu trả lời tìm kiếm của ChatGPT.

GPTBot là bot khác của OpenAI, dùng thu thập dữ liệu có thể dùng huấn luyện mô hình. Chặn hay mở GPTBot là lựa chọn riêng, không quyết định việc hiện trong ChatGPT search.

Lưu ý kỹ thuật: theo chuẩn robots.txt (RFC 9309), bot chỉ làm theo nhóm quy tắc khớp tên nó cụ thể nhất. Tách riêng nhóm `User-agent: Bingbot` thì Bingbot bỏ qua các dòng Disallow ở nhóm `*`. robots.txt của qhub.com.vn gom mọi bot vào một nhóm:

```
User-agent: *
User-agent: Bingbot
User-agent: OAI-SearchBot
User-agent: GPTBot
User-agent: ChatGPT-User
Allow: /
Disallow: /_src/
Disallow: /_tools/

Sitemap: https://qhub.com.vn/sitemap.xml
```

Đây là bản rút gọn. File thật còn liệt kê Googlebot, Google-Extended, ClaudeBot, PerplexityBot và vài bot khác trong cùng nhóm.

Muốn hạn chế Bing dùng nội dung trong câu trả lời AI, Bing có hai thẻ meta NOCACHE và NOARCHIVE, công bố từ 09/2023, mỗi thẻ giới hạn ở mức khác nhau. Website bán hàng muốn được nhắc tới thì không nên dùng.

## Ví dụ thật: qhub.com.vn tự báo IndexNow sau mỗi bài đăng

Mục Kiến thức của qhub.com.vn đăng bài đều đặn, nên đội mình tự động hóa phần báo Bing. Việc này chạy bằng một workflow GitHub Actions (quy trình tự động chạy trên máy chủ của GitHub mỗi khi mã nguồn thay đổi). Mô tả dưới đây đúng với file cấu hình trong kho mã, tính đến 30/11/2026:

1. **Khi nào chạy.** Mỗi lần có bài mới được đẩy lên nhánh chính trong thư mục bài viết. Ngoài ra có thể chạy tay với danh sách URL tùy chọn.
2. **Lấy danh sách URL.** Workflow so sánh với lần đẩy trước, lấy các bài vừa thêm, đổi thành địa chỉ `/kien-thuc/<slug>/`, và luôn thêm trang danh sách `/kien-thuc/`.
3. **Chờ trang lên sóng.** Với từng URL, workflow gọi thử mỗi 15 giây, tối đa 40 lần, tức khoảng 10 phút, cho tới khi trang trả về HTTP 200 (mở được bình thường). Trang nào quá 10 phút chưa lên thì bị ghi vào danh sách lỗi và cảnh báo.
4. **Kiểm tra file khóa.** Workflow đọc file khóa ở thư mục gốc website. Nội dung không khớp khóa thì dừng hẳn, không gửi.
5. **Gửi cho Bing.** Chỉ những URL đã trả về 200 mới được gửi lên địa chỉ IndexNow của Bing. Bing trả 200 hoặc 202 thì ghi "đã gửi thành công", mã khác thì cảnh báo.

Vì sao chờ 200 rồi mới gửi? Website cần vài phút để triển khai, gửi lúc trang còn lỗi 404 là mời Bingbot tới đọc trang trống. Kiểm tra file khóa thì tránh lỗi 403 âm thầm khi ai đó lỡ xóa file.

Cùng kho mã còn có `robots.txt` như trên và `llms.txt`, file tóm tắt doanh nghiệp cho trợ lý AI đọc, tự sinh lại mỗi lần đăng bài. Mình chia sẻ quy trình, không công bố số liệu truy cập.

## Lỗi hay gặp khi dùng Bing Webmaster Tools

Đây là những lỗi đội QHUB gặp nhiều khi rà website cho các gian hàng có kênh riêng.

- **Chỉ cài Google, bỏ quên Bing.** Phổ biến nhất. Website không có lỗi gì, chỉ là chưa ai khai báo với Bing, nên Bing đọc chậm và ít.
- **Chặn Bingbot bằng tường lửa hoặc CDN.** CDN là mạng phân phối nội dung, như Cloudflare. robots.txt mở nhưng lớp bảo mật trả lỗi 403 cho bot lạ. URL Inspection sẽ báo không đọc được trang.
- **Chặn OAI-SearchBot khi chỉ muốn chặn huấn luyện.** Muốn không cho dùng nội dung để huấn luyện thì chặn GPTBot, giữ OAI-SearchBot.
- **Gửi IndexNow cả trang chưa lên sóng.** Gửi ngay lúc vừa bấm đăng, trang còn 404. Nên kiểm tra mã 200 trước như ví dụ ở trên.
- **Gửi lại cùng một URL liên tục.** IndexNow dùng để báo thay đổi, không phải nút "ưu tiên". Gửi dày dễ gặp mã 429.

## Checklist cài đặt và việc cần làm tuần này

Checklist đội mình dùng khi cài cho một website:

| Việc | Làm ở đâu | Thời gian | Dấu hiệu đã xong |
|---|---|---|---|
| Thêm website, xác minh | Bing Webmaster Tools, nhập từ Search Console | 5 phút | Website hiện trong danh sách, đã xác minh |
| Kiểm tra sitemap | Mục Sitemaps | 5 phút | Trạng thái thành công, số URL khớp |
| Rà robots.txt | File ở gốc website | 10 phút | Không chặn Bingbot, OAI-SearchBot |
| Thử bot qua tường lửa, CDN | URL Inspection | 5 phút | Đọc được trang, không lỗi 403 |
| Cài IndexNow | File khóa ở gốc, plugin hoặc tự động hóa | 15–60 phút | Bing trả mã 200 hoặc 202 |
| Kiểm tra 5 URL mẫu | URL Inspection | 10 phút | Đã vào chỉ mục hoặc biết lý do chưa vào |
| Bật theo dõi AI Performance | Mục AI Performance | 2 phút | Có dữ liệu, hoặc ghi chú ngày bắt đầu |
| Lọc nguồn ChatGPT | Google Analytics 4 | 10 phút | Có báo cáo nguồn chatgpt.com |

Việc cần làm ngay tuần này:

1. **Thứ Hai:** nhập website từ Google Search Console sang Bing Webmaster Tools, kiểm tra sitemap đã được đọc.
2. **Thứ Ba:** mở robots.txt, chắc chắn Bingbot và OAI-SearchBot không bị chặn. Hỏi đơn vị kỹ thuật về tường lửa, CDN.
3. **Thứ Tư:** cài IndexNow. Website WordPress dùng plugin; website tự code làm theo năm bước ở ví dụ qhub.com.vn.
4. **Thứ Năm:** chạy URL Inspection cho năm trang mẫu, ghi lại trang nào chưa vào chỉ mục.
5. **Cuối tuần:** mở AI Performance, ghi lại con số đầu tiên (kể cả bằng 0) để so sánh sau một tháng.

Anh chị muốn xem bức tranh rộng hơn về cách để trợ lý AI giới thiệu doanh nghiệp, đọc thêm bài [làm sao để ChatGPT và Gemini giới thiệu doanh nghiệp của bạn](/kien-thuc/lam-sao-de-chatgpt-va-gemini-gioi-thieu-doanh-nghiep-cua-ban/), hoặc xem các bài khác trong chủ đề [Website và SEO](/kien-thuc/chu-de/website-seo/). QHUB Commerce (qhub.com.vn) vận hành gian hàng đa sàn, có đội media, đội vận hành sàn, đội KOC và đội host livestream.
