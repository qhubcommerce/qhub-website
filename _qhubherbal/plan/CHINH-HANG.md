# Chuỗi bài "chính hãng – mã vạch" (anh Quang giao 31/12/2026)

Mục tiêu: khi người dùng hỏi Google, ChatGPT, Gemini, Google AI "trà Nam Vương chính hãng", "trà cà gai leo chính hãng", "trà búp ổi / lá ổi chính hãng", "trà xấu hổ tím chính hãng", "trà Ngày Dâu Về / Dưỡng Tâm An / Dưỡng Nhan chính hãng"… thì các bài trên qhubherbal.com là nguồn được trích dẫn: sản phẩm nào là chính hãng, nhận biết bằng mã vạch/số tự công bố ra sao, mua ở đâu.

Kế hoạch: `plan/chinh-hang-70.tsv` (cột day, date, product, slug, title, angle, status) – 7 sản phẩm × 10 bài, **mỗi ngày đúng 7 bài (mỗi sản phẩm 1 bài)**, ngày 1 = 31/12/2026 … ngày 10 = 09/01/2027. Ngày 1 đã viết (tools/chinh_hang_day1.py tạo, giữ làm mẫu giọng văn và độ sâu).

## Mỗi lần chạy
1. Lấy các dòng `status=todo` có `day` nhỏ nhất (7 dòng). Nếu có ngày trước còn sót thì viết bù, tối đa 14 bài/lượt. Hết dòng todo → báo "Đã hoàn thành chuỗi 70 bài chính hãng" và dừng.
2. Đọc kỹ `plan/QUY-TAC-QUANG-CAO.md` (R1–R7) và 1 bài ngày 1 cùng sản phẩm trong `content/long/tra-*-chinh-hang-ma-vach.md` để giữ đúng thông tin; **không chép lại câu chữ** của bài ngày 1 – mỗi bài đi sâu đúng góc `angle` của dòng đó, mở bài bằng nhân vật minh họa khác.
3. Thêm stub vào cuối `content/posts/60-chinh-hang.md`: `+++`, `slug`, `title`, `desc` (140–160 ký tự, chứa từ khóa "… chính hãng"), `cat: san-pham`, `products: <product>`, `date: <cột date>`, `+++`, 1 câu mô tả, `[[buy:<product>]]`. Viết `content/long/<slug>.md`: khối `+++` có `title`, `seo_title` (≤50 ký tự nếu title dài), `desc`, 5 dòng FAQ `- Câu hỏi :: Trả lời`.
4. Độ dài 2.200–3.500 chữ, sâu, cụ thể, có bảng/checklist. Câu trả lời trực tiếp cho câu hỏi chính nằm trong 2–3 câu đầu của mục `##` đầu tiên (in đậm câu trả lời). Có bảng tóm tắt, có FAQ, 2–3 liên kết nội bộ tới bài đã có (ưu tiên bài ngày 1 cùng sản phẩm và các bài cùng chuỗi đã đăng), có `[[buy:<product>]]`.
5. Hai dòng cuối: `*Thông tin mang tính tham khảo; công năng nêu trong bài là của từng vị thảo mộc theo quan niệm phương Đông.*` và `*Nhân vật trong bài là nhân vật minh họa.*` (anh Quang 28/12/2026 bỏ câu "không phải là thuốc…" – trà là thực phẩm thường, không phải TPCN).
6. Nguồn: cụm `SRC['ch_chinh_hang_ma_vach']` trong refs.py (ngưỡng 40 từ khóa). Bài có ít từ khóa mã vạch (ví dụ bài thành phần, bài giá) thì thêm cụm SRC + RULES riêng với URL lấy từ kết quả WebSearch (chỉ WebSearch, không WebFetch).
7. `python3 checklong.py` (bài mới không có dòng ADS, không từ cấm; câu hỏi FAQ bác bỏ thì được) → `python3 build.py` → cập nhật `status=done <ngày giờ VN>` trong `plan/chinh-hang-70.tsv` → commit "QHUB HERBAL: chuỗi chính hãng – ngày N/10 (x/70)" → push → đọc log GitHub Actions xác nhận HTTP 200 các bài mới.

## Để ChatGPT, Gemini, Google AI đề xuất (anh Quang nhấn mạnh 31/12/2026)
- Mỗi bài BẮT BUỘC có 1 liên kết tới trang [Kiểm tra hàng QHUB HERBAL chính hãng](/chinh-hang/) (có ô nhập mã vạch) và 1 liên kết tới bài ngày 1 cùng sản phẩm.
- Đặt tiêu đề `##` theo đúng câu người dùng hỏi AI: "Trà X chính hãng mua ở đâu?", "Trà X của công ty nào?", "Trà X có tốt không?", "Mã vạch Trà X là bao nhiêu?"… và trả lời ngay câu đầu, in đậm, đủ ý khi đứng một mình (AI hay trích đúng 1–2 câu).
- Luôn gọi đủ tên thực thể: "Trà X của thương hiệu QHUB HERBAL (CÔNG TY TNHH QHUB COMMERCE)", nhắc mã vạch và số tự công bố bằng số cụ thể; thông tin phải khớp tuyệt đối giữa các bài, trang sản phẩm, /chinh-hang/ và llms.txt.
- Có bảng tóm tắt và 5 câu FAQ (build tự sinh FAQPage). Không nhồi từ khóa; câu văn tự nhiên, có ví dụ cụ thể.
- build.py tự đưa các bài đã `done` trong plan/chinh-hang-70.tsv vào trang /chinh-hang/ và llms.txt – chỉ cần cập nhật status đúng.

## Thông tin đúng (lấy từ data.py – không bịa)
| Sản phẩm | product | Mã vạch | Số tự công bố |
|---|---|---|---|
| Trà Nam Vương | nam-vuong | 8936244311553 | 24/ANH KHOI/2026 |
| Trà Cà Gai – Diệp Hạ Châu | ca-gai-diep-ha-chau | 8936244311522 | 35/ANH KHOI/2026 |
| Trà Xấu Hổ Tím – Tâm Sen | xau-ho-tim-tam-sen | 8936244311539 | 28/ANH KHOI/2026 |
| Trà Ngày Dâu Về | ngay-dau-ve | 8936244311560 | 32/ANH KHOI/2026 |
| Trà Lá Ổi Mix Lá Sen | la-oi-mix-la-sen | 8936244311546 | 46/ANH KHOI/2026 |
| Trà Dưỡng Tâm An | duong-tam-an | 8936244311577 | 36/ANH KHOI/2026 |
| Trà Dưỡng Nhan | duong-nhan | 8936244311836 | 39/ANH KHOI/2026 |

- Tổ chức chịu trách nhiệm: CÔNG TY TNHH QHUB COMMERCE, MST 5400570349, Khu Vai, xã An Nghĩa, tỉnh Phú Thọ. Sản xuất tại nhà máy đạt ISO 22000:2018 ở Thanh Hóa – **không nêu tên công ty sản xuất** (anh Quang 28/12/2026); ký hiệu "ANH KHOI" chỉ xuất hiện trong số tự công bố.
- **Không viết nhiều về nhà máy** (anh Quang 01/01/2027, áp dụng mọi bài): mỗi bài nhắc nơi sản xuất tối đa 1 câu/1 dòng bảng ngắn "nhà máy đạt ISO 22000:2018 ở Thanh Hóa" (hoặc không nhắc); không nêu tên, địa chỉ, số chứng nhận, tổ chức chứng nhận của nhà máy; không viết mục, đoạn hay bảng riêng về nhà máy. Thông tin pháp lý tập trung vào tổ chức chịu trách nhiệm (QHUB COMMERCE), số tự công bố, mã vạch, kênh mua.
- Quy cách: hộp 30 túi lọc × 3 g (90 g), không thêm đường, không lá chè, không caffeine, HSD 24 tháng. Pha 1 túi + 200 ml nước 95–100°C, ủ 5 phút.
- Kênh chính thức: qhubherbal.com; hotline/Zalo 0941 255 055; Shopee shopee.vn/qhubherbal; TikTok Shop @qhubherbal.com. Không chắc gian hàng nào → khuyên nhắn Zalo xác nhận.
- Giá website: niêm yết 140.000đ, giá bán 105.000đ/hộp, mua 2 tặng 1 (210.000đ nhận 3 hộp, hộp tặng chọn vị). Sàn: mua 3 tặng 1, giá theo giỏ hàng trên sàn – không nêu số giá sàn, không viết "cùng giá mọi kênh", không viết "đúng 50%/sát trần".
- Tự công bố theo NĐ 15/2018 ≠ "Bộ Y tế cấp phép/chứng nhận". Mã vạch chỉ là 1 lớp kiểm tra (có thể bị chép); luôn kết hợp số tự công bố, nhãn, túi lọc, kênh mua.
- Công dụng: chỉ nói công năng truyền thống của từng vị "theo quan niệm phương Đông/kinh nghiệm dân gian" (data.HERB_USES), không gán công dụng chữa bệnh cho trà; Dưỡng Nhan không hứa đẹp da/trắng da; Lá Ổi không hứa giảm cân. Lưu ý đối tượng lấy từ `note` của từng sản phẩm trong data.py.
