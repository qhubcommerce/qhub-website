# Quy trình viết bài tự động mỗi đêm – qhubherbal.com

Kế hoạch: `plan/plan-600.tsv` (giữ tên file cũ) nay có **818 bài cho 7 sản phẩm**: 600 bài gốc + 134 bài nguyên liệu thảo mộc từ báo cáo nghiên cứu thị trường 2026 (đã bỏ các vị độc/nhạy cảm như cà độc dược, dừa cạn, phan tả diệp, dâm dương hoắc, bạch hoa xà thiệt thảo, trinh nữ hoàng cung) + 89 bài cho sản phẩm thứ 7 **Trà Dưỡng Nhan** (`duong-nhan`, thêm 13/11/2026; 5 bài nguyên liệu hoa hồng, kỷ tử, đông trùng hạ thảo, tía tô, hoa nhài chuyển từ sản phẩm khác sang). Từ đêm 3 (14/11/2026) mỗi đêm **18 bài**: Dưỡng Nhan 3 bài, 6 sản phẩm còn lại chia 15 bài (luân phiên mỗi đêm 3 sản phẩm được 3 bài, 3 sản phẩm được 2 bài) – đã xếp sẵn trong cột `night` (đến đêm 46). Đêm 1–2 viết 12 bài/đêm (+6 bài Dưỡng Nhan viết bổ sung ngày 13/11).

**Nhịp đăng (quyết định 13/11/2026, anh Quang chọn):** 18 bài/ngày. Google không giới hạn số bài/ngày; rủi ro là "scaled content abuse" (sản xuất hàng loạt để kéo thứ hạng) và chất lượng YMYL. Chỉ cân nhắc tăng lên tối đa 24 bài/ngày sau 4–6 tuần nếu Search Console cho thấy phần lớn bài dài được index và không có Thao tác thủ công (manual action) – phải hỏi anh Quang trước khi tăng. Không bao giờ hạ chuẩn chất lượng để tăng số lượng.
- Cột `kind`:
  - `viet-lai`: bài ngắn đã có trong `content/posts`, cần viết lại thành bài dài.
  - `moi`: chủ đề mới, phải thêm khung bài (stub) trước khi viết.
- Cột `status`: `todo` → `done` (ghi kèm ngày viết).

## 0. Việc đầu tiên mỗi lần chạy (01:21, chạy hoàn toàn trên cloud – KHÔNG cần máy anh Quang)
1. Lịch chạy là **scheduled task định kỳ hằng ngày** (cron 01:21 Asia/Saigon, trig_011Z5pMHbzki5NHo8G5VmHcs) – không cần tự đặt lịch nối tiếp, KHÔNG dùng send_later. Không hỏi lại anh Quang bất cứ điều gì; tự quyết và ghi rõ trong báo cáo.
2. Lấy mã nguồn: gọi `add_repo` (owner `qhubcommerce`, repo `qhub-website`, access `push`), rồi `git clone --depth 1 https://github.com/qhubcommerce/qhub-website /home/claude/qhub-website` (timeout dài ~10 phút). Thư mục làm việc: `/home/claude/qhub-website/_qhubherbal`. Cài `pip install --break-system-packages jinja2 markdown pillow` nếu thiếu.
3. Thư mục gốc repo là web **qhub.com.vn** (công ty) – KHÔNG sửa gì ngoài `_qhubherbal/` và `.github/workflows/qhubherbal-deploy.yml`.

## 1. Chọn bài
Lấy các dòng `status=todo` có `night` nhỏ nhất, 18 dòng (đúng như cột `night` đã chia cho 7 sản phẩm). Nếu đêm trước còn sót bài, viết bù trước.

**Ưu tiên Trà Nam Vương (quyết định 30/11/2026, anh Quang):** Nam Vương là sản phẩm được tìm và xem nhiều nhất trên cả 2 website (GA4 13–29/11) và đang ra đơn ở qhub.com.vn. Từ đêm 1/12/2026, mỗi đêm vẫn 18 bài nhưng **ít nhất 6 bài là `product=nam-vuong`** (lấy dòng todo của Nam Vương có `night` nhỏ nhất, kể cả của các đêm sau), 12 bài còn lại lấy theo thứ tự `night` như cũ. Trong nhóm Nam Vương, ưu tiên chủ đề có ý định mua/quà: trà cho nam giới, quà cho bố/chồng, so sánh – cách chọn, mỏi lưng gối – nhanh mệt dân văn phòng, từng vị ba kích/nhục thung dung/nấm ngọc cẩu/mú từn. Mỗi bài Nam Vương: đặt `[[buy:nam-vuong]]` sau phần kiến thức, có ít nhất 1 liên kết tới `/san-pham/nam-vuong/` trong thân bài và 1 câu hỏi FAQ đúng cách người đọc hỏi (vd "trà gì tốt cho nam giới", "quà gì cho bố"). Giữ đúng quy tắc pháp lý: không nói trà cải thiện chức năng tình dục, không "tráng dương/cường dương/ích tinh", không gắn với tên bệnh như công dụng. Duy trì đến khi hết dòng todo của Nam Vương rồi quay lại nhịp cũ.

**Cách làm nhanh mà vẫn đủ chuẩn:** chia 6–7 subagent chạy song song (công cụ Agent, chạy nền), mỗi agent một sản phẩm (2–3 bài); mỗi agent tự nghiên cứu nguồn, viết, chạy checklong cho file của mình và ghi đề xuất refs (SRC + RULES) ra file tạm. Agent chính tự thêm stub cho bài `moi` vào `50-plan-moi.md` TRƯỚC khi giao việc, sau đó gộp refs, kiểm tra cấu trúc 18 bài (độ dài, FAQ, seo_title, link nội bộ tồn tại, [[buy]], 2 dòng cuối), build và đăng.

**Bài nguyên liệu KHÔNG có trong công thức trà** (134 bài mới, cat `thao-moc`): đoạn sản phẩm KHÔNG được nói hoặc ngụ ý vị đó có trong trà. Chỉ giới thiệu trà QHUB phù hợp nhu cầu liên quan (ví dụ bài Actiso → "nếu bạn tìm một thức uống thảo mộc thanh mát, Trà Cà Gai – Diệp Hạ Châu gồm …"), ghi đúng công thức thật. Vị có độc tính/tương tác (bình vôi, hà thủ ô đỏ, hồng hoa, đào nhân, sâm tố nữ, xuyên tâm liên, thảo quyết minh, kombucha tự làm, nhân sâm, cam thảo…) phải có mục cảnh báo an toàn rõ ràng và khuyên hỏi bác sĩ/dược sĩ. Bài về trà có caffeine (trà xanh, matcha, ô long, hồng trà, phổ nhĩ, trà lài) nói rõ lượng caffeine theo nguồn đã kiểm chứng.

## 2. Viết bài – tiêu chuẩn BẮT BUỘC (không viết qua loa)
- **Độ dài:** 2.200–3.500 chữ tiếng Việt. Bài phải thực sự sâu, không độn chữ.
- **Nghiên cứu trước khi viết (quyết định 16/11/2026: anh Quang không ngồi duyệt quyền truy cập):** CHỈ dùng WebSearch – KHÔNG WebFetch/curl/wget hay mở URL bằng bất kỳ cách nào (agent chính và mọi subagent; ghi rõ trong brief). Lấy số liệu và URL nguồn cho refs.py từ chính kết quả WebSearch. Chỉ nêu tên nghiên cứu (tác giả + năm, tạp chí) hoặc tổ chức (WHO, NIH, Mayo Clinic, Bộ Y tế…) khi kết quả WebSearch xác nhận được. Không bịa số liệu; không xác nhận được thì bỏ.
- **Cấu trúc file `content/long/<slug>.md`:**
  - Khối `+++`: dòng `desc:` khoảng 150–200 ký tự, tóm tắt cụ thể; 5 dòng FAQ dạng `- Câu hỏi :: Trả lời` (câu hỏi thật người dùng hay tìm, trả lời đủ ý 1–3 câu).
  - Mở bài: câu chuyện nhân vật minh họa gần gũi, có tên, tuổi, nghề.
  - Các mục `##`: giải thích khoa học (cơ chế, số liệu, bảng so sánh); hướng dẫn thực hành cụ thể (bảng, danh sách, thực đơn, lịch); góc nhìn phương Đông; "Khi nào cần đi khám".
  - Đoạn giới thiệu sản phẩm phù hợp, có `[[buy:<slug sản phẩm>]]` và lưu ý chống chỉ định.
  - Lời kết quay lại nhân vật.
- **Hai dòng cuối bắt buộc:**
  - `*Thông tin mang tính tham khảo, không thay thế tư vấn y khoa. <Tên trà> là thực phẩm, không phải là thuốc và không có tác dụng thay thế thuốc chữa bệnh.*`
  - `*Nhân vật trong bài là nhân vật minh họa.*`
- **Tối ưu SEO và GEO** (để ChatGPT, Gemini dễ trích dẫn):
  - Câu trả lời trực tiếp cho câu hỏi chính nằm ngay 2–3 câu đầu của mục đầu tiên.
  - Định nghĩa rõ ràng, có số liệu kèm nguồn, bảng tóm tắt, mục FAQ.
  - Từ khóa chính có trong `desc`, câu mở và ít nhất một tiêu đề `##`.
  - Tiêu đề (`title` của stub) tối đa khoảng 60 ký tự, từ khóa chính đứng đầu; `desc` 140–160 ký tự.
  - Nếu tiêu đề bài dài hơn 50 ký tự, thêm dòng `seo_title: <bản ngắn ≤ 50 ký tự, từ khóa chính đứng đầu>` vào khối `+++` của `content/long/<slug>.md` (đây là thẻ title Google hiển thị; tiêu đề H1 vẫn giữ bản đầy đủ).
  - Liên kết nội bộ tự nhiên tới 2–3 bài liên quan đã có trong `content/long` (dạng `[chữ](/kien-thuc/<slug>/)`).
- **Tuân thủ nội dung – ĐỌC KỸ `plan/QUY-TAC-QUANG-CAO.md` (R1–R7) TRƯỚC KHI VIẾT; giao file này cho mọi subagent viết bài.** Tóm tắt: trà là thực phẩm thông thường – không gán công dụng sức khỏe cho sản phẩm (không "giúp ngủ ngon/mát gan/giảm đau/nhẹ bụng/đẹp da…", không gọi "trà an thần/trà mát gan"); chỉ nói hương vị, nghi thức, thành phần, công năng truyền thống CỦA TỪNG VỊ kèm "theo quan niệm phương Đông"; không từ tuyệt đối (tốt nhất, số 1, duy nhất…); không bác sĩ/dược sĩ/cơ sở y tế (kể cả nhân vật minh họa) khuyên dùng trà; nhân vật minh họa không được khỏe lên "nhờ trà" – cải thiện phải gắn với lối sống, đi khám. `python3 checklong.py` không được có dòng `ADS` ở bài mới.
  - Không dùng: chữa, trị, điều trị (khi nói về sản phẩm), thần dược, cam kết 100%, tráng dương, cường dương, ích tinh, "Đông y" (thay bằng "thảo mộc/quan niệm phương Đông").
  - Không đưa ra tuyên bố bệnh lý cho sản phẩm. Không bịa đánh giá hay lời chứng thực khách hàng.
  - Bài về bệnh (gan, tiểu đường, mất ngủ…) phải khuyên đi khám, làm theo bác sĩ.
- **Bài `viet-lai`:** giữ nguyên slug. Đọc bài ngắn cũ trong `content/posts` để giữ ý chính, rồi viết lại sâu hơn nhiều.
- **Bài `moi`:**
  1. Thêm stub vào `content/posts/50-plan-moi.md` gồm `+++`, `slug: <slug>`, `title: <tiêu đề hấp dẫn, chứa từ khóa>`, `desc: <mô tả ngắn>`, `cat: <cat trong plan>`, `products: <product>`, `+++`, 1 dòng mô tả, `[[buy:<product>]]`.
  2. Viết `content/long/<slug>.md`.
- **Thông tin sản phẩm** (công thức lấy từ `data.py` → `formula`):
  - ca-gai-diep-ha-chau: cà gai leo 40%, diệp hạ châu 15%, xạ đen, an xoa, giảo cổ lam, cỏ ngọt.
  - nam-vuong: ba kích, nhục thung dung, nấm ngọc cẩu, mú từn, kim tiền thảo, dứa dại, cỏ ngọt.
  - xau-ho-tim-tam-sen: xấu hổ tím 30%, tâm sen 10%, lạc tiên, đinh lăng, hoa cúc vàng, cỏ ngọt.
  - ngay-dau-ve: ích mẫu, ngải cứu, cỏ máu, gừng, táo đỏ, mâm xôi, thiên niên kiện, cam thảo. Không dùng khi mang thai, cho con bú; người ra kinh nhiều hoặc dùng thuốc chống đông phải hỏi bác sĩ.
  - la-oi-mix-la-sen: lá ổi 50%, lá sen 20%, giảo cổ lam, gạo lứt rang, cỏ ngọt. Người đang táo bón nên tạm ngưng (tanin).
  - duong-tam-an: lạc tiên, tâm sen, đinh lăng, hoa cúc.
  - duong-nhan (Trà Dưỡng Nhan, tự công bố 39/ANH KHOI/2026): lá sen, tía tô, hoa hồng, hoa nhài, hoa cúc, táo đỏ, kỷ tử, đông trùng hạ thảo (Cordyceps militaris nuôi trồng), cỏ ngọt. Quân: hoa hồng, kỷ tử; Thần: táo đỏ, đông trùng hạ thảo; Tá: hoa nhài, tía tô, lá sen, hoa cúc; Sứ: cỏ ngọt. Không thêm đường, không caffeine. Lưu ý: phụ nữ có thai, cho con bú, trẻ em, người đang dùng thuốc (nhất là thuốc chống đông – kỷ tử có báo cáo tương tác warfarin), người dị ứng phấn hoa/họ Cúc hỏi bác sĩ. TUYỆT ĐỐI không nói trà làm trắng da, đẹp da, chống lão hóa – chỉ là thức uống hương hoa không đường cho thói quen tự chăm sóc, thay ly trà sữa.
  - Giá & ưu đãi (anh Quang chốt 01/01/2027: 105.000đ, hạn ưu đãi đến hết 05/01/2027): website qhubherbal.com giá niêm yết 140.000đ, giá bán 105.000đ/hộp (30 gói × 3 g), MUA 2 TẶNG 1 (trả 210.000đ nhận 3 hộp, khoảng 70.000đ/hộp; KHÔNG chồng thêm mã giảm giá/voucher; KHÔNG viết 'đúng 50%' hay 'sát trần khuyến mại'). TikTok Shop, Shopee: MUA 3 TẶNG 1, giá trên sàn có thể khác website – không nêu con số giá sàn, chỉ viết 'giá theo giỏ hàng trên sàn'. Ở mọi kênh khách được chọn hộp tặng khác vị. Khi viết: nói 'mua 2 tặng 1 khi đặt tại website'; nếu nhắc sàn thì ghi 'mua 3 tặng 1'; KHÔNG viết 'một chính sách cho mọi kênh' hay 'cùng giá ở mọi kênh'. Không khuyên dùng thêm mã giảm giá. Miễn phí ship toàn quốc; đổi trả 7 ngày; thanh toán khi nhận hàng (COD).
- **Nguồn tham khảo:** khi gặp cụm chủ đề mới chưa có trong `refs.py`, thêm cụm (SRC + RULES) với URL lấy từ kết quả WebSearch (không mở thử bằng WebFetch).

## 3. Kiểm tra và build
1. Chạy `python3 checklong.py`: sửa hết từ cấm. Từ "điều trị" chỉ được dùng trong ngữ cảnh "đi khám, điều trị theo bác sĩ".
2. Chạy `python3 build.py`: phải ra "built N pages" không lỗi (để kiểm tra; GitHub Actions sẽ build lại khi deploy).
3. Cập nhật `status=done <ngày>` trong `plan/plan-600.tsv` (file CRLF, giữ nguyên định dạng).
4. Ảnh gốc nằm ở `site/assets/img` và `media/`. Không commit `dist/`, `ktsite*/`, `imgsite/` (đã có .gitignore).

## 4. Deploy (tự động qua GitHub Actions – không dùng Chrome)
1. Commit và đẩy lên GitHub:
   `cd /home/claude/qhub-website && git add -A _qhubherbal && git commit -m "QHUB HERBAL: đêm N – 18 bài (x/818)" && git pull --rebase origin main && git push origin main`
   (nếu `git status` báo HEAD detached hoặc push bị rejected dù pull báo up to date: `git fetch origin main && git rebase FETCH_HEAD && git push origin HEAD:main`.)
   (push lỗi do repo đổi thì `git pull --rebase` rồi push lại; repo này còn có lịch viết bài của qhub.com.vn chạy song song.)
2. Workflow `.github/workflows/qhubherbal-deploy.yml` tự chạy: build → `wrangler pages deploy` 5 project (qhubherbal-img, qhubherbal-media, qhubherbal-kt1, qhubherbal-kt2, qhubherbal) → kiểm tra HTTP 200 → báo **IndexNow** (Bing/Copilot/ChatGPT Search, Yandex) cho các bài mới/đổi. Token Cloudflare nằm ở secret `CLOUDFLARE_API_TOKEN` của repo.
3. Chờ ~5 phút rồi KIỂM TRA BẰNG GITHUB MCP (không WebFetch web – tránh hộp thoại xin quyền truy cập khi anh Quang vắng mặt): `actions_list` (list_workflow_runs, resource_id `qhubherbal-deploy.yml`) → `list_workflow_jobs` → `get_job_logs` (return_content true) đọc các dòng `200 https://qhubherbal.com/kien-thuc/<slug>/` và `IndexNow HTTP 200`. Lỗi thì đọc log, sửa và push lại.
4. Google: sitemap tự cập nhật (Google đọc lại định kỳ), không cần thao tác. Nếu Claude in Chrome đang kết nối và đã đăng nhập Search Console thì có thể gửi thêm tối đa 10 URL theo cách cũ; không kết nối thì BỎ QUA, không báo lỗi, không hỏi anh Quang.
5. `plan/PENDING_SUBMIT.txt` (nếu có): URL GSC trong đó chỉ gửi khi Chrome kết nối; không thì để nguyên.

## 5. Báo cáo
Cuối mỗi lần chạy, gửi SendUserMessage ngắn gồm:
- đêm thứ mấy;
- 18 tiêu đề đã viết;
- đã đẩy lên GitHub và web đã có bài chưa (kết quả HTTP 200 trong log GitHub Actions);
- tổng tiến độ (x/818).

