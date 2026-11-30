---
title: "Checklist SEO website trước khi ra mắt"
slug: checklist-seo-website-truoc-khi-ra-mat
topic: website-seo
keyword: "checklist seo"
keywords: ["checklist seo website mới", "kiểm tra seo trước khi ra mắt website", "seo kỹ thuật khi chạy web mới", "việc cần làm sau khi ra mắt website"]
description: "Checklist SEO trước khi ra mắt website: kỹ thuật, nội dung on-page, đo lường và 7 ngày đầu, kèm bảng kiểm tra, công cụ và cột đạt/chưa để tick từng mục."
date: 2026-12-01
updated: 2026-12-01
summary:
  - "Checklist SEO trước ngày ra mắt gồm bốn nhóm: kỹ thuật, nội dung trên từng trang, công cụ đo lường và việc theo dõi trong 7 ngày đầu."
  - "Lỗi đắt nhất là quên gỡ thẻ noindex hoặc dòng chặn trong robots.txt của bản thử nghiệm, khiến Google không đưa trang nào lên kết quả."
  - "Ngưỡng Core Web Vitals đang áp dụng theo web.dev: LCP từ 2,5 giây trở xuống, INP từ 200 mili giây trở xuống, CLS từ 0,1 trở xuống, tính ở phân vị 75."
  - "Từ khoảng tháng 5/2026, theo Search Engine Roundtable và Search Engine Land, Google không còn hiện kết quả FAQ mở rộng, nên dữ liệu có cấu trúc nên ưu tiên Product và Organization."
faq:
  - q: "Checklist SEO trước khi ra mắt website gồm những gì?"
    a: "Gồm bốn nhóm. Kỹ thuật: HTTPS, robots.txt, noindex, sitemap, canonical, chuyển hướng 301, trang 404, tốc độ và giao diện điện thoại. Nội dung: tiêu đề, mô tả, H1, URL, alt ảnh, dữ liệu có cấu trúc. Đo lường: Google Search Console, GA4, Bing Webmaster Tools. Cuối cùng là lịch theo dõi 7 ngày sau ra mắt."
  - q: "Ngưỡng Core Web Vitals hiện nay là bao nhiêu?"
    a: "Theo web.dev, mức tốt là LCP từ 2,5 giây trở xuống, INP từ 200 mili giây trở xuống và CLS từ 0,1 trở xuống. Một trang được tính là đạt khi ít nhất 75% lượt truy cập nằm trong mức tốt, xét riêng điện thoại và máy tính. INP thay cho FID từ ngày 12/3/2024."
  - q: "Có cần chặn Google khi website còn đang làm thử không?"
    a: "Nên chặn, tốt nhất bằng mật khẩu hoặc thẻ noindex trên bản thử nghiệm. Việc quan trọng là gỡ chặn ngay trước khi ra mắt. Theo Google, nếu robots.txt chặn trang thì Google không đọc được thẻ noindex, nên đừng dùng cả hai một cách lẫn lộn."
  - q: "Website mới bao lâu thì lên Google?"
    a: "Không có mốc cố định. Với website mới, anh chị gửi sitemap và yêu cầu lập chỉ mục vài trang chính trong Search Console để Google biết sớm hơn. Sau 7 ngày, xem báo cáo Trang trong Search Console để biết trang nào đã được lập chỉ mục và lý do trang nào chưa."
  - q: "Năm 2026 còn nên khai báo FAQPage không?"
    a: "Kết quả FAQ dạng mở rộng không còn hiện trên Google từ khoảng tháng 5/2026, theo Search Engine Roundtable. Phần hỏi đáp hiển thị trên trang vẫn có ích cho người đọc và cho các trợ lý AI. Khi ra mắt, nên ưu tiên khai Product cho trang sản phẩm và Organization cho trang chủ."
sources:
  - title: "Web Vitals – web.dev"
    url: "https://web.dev/articles/vitals"
  - title: "Interaction to Next Paint becomes a Core Web Vital on March 12 – web.dev"
    url: "https://web.dev/blog/inp-cwv-march-12"
  - title: "Block Search indexing with noindex – Google Search Central"
    url: "https://developers.google.com/search/docs/advanced/crawling/block-indexing"
  - title: "How to move a site – Google Search Central"
    url: "https://developers.google.com/search/docs/advanced/crawling/what-is-site-move"
  - title: "Google Search Drops FAQ Rich Results In Search & Search Console – Search Engine Roundtable"
    url: "https://www.seroundtable.com/google-drops-faq-rich-results-41298.html"
  - title: "Google to no longer support FAQ rich results – Search Engine Land"
    url: "https://searchengineland.com/google-to-no-longer-support-faq-rich-results-476957"
  - title: "Core Web Vitals report – Search Console Help"
    url: "https://support.google.com/webmasters/answer/9205520"
  - title: "IndexNow Documentation – indexnow.org"
    url: "https://www.indexnow.org/documentation"
---

**Checklist SEO trước khi ra mắt website là danh sách kiểm tra để chắc rằng Google vào được, hiểu đúng và đo được website ngay từ ngày đầu: kỹ thuật (HTTPS, robots.txt, noindex, sitemap, canonical, 301, 404, tốc độ), nội dung trên từng trang (tiêu đề, mô tả, H1, URL, ảnh, dữ liệu có cấu trúc), công cụ đo lường (Search Console, GA4, Bing Webmaster Tools) và lịch theo dõi 7 ngày sau ra mắt.** Làm đủ trước ngày bấm nút thì nhẹ hơn rất nhiều so với sửa sau khi Google đã thu thập sai.

Bài này là bản checklist đội QHUB dùng khi dựng web. Ví dụ thật lấy từ qhubherbal.com, website bán hàng riêng của thương hiệu trà QHUB HERBAL do chính đội mình xây. Mình chỉ kể quy trình, không nói về lượt truy cập.

Đội mình chia checklist SEO làm bốn nhóm, mỗi nhóm trả lời một câu hỏi:

1. **Kỹ thuật:** Google có vào được website và hiểu đúng đâu là trang chính không?
2. **Nội dung trên trang (on-page):** mỗi trang đã nói rõ nó là gì, bán gì, cho ai chưa?
3. **Đo lường:** khi khách bắt đầu vào, mình có thấy họ đến từ đâu và làm gì không?
4. **7 ngày sau ra mắt:** những lỗi chỉ lộ ra khi web đã chạy thật được phát hiện kịp không?

Nhóm kỹ thuật làm trước, vì sai ở đây thì nội dung hay đến đâu cũng không lên. Nhóm đo lường cài trước ngày ra mắt, vì dữ liệu tuần đầu không lấy lại được.

## Nhóm kỹ thuật: Google có vào được và hiểu đúng website không?

### HTTPS, robots.txt và thẻ noindex của bản thử nghiệm

**HTTPS** là giao thức mã hóa kết nối, trình duyệt hiện biểu tượng ổ khóa. Kiểm tra cả bốn kiểu gõ: có và không có `www`, có và không có `https`. Cả bốn phải về đúng một địa chỉ chính bằng chuyển hướng 301.

**robots.txt** là tệp văn bản đặt ở gốc tên miền, báo cho máy tìm kiếm phần nào được và không được thu thập. Bản thử nghiệm (staging) thường có dòng `Disallow: /` để chặn toàn bộ. Khi chuyển sang tên miền thật, dòng này hay bị mang theo.

**noindex** là thẻ báo Google đừng đưa trang vào kết quả tìm kiếm. Nó có thể nằm trong thẻ `<meta name="robots">` của trang hoặc trong tiêu đề HTTP `X-Robots-Tag`. Nhiều nền tảng có một ô "Ngăn công cụ tìm kiếm lập chỉ mục" bật sẵn khi đang làm thử.

Một điểm Google nói rõ trong tài liệu về noindex: nếu robots.txt chặn trang thì Googlebot không đọc được trang, nên cũng không thấy thẻ noindex. Vì vậy trước ngày ra mắt, anh chị kiểm tra cả hai chỗ. Chi tiết cách viết tệp có trong bài [sitemap, robots.txt và llms.txt](/kien-thuc/sitemap-robots-txt-va-llms-txt-khai-bao-cho-google-va-ai/).

### Sitemap, canonical, chuyển hướng 301 và trang 404

**Sitemap.xml** là tệp liệt kê các URL anh chị muốn Google biết. Chỉ đưa vào URL trả mã 200, không có noindex, đúng bản HTTPS. Khai đường dẫn sitemap ở cuối robots.txt.

**Canonical** là thẻ cho Google biết đâu là bản chính khi nhiều URL có nội dung giống nhau. Mỗi trang nên tự trỏ canonical về chính nó, dùng địa chỉ đầy đủ có `https`. Lỗi hay gặp là mọi trang đều trỏ canonical về trang chủ, do mẫu giao diện viết cứng.

**Chuyển hướng 301** là chuyển hướng vĩnh viễn, báo cho Google rằng trang cũ đã chuyển hẳn sang địa chỉ mới. Nếu thay web cũ, hãy xuất danh sách URL cũ ra bảng tính và ghép từng dòng với URL mới gần nghĩa nhất. Đừng đẩy tất cả về trang chủ. Hướng dẫn chuyển website của Google khuyên giữ chuyển hướng càng lâu càng tốt, thường ít nhất một năm. Nếu đổi tên miền, dùng thêm công cụ Thay đổi địa chỉ trong Search Console.

**Trang 404** là trang báo không tìm thấy. Hai việc cần kiểm tra: trang có nút dẫn về danh mục hoặc ô tìm kiếm, và máy chủ trả đúng mã 404. Trang báo lỗi mà vẫn trả mã 200 bị Google coi là "soft 404" (lỗi 404 mềm), gây nhiễu báo cáo.

### Tốc độ, Core Web Vitals và giao diện điện thoại

**Core Web Vitals** là bộ ba chỉ số Google dùng để đo trải nghiệm thật của người dùng. Đến 12/2026, ngưỡng tốt theo web.dev như sau:

| Chỉ số | Đo cái gì | Tốt | Kém |
| --- | --- | --- | --- |
| LCP (Largest Contentful Paint) | Thời gian hiện phần nội dung lớn nhất, thường là ảnh đầu trang | ≤ 2,5 giây | > 4 giây |
| INP (Interaction to Next Paint) | Độ nhạy khi bấm, chạm | ≤ 200 ms | > 500 ms |
| CLS (Cumulative Layout Shift) | Mức bố cục bị xô lệch khi tải | ≤ 0,1 | > 0,25 |

Trang được tính là đạt khi ít nhất 75% lượt truy cập nằm trong mức tốt. INP thay cho chỉ số FID từ ngày 12/3/2024. Web mới chưa có khách thì chưa có dữ liệu thực tế, nên trước ngày ra mắt anh chị dùng PageSpeed Insights và Lighthouse để chẩn đoán, sửa những lỗi lớn: ảnh quá nặng, ảnh đầu trang bị tải chậm, ảnh không khai kích thước, script chat và pixel chạy quá sớm. Cách sửa từng chỉ số có trong bài [tốc độ website và Core Web Vitals](/kien-thuc/toc-do-website-va-core-web-vitals/).

Về điện thoại: Google chủ yếu dùng bản hiển thị trên điện thoại để lập chỉ mục. Mở từng loại trang trên máy thật. Chữ đủ to, nút đủ lớn để chạm, không có khung bật lên che nội dung, bản điện thoại không bị lược bớt nội dung so với bản máy tính.

## Nhóm nội dung on-page: mỗi trang đã nói rõ mình là gì chưa?

**On-page** là những gì nằm trên chính trang: chữ, ảnh, thẻ tiêu đề, cấu trúc. Đội mình rà theo từng loại trang (trang chủ, danh mục, sản phẩm, bài viết) thay vì từng trang lẻ, vì lỗi thường nằm ở mẫu giao diện.

- **Title (tiêu đề trang):** mỗi trang một tiêu đề riêng, có tên sản phẩm hoặc chủ đề ở đầu, khoảng 50–60 ký tự. Không để cả trăm trang cùng tên thương hiệu.
- **Meta description (mô tả trang):** đoạn mô tả ngắn có thể hiện dưới tiêu đề trên Google. Viết riêng cho trang chủ, danh mục và sản phẩm chủ lực.
- **H1:** mỗi trang đúng một thẻ H1, nói rõ trang là gì. Lỗi hay gặp là logo được bọc trong H1 ở mọi trang.
- **URL:** ngắn, không dấu, có từ khóa, chốt quy tắc trước khi ra mắt vì đổi sau rất mệt.
- **Ảnh:** tên tệp có nghĩa, thuộc tính alt (mô tả ảnh bằng chữ) nói đúng ảnh có gì, dung lượng đã nén.
- **Liên kết nội bộ:** không có trang nào "mồ côi", tức trang không được trang nào khác trỏ tới.

### Dữ liệu có cấu trúc nên khai gì khi ra mắt?

**Dữ liệu có cấu trúc (schema)** là đoạn mã mô tả nội dung trang theo chuẩn schema.org để máy tìm kiếm đọc dễ hơn. Khi ra mắt, đội mình ưu tiên ba loại:

- **Organization** trên trang chủ: tên, logo, địa chỉ web, các trang mạng xã hội chính thức.
- **Product** trên trang sản phẩm: tên, ảnh, giá, tình trạng còn hàng. Giá trong mã phải khớp giá hiển thị.
- **BreadcrumbList** cho đường dẫn phân cấp "Trang chủ › Sản phẩm › Tên sản phẩm".

Còn **FAQPage** thì đã khác trước. Theo Search Engine Roundtable và Search Engine Land, khoảng tháng 5/2026 Google ngừng hiển thị kết quả FAQ dạng mở rộng cho mọi website và bỏ báo cáo liên quan trong Search Console. Phần hỏi đáp trên trang vẫn nên giữ vì có ích cho người đọc và cho các trợ lý AI trích dẫn, nhưng đừng kỳ vọng khối hỏi đáp xổ xuống trên Google nữa. Chi tiết từng loại có trong bài [dữ liệu có cấu trúc cho website bán hàng](/kien-thuc/du-lieu-co-cau-truc-schema-cho-website-ban-hang/).

## Nhóm đo lường: cài công cụ trước, đừng đợi có khách

- **Google Search Console:** công cụ miễn phí của Google cho biết trang nào đã được lập chỉ mục, khách tìm từ khóa gì, có lỗi gì. Xác minh theo kiểu "Miền" (Domain) để gom cả `www` và không `www`. Hướng dẫn chi tiết có trong bài [Google Search Console: cài đặt và đọc báo cáo](/kien-thuc/google-search-console-cai-dat-va-doc-bao-cao/).
- **GA4 (Google Analytics 4):** đo khách vào web làm gì. Ngoài mã đo cơ bản, phải cài sự kiện cho hành động quan trọng nhất, ví dụ gửi biểu mẫu đặt hàng, rồi đánh dấu là sự kiện chính. Kiểm tra trong báo cáo Thời gian thực bằng cách tự đặt thử một đơn.
- **Bing Webmaster Tools:** công cụ tương tự Search Console của Bing, có thể nhập trang web thẳng từ Search Console. Đáng làm vì Bing là một nguồn dữ liệu của nhiều công cụ tìm kiếm và trợ lý AI.
- **IndexNow:** giao thức để website chủ động báo cho Bing và một số công cụ tìm kiếm khác mỗi khi có URL mới, URL sửa hoặc xóa. Website cần một tệp khóa đặt ở gốc tên miền.

Ở qhub.com.vn, đội mình gắn IndexNow vào quy trình đăng bài: bài mới lên, hệ thống kiểm tra trang trả mã 200 rồi tự báo Bing.

## Bảng checklist SEO website trước khi ra mắt

Anh chị in bảng này ra, mỗi hạng mục giao một người, tick cột cuối khi xong.

| Hạng mục | Kiểm tra thế nào | Công cụ | Đạt/Chưa |
| --- | --- | --- | --- |
| HTTPS và địa chỉ chính | Gõ 4 kiểu (http, https, có và không www), tất cả về một địa chỉ bằng 301 | Trình duyệt, công cụ kiểm tra chuyển hướng | ☐ |
| robots.txt | Mở `tên-miền/robots.txt`, không còn `Disallow: /`, có dòng khai sitemap | Trình duyệt, Search Console | ☐ |
| Gỡ noindex | Xem mã nguồn trang chủ, danh mục, sản phẩm; kiểm tra ô chặn của nền tảng | Kiểm tra URL trong Search Console | ☐ |
| Sitemap.xml | Chỉ có URL mã 200, đúng bản HTTPS, không có trang noindex | Trình duyệt, Search Console | ☐ |
| Canonical | Mỗi trang tự trỏ về chính nó, không trỏ hàng loạt về trang chủ | Xem mã nguồn, Screaming Frog | ☐ |
| Chuyển hướng 301 | Bảng ghép URL cũ – URL mới; thử ngẫu nhiên 20 URL cũ | Bảng tính, công cụ thu thập | ☐ |
| Trang 404 | Gõ một URL không tồn tại: hiện trang 404 và trả mã 404 | Trình duyệt, công cụ xem mã phản hồi | ☐ |
| Core Web Vitals | Trang chủ và sản phẩm chủ lực không có lỗi lớn về ảnh, script | PageSpeed Insights, Lighthouse | ☐ |
| Điện thoại | Mở mọi loại trang trên máy thật, bấm thử nút mua, biểu mẫu | Điện thoại thật | ☐ |
| Title, meta description | Không trùng, có tên sản phẩm hoặc chủ đề | Screaming Frog, xem mã nguồn | ☐ |
| H1 và URL | Mỗi trang 1 H1; URL không dấu, đúng quy tắc đã chốt | Xem mã nguồn | ☐ |
| Ảnh và alt | Ảnh đã nén, có kích thước, alt mô tả đúng | Lighthouse, xem mã nguồn | ☐ |
| Dữ liệu có cấu trúc | Organization, Product, BreadcrumbList không lỗi; giá khớp | Rich Results Test, Schema Markup Validator | ☐ |
| Search Console | Đã xác minh kiểu Miền, đã gửi sitemap | Google Search Console | ☐ |
| GA4 | Có sự kiện đặt hàng, đánh dấu sự kiện chính, đặt thử thấy ngay | GA4 Thời gian thực | ☐ |
| Bing và IndexNow | Đã nhập từ Search Console, tệp khóa IndexNow trả mã 200 | Bing Webmaster Tools | ☐ |

## Kinh nghiệm thực tế từ đội vận hành khi dựng qhubherbal.com

Khi dựng qhubherbal.com, website bán hàng riêng cho thương hiệu trà [QHUB HERBAL](/qhub-herbal.html), đội mình làm theo đúng thứ tự trên. Vài điều rút ra:

**Chốt cấu trúc URL trước khi làm ảnh và viết chữ.** Trang sản phẩm theo dạng `/san-pham/<tên>/`, đường dẫn phân cấp "Trang chủ › Sản phẩm › Tên sản phẩm". Quy tắc chốt sớm thì canonical, sitemap và dữ liệu có cấu trúc đều sinh ra theo một khuôn, ít sai.

**Một trang sản phẩm phải trả lời đủ câu hỏi của người mua.** Lấy ví dụ trang [Trà Dưỡng Nhan](/tra-duong-nhan.html): tên trà nằm trong title và H1; chín vị nguyên liệu (lá sen, tía tô, hoa hồng, hoa nhài, hoa cúc, táo đỏ, kỷ tử, đông trùng hạ thảo, cỏ ngọt) ghi rõ bằng chữ chứ không chỉ nằm trong ảnh; quy cách hộp 30 gói × 3 g; không thêm đường, không caffeine. Giá niêm yết 140.000đ hiện dạng giá gạch, giá bán 105.000đ là con số lớn nhất và cũng là giá khai trong mã Product. Ưu đãi riêng của website là mua 2 tặng 1 (trả 210.000đ, nhận 3 hộp, được chọn hộp tặng khác vị), ghi bằng chữ trên trang. Trên TikTok Shop và Shopee ưu đãi là mua 3 tặng 1, nên đội mình kiểm tra kỹ để trang web không ghi nhầm chính sách của sàn.

**Rà lời văn theo luật quảng cáo cùng lúc với rà SEO.** Trà là thực phẩm thông thường. Title, mô tả và alt ảnh chỉ nói tên, thành phần, hương vị, cách pha, dịp tặng. Không nhắm từ khóa công dụng sức khỏe dù lượng tìm kiếm cao.

**Website tĩnh vẫn phải chạy đủ checklist.** qhubherbal.com là site tĩnh đội QHUB tự dựng, khách đặt hàng qua biểu mẫu. Không có plugin nào làm hộ, nên robots.txt, sitemap, canonical và sự kiện GA4 cho biểu mẫu đều phải tự kiểm.

## 7 ngày sau ra mắt cần theo dõi gì?

| Ngày | Việc cần làm | Ở đâu |
| --- | --- | --- |
| Ngày 1 | Gửi sitemap; kiểm tra URL và yêu cầu lập chỉ mục trang chủ, danh mục, vài sản phẩm chủ lực | Search Console |
| Ngày 1 | Đặt thử một đơn thật, xem sự kiện về GA4 | Website, GA4 Thời gian thực |
| Ngày 2–3 | Xem trạng thái sitemap đã đọc được chưa, có URL lỗi không | Search Console |
| Ngày 3 | Thu thập lại toàn site, tìm liên kết gãy, chuyển hướng vòng | Screaming Frog hoặc công cụ tương tự |
| Ngày 5 | Xem báo cáo Trang: trang nào đã được lập chỉ mục, trang nào chưa và lý do | Search Console |
| Ngày 7 | Rà lại toàn bộ bảng checklist một lượt; ghi lỗi còn tồn vào danh sách sửa | Bảng checklist |

Lưu ý: báo cáo Core Web Vitals trong Search Console dùng dữ liệu người dùng thật, nên web mới thường chưa có đủ dữ liệu trong tuần đầu. Báo cáo trống không có nghĩa là đạt. Tiếp tục dùng PageSpeed Insights cho đến khi báo cáo có số.

## Lỗi hay gặp khi ra mắt website

- **Quên gỡ noindex hoặc `Disallow: /`.** Lỗi phổ biến và đắt nhất. Web chạy đẹp, quảng cáo có đơn, nhưng Google không đưa trang nào lên.
- **Không làm chuyển hướng khi thay web cũ.** Các trang cũ đã có thứ hạng biến thành 404, bao nhiêu công sức trước đó mất theo.
- **Sitemap lẫn URL bản thử nghiệm**, hoặc chứa trang đã noindex, trang chuyển hướng.
- **Cài GA4 nhưng không cài sự kiện đặt hàng.** Biết có khách vào, nhưng không biết khách nào mua.
- **Giá trong dữ liệu có cấu trúc lệch giá hiển thị**, nhất là khi có giá gạch và ưu đãi tặng hộp.

## Việc cần làm ngay tuần này

1. In bảng checklist ở trên, ghi tên người phụ trách vào từng dòng.
2. Mở robots.txt và mã nguồn trang chủ của bản sắp ra mắt, tìm `Disallow: /` và `noindex`.
3. Nếu thay web cũ, xuất danh sách URL cũ ra bảng tính và ghép URL mới.
4. Chạy PageSpeed Insights cho trang chủ và ba trang sản phẩm chủ lực, sửa ảnh nặng trước.
5. Xác minh Search Console, cài GA4 có sự kiện đặt hàng, nhập site sang Bing Webmaster Tools.
6. Đặt lịch 7 ngày sau ra mắt vào lịch chung của đội.

Nếu anh chị vừa làm website vừa bán trên sàn, QHUB Commerce (qhub.com.vn) có dịch vụ vận hành gian hàng đa sàn với đội media, đội vận hành sàn, đội KOC và đội host livestream, có thể cùng anh chị giữ cho thông tin trên web và trên sàn khớp nhau.
