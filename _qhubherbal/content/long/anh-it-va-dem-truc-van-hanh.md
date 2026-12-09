+++
title: Anh kỹ sư IT và những đêm trực hệ thống
desc: Câu chuyện anh kỹ sư vận hành trực hệ thống ban đêm: vì sao chờ cuộc gọi cũng mất ngủ, quán tính giấc ngủ lúc 3 giờ sáng, rối loạn giấc ngủ do làm ca, caffeine, ánh sáng màn hình, ngủ bù.
- Trực on-call ban đêm có ảnh hưởng giấc ngủ dù không bị gọi không? :: Có thể có. Các thí nghiệm mô phỏng trực đêm cho thấy chỉ riêng việc không chắc mình có bị gọi hay không đã làm giấc ngủ kém đi và ảnh hưởng khả năng nhận thức hôm sau. Lo lắng chờ cuộc gọi khiến não khó thả lỏng hoàn toàn.
- Vì sao bị gọi dậy lúc nửa đêm đầu óc lại mơ hồ? :: Đó là quán tính giấc ngủ, trạng thái lơ mơ, phản xạ chậm, dễ nhầm ngay sau khi thức giấc đột ngột, thường kéo dài vài phút đến khoảng nửa giờ. Trong khoảng này nên làm theo danh sách kiểm tra, tránh các thao tác khó hoàn tác.
- Sau đêm trực nên ngủ bù thế nào? :: Một giấc ngắn khoảng 20–30 phút vào đầu giờ chiều giúp tỉnh táo hơn mà ít bị lơ mơ khi dậy. Tránh ngủ bù quá dài vào cuối chiều vì dễ làm tối hôm đó khó ngủ và kéo dài vòng lệch nhịp.
- Uống cà phê lúc trực đêm có sao không? :: Caffeine giúp tỉnh táo nhưng tác dụng kéo dài nhiều giờ. Nghiên cứu cho thấy caffeine uống cả 6 tiếng trước giờ ngủ vẫn làm giảm thời gian ngủ, nên hạn chế uống ở nửa sau ca trực và không dùng nước tăng lực thay nước.
- Khi nào người làm IT trực đêm nên đi khám về giấc ngủ? :: Khi khó ngủ hoặc buồn ngủ quá mức kéo dài nhiều tuần, ngủ gật khi lái xe, ngáy kèm ngừng thở, tâm trạng sa sút, hay phải dựa vào rượu hoặc thuốc để ngủ. Bác sĩ chuyên khoa giấc ngủ có thể đánh giá rối loạn giấc ngủ do làm ca và các bệnh đi kèm.
+++
Chiếc điện thoại rung lúc 2 giờ 47 phút sáng. Màn hình hiện dòng cảnh báo đỏ: cổng thanh toán trực tuyến trả lỗi hàng loạt. Anh Nguyễn Thanh Phong, 33 tuổi, kỹ sư vận hành hệ thống của một ngân hàng ở Hà Nội, bật dậy, mở laptop đặt sẵn ở bàn bên giường. Vợ anh, chị Lan, trở mình. Đứa con gái bốn tuổi ngủ say ở phòng bên.

Mỗi tháng, anh Phong có một tuần trực đêm. Không phải tuần nào điện thoại cũng reo, nhưng tuần nào anh cũng ngủ không trọn. Bảy đêm "nằm một mắt", rồi anh mất thêm gần một tuần nữa mới thấy người trở lại bình thường. Hôm ấy, sau khi xử lý xong sự cố lúc 4 giờ 20, anh nằm nhìn trần nhà đến sáng. Buổi họp 9 giờ, anh gõ nhầm một lệnh trên môi trường thử nghiệm, may mà đồng nghiệp phát hiện kịp.

Đó là lúc anh quyết định tìm hiểu nghiêm túc về giấc ngủ của người trực hệ thống.

## Trực đêm hệ thống ảnh hưởng giấc ngủ thế nào?

**Trực hệ thống ban đêm (on-call) ảnh hưởng giấc ngủ theo ba cách: lo lắng chờ cuộc gọi làm giấc ngủ nông và khó vào giấc ngay cả khi không ai gọi; bị đánh thức đột ngột gây quán tính giấc ngủ, đầu óc lơ mơ, dễ sai sót; và xử lý sự cố bằng màn hình sáng, cà phê, căng thẳng làm khó ngủ lại sau đó. Tác động cộng dồn qua nhiều tuần có thể dẫn tới thiếu ngủ mạn tính. Người trực có thể giảm bớt bằng cách ngủ sớm trước ca, có quy trình xử lý rõ ràng, quản lý ánh sáng và caffeine, ngủ bù ngắn đúng lúc, và đi khám khi các vấn đề kéo dài.**

## Ngủ "một mắt": khi chỉ việc chờ cuộc gọi cũng làm mất ngủ

Anh Phong từng nghĩ: không có sự cố thì coi như được ngủ bình thường. Nhưng cơ thể anh không nghĩ vậy.

### Bằng chứng từ phòng thí nghiệm

Nhóm nghiên cứu tại Đại học CQUniversity (Úc), trong đó có **Madeline Sprajcer**, đã thực hiện một loạt thí nghiệm mô phỏng trực đêm trong phòng thí nghiệm. Một công trình của nhóm có tựa đề nói lên kết quả: **khả năng bị gọi không chắc chắn làm giấc ngủ kém đi và ảnh hưởng hiệu suất nhận thức ngày hôm sau**. Nói nôm na, chỉ riêng việc "có thể bị gọi" đã đủ làm giấc ngủ xấu đi, kể cả khi đêm đó điện thoại không reo.

Một tổng quan hệ thống của nhóm tác giả Đại học Victoria (Úc) về tác động của trực on-call lên sinh lý căng thẳng và giấc ngủ cũng ghi nhận giấc ngủ của người trực bị ảnh hưởng, cùng những thay đổi của hệ thống đáp ứng căng thẳng. Trước đó, bài tổng quan của **Nicol và Botterill (2004)** trên tạp chí *Environmental Health* về trực on-call và sức khỏe đã lưu ý rằng dạng làm việc này phổ biến ở nhiều ngành nhưng ít được nghiên cứu, và có liên quan đến rối loạn giấc ngủ, căng thẳng, ảnh hưởng đời sống gia đình.

### Vì sao não không chịu "tắt"?

Khi biết mình có thể bị gọi, não giữ một phần "cảnh giác". Người trực thường khó vào giấc, ngủ nông hơn, giật mình vì những âm thanh giống chuông điện thoại, hay tỉnh dậy kiểm tra màn hình dù không có thông báo. Anh Phong nhận ra mình có thói quen mở điện thoại xem bảng giám sát lúc 1 giờ sáng "cho chắc", và mỗi lần như vậy lại mất nửa tiếng mới ngủ lại được.

## Quán tính giấc ngủ: vì sao 3 giờ sáng đọc log mà đầu như sương mù

Ngay sau khi bị đánh thức đột ngột, nhất là từ giấc ngủ sâu, con người trải qua giai đoạn gọi là **quán tính giấc ngủ** (sleep inertia): lơ mơ, phản xạ chậm, trí nhớ ngắn hạn kém, dễ quyết định sai. Bài tổng quan kinh điển của **Tassi và Muzet (2000)** trên *Sleep Medicine Reviews* mô tả hiện tượng này và các yếu tố làm nó nặng hơn, như thức dậy từ giấc ngủ sâu hoặc khi đang thiếu ngủ. Quán tính giấc ngủ thường kéo dài từ vài phút đến khoảng nửa giờ, có khi lâu hơn.

Với người làm vận hành hệ thống, đây là khoảng thời gian nguy hiểm: một lệnh khởi động lại nhầm máy chủ, một câu truy vấn xóa dữ liệu thiếu điều kiện có thể biến sự cố nhỏ thành sự cố lớn. Anh Phong và nhóm đã đặt ra vài nguyên tắc:

- **Hai phút đầu không gõ lệnh**: bật đèn vàng nhỏ, uống ngụm nước, đọc lại cảnh báo, mở tài liệu hướng dẫn xử lý (runbook).
- **Làm theo danh sách kiểm tra**: mỗi loại cảnh báo phổ biến có checklist từng bước.
- **Thao tác khó hoàn tác cần người thứ hai xác nhận**: gọi người trực dự phòng hoặc nhắn trong kênh sự cố trước khi chạy.
- **Ghi lại mọi việc đã làm** theo thời gian để bàn giao và rút kinh nghiệm.

## Trực on-call và làm ca đêm: giống và khác

Anh Phong không làm ca đêm cố định như điều dưỡng hay công nhân nhà máy. Nhưng tuần trực của anh mang nhiều đặc điểm của làm việc theo ca. Các chiến lược chi tiết cho người làm ca đêm cố định và ca xoay có trong bài [làm ca đêm ngủ thế nào](/kien-thuc/lam-ca-dem-ngu-the-nao/); bảng dưới đây so sánh hai kiểu làm việc.

| Đặc điểm | Làm ca đêm cố định | Trực on-call ban đêm |
|---|---|---|
| Có ngủ ở nhà ban đêm không | Không, ngủ ban ngày | Có, nhưng có thể bị gọi bất cứ lúc nào |
| Tính dự đoán | Biết trước giờ làm | Không biết có sự cố hay không |
| Gánh nặng chính | Lệch nhịp sinh học kéo dài | Giấc ngủ đứt quãng, lo lắng chờ gọi, quán tính giấc ngủ |
| Ban ngày hôm sau | Thường được nghỉ | Thường vẫn đi làm bình thường |
| Rủi ro sai sót | Cuối ca, gần sáng | Ngay sau khi bị đánh thức |
| Cần chú ý | Phòng ngủ tối, giờ ngủ "neo" | Ngủ sớm trước ca, quy trình xử lý, ngủ bù ngắn |

### Rối loạn giấc ngủ do làm ca phổ biến đến đâu?

Khi lịch làm việc thường xuyên rơi vào khung giờ cơ thể cần ngủ, một số người phát triển **rối loạn giấc ngủ do làm việc theo ca** (shift work disorder): khó ngủ khi cần ngủ, buồn ngủ quá mức khi cần thức, kéo dài và gây ảnh hưởng rõ rệt. Phân tích tổng hợp của **Pallesen và cộng sự (2021)** trên *Frontiers in Psychology* ước tính khoảng **26,5% người làm ca** có rối loạn này. Năm 2026, Viện Hàn lâm Y học Giấc ngủ Hoa Kỳ (AASM) cũng công bố một tổng quan hệ thống và phân tích tổng hợp về các biện pháp quản lý rối loạn giấc ngủ do làm ca, cho thấy đây là một chẩn đoán y khoa cần được đánh giá bài bản chứ không chỉ là "mệt vì nghề".

Về lâu dài, năm 2019 **Cơ quan Nghiên cứu Ung thư Quốc tế (IARC)** thuộc WHO đã xếp làm việc ca đêm vào **nhóm 2A – có thể gây ung thư ở người**, dựa trên bằng chứng hạn chế ở người và bằng chứng đầy đủ hơn ở động vật. Đây là phân loại về mức độ chắc chắn của bằng chứng, không có nghĩa ai trực đêm cũng sẽ mắc bệnh, nhưng nhắc rằng sự đảo lộn nhịp sinh học kéo dài không phải chuyện nhỏ.

## Ánh sáng màn hình lúc nửa đêm

Xử lý sự cố đồng nghĩa với nhìn màn hình sáng. Ánh sáng, nhất là ánh sáng giàu bước sóng xanh và đủ mạnh, là tín hiệu "ban ngày" đối với đồng hồ sinh học, có thể ức chế melatonin và làm não tỉnh hẳn. Các bằng chứng chi tiết được phân tích trong bài [ánh sáng xanh và giấc ngủ](/kien-thuc/anh-sang-xanh-va-giac-ngu-bang-chung-khoa/). Với người trực, những điều làm được ngay:

- Đặt chế độ tối cho bảng giám sát, terminal, công cụ nhắn tin; giảm độ sáng màn hình laptop về mức thấp nhất đủ đọc.
- Chỉ bật đèn vàng nhỏ, không bật đèn trần trắng.
- Xử lý xong là đóng laptop ngay. Không "tiện thể" lướt mạng xã hội hay đọc tin.

Điều khó nhất với anh Phong là sau sự cố hay mở lại biểu đồ "xem có ổn định thật không". Nhóm anh thống nhất: chỉ số then chốt ổn định 15 phút thì đi ngủ, cảnh báo tự động sẽ gọi nếu cần.

## Caffeine, nước tăng lực và "ly cà phê lúc 2 giờ sáng"

Trong tuần trực, anh Phong từng uống ba ly cà phê mỗi ngày, thêm lon nước tăng lực nếu có sự cố đêm.

Nghiên cứu của **Drake và cộng sự (2013)** trên *Journal of Clinical Sleep Medicine* cho người tham gia uống 400 mg caffeine vào thời điểm ngay trước giờ ngủ, 3 giờ hoặc 6 giờ trước giờ ngủ. Kết quả: **ngay cả khi uống 6 tiếng trước giờ ngủ, caffeine vẫn làm tổng thời gian ngủ giảm hơn 1 giờ** so với giả dược, và nhiều người không tự nhận ra giấc ngủ của mình bị ảnh hưởng. Bài [caffeine ở lại trong cơ thể bao lâu](/kien-thuc/caffeine-o-lai-trong-co-the-bao-lau/) giải thích kỹ hơn về thời gian bán thải.

| Thời điểm | Gợi ý cho tuần trực | Lý do |
|---|---|---|
| Buổi sáng | Một ly cà phê hoặc trà xanh nếu quen | Tỉnh táo cho ngày làm việc |
| Sau 14 giờ | Ngưng cà phê, trà xanh, nước tăng lực | Caffeine tồn tại nhiều giờ, ảnh hưởng giấc ngủ đầu đêm |
| Khi bị gọi dậy lúc nửa đêm | Nước lọc, nước ấm không caffeine | Sự cố thường xử lý trong 1–2 giờ, cần ngủ lại được |
| Sự cố kéo dài đến sáng | Có thể dùng một lượng caffeine nhỏ ở đầu giai đoạn xử lý, không dùng ở cuối | Tránh "gồng" bằng caffeine rồi không ngủ bù được |
| Sau ca, trước khi lái xe | Không dựa vào caffeine để lái xe khi buồn ngủ | Nếu quá buồn ngủ, nghỉ ngắn hoặc đi xe công nghệ |

## Ngủ bù thế nào cho đúng?

### Giấc ngủ ngắn có kế hoạch

Một nghiên cứu nổi tiếng của **NASA do Mark Rosekind và cộng sự** thực hiện với phi công đường dài (báo cáo năm 1994) cho phép phi công nghỉ ngắn trong buồng lái theo kế hoạch. Giấc ngủ ngắn trung bình khoảng **26 phút** đi kèm hiệu suất cải thiện khoảng **34%** và độ tỉnh táo tăng khoảng **54%** so với nhóm không nghỉ. Từ đó, khái niệm "giấc ngủ NASA" được nhắc đến rộng rãi.

Viện Quốc gia về An toàn và Sức khỏe Nghề nghiệp Hoa Kỳ (NIOSH), trong tài liệu đào tạo về giờ làm việc dài cho điều dưỡng, cũng đề cập đến giấc ngủ ngắn như một chiến lược giảm mệt mỏi. Một nghiên cứu thí điểm năm 2020 còn thử nghiệm "caffeine-nap" (uống caffeine ngay trước giấc ngủ ngắn) trong ca đêm mô phỏng, nhưng đây mới là nghiên cứu nhỏ.

Gợi ý thực tế cho người trực:

- **Trước tuần trực**: ngủ đủ giấc mấy đêm trước, đừng bắt đầu tuần trực với "nợ ngủ".
- **Tối có lịch trực**: đi ngủ sớm hơn thường lệ khoảng 30–60 phút để có giấc ngủ dài trước khi có thể bị gọi.
- **Sau đêm bị gọi**: một giấc ngắn 20–30 phút đầu giờ chiều; giấc ngắn giúp hạn chế quán tính giấc ngủ khi dậy. Xem thêm bài [ngủ trưa bao lâu là tốt](/kien-thuc/ngu-trua-bao-lau-la-tot/).
- **Tránh ngủ bù dài lúc cuối chiều**: dễ khiến tối hôm đó khó ngủ.
- **Cuối tuần sau tuần trực**: ngủ thêm một chút không sao, nhưng giữ giờ dậy không lệch quá 1–2 tiếng để nhịp sinh học không bị xáo trộn thêm.

### Quy trình tuần trực của anh Phong

| Giờ | Việc | Ghi chú |
|---|---|---|
| 14 giờ | Ly cà phê cuối cùng trong ngày | Sau đó chỉ uống nước, trà không caffeine |
| 18 giờ 30 | Ăn tối vừa phải, đi bộ 20 phút | Không ăn quá no |
| 20 giờ 30 | Chơi với con, tắm nước ấm | Giảm đèn trong nhà |
| 21 giờ 15 | Kiểm tra bàn giao ca, sạc điện thoại, mở sẵn runbook | Laptop để bàn bên giường |
| 21 giờ 30 | Lên giường, đặt điện thoại úp, chỉ bật âm báo cảnh báo khẩn | Không kiểm tra bảng giám sát "cho chắc" |
| Khi bị gọi | Hai phút đầu: đèn vàng, nước, đọc cảnh báo, checklist | Thao tác khó hoàn tác cần người thứ hai |
| Sau sự cố | Ghi nhật ký, đóng laptop, thở chậm 5 phút | Không mở mạng xã hội |
| Ngày hôm sau | Giấc ngắn 20–30 phút sau bữa trưa | Báo trước với quản lý nếu đêm có sự cố dài |

## Sức khỏe của người trực cũng là độ tin cậy của hệ thống

Anh Phong mang những gì học được đến buổi họp nhóm. Cuốn *Site Reliability Engineering* của Google, chương "Being On-Call", là tài liệu nhiều đội vận hành tham khảo. Sách khuyến nghị kỹ sư không nên dành quá **25% thời gian** cho trực on-call, và khối lượng sự cố nên được giới hạn, khoảng **tối đa hai sự cố cho mỗi ca trực 12 giờ**, để người trực có thời gian xử lý kỹ, phân tích sau sự cố và nghỉ ngơi.

Từ đó, nhóm anh thay đổi vài điều:

- **Giảm cảnh báo rác**: cảnh báo nào không cần hành động ngay ban đêm thì chuyển sang xử lý giờ hành chính. Mỗi lần bị gọi vì cảnh báo "không cần thiết" là một đêm bị cắt vụn vô ích.
- **Luân phiên công bằng**: thêm người trực dự phòng, không để một người trực hai tuần liền.
- **Nghỉ bù sau đêm có sự cố dài**: được đi làm muộn hoặc nghỉ nửa ngày.
- **Phân tích sau sự cố không đổ lỗi**: tập trung sửa hệ thống và quy trình, không trách người trực vì sai sót lúc 3 giờ sáng.

## Theo quan niệm phương Đông: thức đêm hao âm huyết

Theo quan niệm phương Đông, ban đêm là lúc dương khí thu vào trong, âm huyết được nuôi dưỡng; thức đêm thường xuyên được cho là làm hao tổn âm huyết, khiến người ta dễ "hư hỏa": bứt rứt, khô miệng, mắt mỏi, ngủ không sâu. Người xưa coi trọng việc thuận theo thời tiết ngày đêm, ăn uống điều độ, giữ tâm thư thái trước khi ngủ.

Nghề canh hệ thống ban đêm không thể "thuận thiên thời" hoàn toàn, nhưng có thể bù bằng giờ giấc đều đặn ở những tuần không trực. Đây là góc nhìn văn hóa để tham khảo, không thay thế đánh giá y khoa.

## Khi nào cần đi khám?

Người làm vận hành, trực hệ thống nên gặp bác sĩ, ưu tiên chuyên khoa giấc ngủ hoặc thần kinh, khi:

- Khó ngủ hoặc buồn ngủ quá mức kéo dài nhiều tuần, kể cả trong những tuần không trực.
- Ngủ gật khi lái xe, suýt gây tai nạn, hoặc có những "khoảng trống" mất tập trung ban ngày.
- Ngáy to, có người chứng kiến ngừng thở khi ngủ, sáng dậy đau đầu.
- Tâm trạng sa sút, cáu gắt, lo âu kéo dài, mất hứng thú với công việc và gia đình.
- Phải dùng rượu, thuốc ngủ hoặc chất kích thích mới ngủ được hay mới tỉnh được.
- Đau ngực, hồi hộp, tăng huyết áp, rối loạn tiêu hóa kéo dài.

Bác sĩ có thể đánh giá rối loạn giấc ngủ do làm ca, ngưng thở khi ngủ, trầm cảm, lo âu và đưa ra hướng xử lý phù hợp, bao gồm liệu pháp nhận thức hành vi cho mất ngủ, điều chỉnh ánh sáng và lịch ngủ, hoặc thuốc khi cần thiết theo chỉ định.

## Một tách trà ấm không caffeine sau ca trực

Trong danh sách "nước uống tuần trực" của anh Phong, sau 14 giờ chỉ còn nước lọc và trà không caffeine. **Trà Xấu Hổ Tím – Tâm Sen** của QHUB HERBAL là một lựa chọn trong dòng trà buổi tối, thành phần theo nhãn gồm **xấu hổ tím 30%, tâm sen 10%, lạc tiên, đinh lăng, hoa cúc vàng và cỏ ngọt**. Trà không có lá chè nên không chứa caffeine, không thêm đường; nước trà vàng nhạt, thơm hoa cúc, đắng dịu của tâm sen và hậu ngọt nhẹ của cỏ ngọt.

Theo quan niệm phương Đông, tâm sen và lạc tiên là những vị thường được dùng với ý thanh tâm, còn hoa cúc vàng có tính mát. Đó là công năng truyền thống của từng vị thảo mộc, không phải tác dụng của hộp trà. Với anh Phong, một tách trà ấm pha lúc 21 giờ là nghi thức nhỏ đánh dấu "đã bàn giao xong, giờ là thời gian của mình", thay cho lon nước tăng lực ngày trước. Thông tin chi tiết có tại [trang sản phẩm Trà Xấu Hổ Tím – Tâm Sen](/san-pham/xau-ho-tim-tam-sen/).

Giá niêm yết 140.000đ, giá bán 105.000đ/hộp 30 gói × 3 g, cùng giá ở mọi kênh, ưu đãi tặng hộp khác nhau theo kênh: đặt tại website qhubherbal.com được **mua 2 tặng 1** (không áp dụng thêm mã giảm giá); trên TikTok Shop và Shopee là mua 3 tặng 1; kênh nào cũng được chọn hộp tặng khác vị. Miễn phí giao hàng toàn quốc, đổi trả trong 7 ngày, thanh toán khi nhận hàng (COD).

[[buy:xau-ho-tim-tam-sen]]

**Lưu ý khi dùng:** người đang dùng thuốc (nhất là thuốc ngủ, thuốc chống trầm cảm, thuốc huyết áp, tim mạch, tiểu đường), người huyết áp thấp, phụ nữ có thai, cho con bú và trẻ em cần hỏi ý kiến bác sĩ trước khi dùng. Người dị ứng cây họ Cúc thận trọng vì công thức có hoa cúc vàng. Không dùng trà thay cho việc đi khám khi có các dấu hiệu nêu trên. Ngưng dùng nếu thấy chóng mặt, mẩn ngứa hay biểu hiện bất thường.

## Lời kết

Ba tháng sau, nhóm của anh Phong cắt được gần một nửa số cảnh báo ban đêm không cần thiết. Lịch trực có thêm người dự phòng, và ai có sự cố kéo dài quá 2 giờ sáng được đi làm muộn hôm sau. Anh Phong đi khám vì những cơn buồn ngủ khi lái xe; bác sĩ không phát hiện ngưng thở khi ngủ, nhưng hướng dẫn anh giữ giờ dậy cố định, ngủ ngắn đúng cách và giảm caffeine buổi chiều. Anh làm theo, và những tuần sau trực không còn kéo dài như trước.

"Vẫn mệt, nhưng không còn kiệt sức," anh nói với chị Lan. Những gì thay đổi không đến từ một ly nước nào, mà từ quy trình tốt hơn cho cả hệ thống lẫn con người, từ việc chịu đi khám, và từ sự đồng thuận của cả đội rằng giấc ngủ của người trực cũng là một phần của độ tin cậy. Hệ thống phải chạy 24/7. Con người thì không.

*Thông tin mang tính tham khảo, không thay thế tư vấn y khoa. Trà Xấu Hổ Tím – Tâm Sen là thực phẩm, không phải là thuốc và không có tác dụng thay thế thuốc chữa bệnh.*

*Nhân vật trong bài là nhân vật minh họa.*
