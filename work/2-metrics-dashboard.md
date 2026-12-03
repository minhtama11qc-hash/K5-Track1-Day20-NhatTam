# Chặng 2 · Đo và dựng dashboard

## Bộ metric (Bước 1)

| # | Metric | Định nghĩa | Tính từ file và cột nào | Output hay outcome | Vì sao chọn |
|---|---|---|---|---|---|
| 1 | | | | | |

**Activation:** sự kiện bắt đầu · sự kiện activation · khung thời gian

**Retention (6 thành phần):**
1. Ai:
2. Mốc bắt đầu:
3. Hành vi tính là quay lại:
4. Nhịp:
5. Kỳ đo:
6. Mẫu số:

**North Star:**  · **Chỉ báo sớm:**  · **Chỉ số canh chừng:**

## Ba giả thuyết
1. Người học … thì … nhiều hơn, vì ….
2.
3.

## Lọc tài khoản (Bước 2)
Lọc những nhóm nào, dựa vào cột hay hành vi nào, bao nhiêu tài khoản, các số chính đổi bao nhiêu:

Mọi số dưới đây tính bằng [analysis/chang2.py](analysis/chang2.py), khoảng **07/10–30/11/2026** (trừ chỗ ghi khác). Bảng tổng hợp ở [analysis/bang/](analysis/bang/).

| Nhóm bỏ ra | Tài khoản | Có dấu vết (toàn data) | Dựa vào đâu |
|---|---|---|---|
| `dev` | 5 | 3 | Tên nhóm là của đội làm app; hành vi đồng nhất với thử app: một tài khoản gửi 81 tin, trong đó có nhiều tin "hi" và dán lại cùng một câu |
| `labcoach-k3` | 21 | 0 | Tên nhóm là người hỗ trợ; không có dấu vết nên bỏ chỉ đổi mẫu số "tổng tài khoản" |
| `(không ghi)` | 53 | 9 | Không có lớp để xác nhận là người học; vài tài khoản tạo lẻ ngoài các đợt nhập danh sách lớp (13/10, 17/11, 26/11, 29/11). Có thể bỏ nhầm người học thật |

Tổng: 2.115 → **2.036** tài khoản. Bỏ thêm chỉ làm người hoạt động giảm 598 → **588**, vì phần lớn tài khoản bị bỏ chưa từng dùng.

**Giữ lại nhưng theo dõi:** `HV0C9965` (lớp `AI20K Level 3-4`) có 2.221 sự kiện video, gần như dồn vào 23–24/11, và 72 tin đều là bấm nút. Chưa đủ chứng cứ là tài khoản thử. Bỏ ra thì tin giảm 1.636 → 1.564 nhưng **tin tự viết không đổi (1.110)**, sự kiện video giảm 46.190 → 43.969. Vì vậy dashboard đếm **người**, không đếm sự kiện.

**Tài khoản có sẵn nhưng chưa dùng:** 1.429/2.115 (67,6%) không có dấu vết nào; 2A 0/148, 2B 1/148, `AI20K Level 2` 17/362. Chia cho tổng tài khoản chủ yếu đo việc nhập danh sách lớp.

## Năm ngã rẽ (Bước 3)

| # | Ngã rẽ | Phương án chọn | Số | Phương án bỏ | Số | Vì sao chọn |
|---|---|---|---|---|---|---|
| N1 | Lọc tài khoản | Bỏ `dev`, `labcoach-k3`, `(không ghi)` | 588 hoạt động; 208 người xem hết ≥ 1 video; 1.636 tin, 1.110 tự viết | Không lọc (hoặc chỉ bỏ dev và labcoach) | Không lọc: 598; 211; 1.729 tin, 1.190 tự viết. Chỉ bỏ dev và labcoach: 595; 209; 1.656; 1.130 | Đếm người ít đổi, nhưng số tin lệch: không lọc thì tin tự viết cao hơn 7,2%. Không xác nhận được nhóm `(không ghi)` là người học nên bỏ |
| N2 | Ai là người hoạt động, trong khoảng thời gian nào | Có ít nhất một hành động ở 02, 04, 05, 07 hoặc 08, từ 07/10 (mọi file đã bắt đầu ghi, trừ sổ ra mắt 17/11). File 06 không tính vì là lời tự hiện | 588 (chat: 205/588 = 34,9%) | Mọi dấu vết, toàn bộ data từ 16/09 | 674. Nếu lấy người chat toàn data chia 588: 291/588 = 49,5% | File chat có từ 16/09, video từ 06/10: trộn kỳ thì tỷ lệ chat thổi lên 14,6 điểm. Toàn data có 73 người chat nhưng không có dòng file 02; trong cửa sổ này còn 0. Nếu chỉ tính người "có học" (phát video, tự viết tin hoặc viết sổ): 439 |
| N3 | Thế nào là xem hết (và một lượt xem là gì) | Cặp người × video; phần đã phát bỏ trùng ≥ 80% độ dài | 2.095/4.930 cặp = 42,5%; 208/583 người mở video = 35,7% | Có `video_ended`; hoặc cộng thẳng đoạn; hoặc tính mỗi lần mở | `video_ended`: 1.977 cặp = 40,1%, 210 người = 36,0%. Cộng trùng: 43,4% cặp. Mỗi lần mở: 2.225/9.622 = 23,1%. Ngưỡng 70% / 90%: 43,5% / 41,2% cặp | `video_ended` sinh ra được khi tua tới cuối: 87/1.977 cặp phát dưới 80%; ngược lại 205 cặp ≥ 80% không có sự kiện. Hai sai lệch bù nhau nên **tổng trông giống nhưng không cùng cặp**. Cộng trùng làm 946 cặp vượt 100%. Ngưỡng ít ảnh hưởng (70–90% lệch 2,3 điểm). Điểm yếu: 1.995 cặp không có đoạn phát nào; chỉ tính cặp có đoạn thì 2.095/2.935 = 71,4%. Bỏ 6 video không có độ dài |
| N4 | Ai dùng Sổ hiểu bài, mẫu số | Có ít nhất một bản viết (`hoc_vien_viet`), chia người hoạt động **từ 17/11** | 25/314 = 8,0% | Mở tab là dùng; mẫu số khác | Mở: 113/314 = 36,0%. Viết chia 588: 4,3%; chia 2.036: 1,2%. Mở chia 2.036: 5,6% | Mở tab chưa tạo giá trị; 88 người mở mà không viết. Sổ ra mắt 17/11 nên tính người chỉ dùng app trước đó là không công bằng |
| N5 | Thế nào là quay lại | Có ngày học khác trong ngày 1–7 sau ngày học đầu (ngày học: phát video, tự viết tin hoặc viết sổ); mẫu số: người có ngày đầu 07/10–23/11 | 188/380 = 49,5% | Đếm số phiên: ≥ 2 `session_started` trong ngày 0–7 | 212/380 = 55,8%. Cả kỳ: ≥ 2 phiên 326/588 = 55,4%, ≥ 2 ngày có học 229/588 = 38,9% | 42 người có ≥ 2 phiên nhưng chỉ trong một ngày, nên đếm phiên là thổi phồng. Mốc đầu ≤ 23/11 để ai cũng có đủ 7 ngày. Nếu bắt buộc sang **ngày học mới** (khớp kết luận nhịp Chặng 1): 165/380 = 43,4%. Nhóm K4 có thể đã học trước 07/10 nên "ngày đầu" của họ bị cắt |

**Kiểm thêm cho N3 (bằng đồng hồ, [analysis/kiem_dong_ho.py](analysis/kiem_dong_ho.py)):** các đoạn "đã phát" có thể dài hơn thời gian thật. Ví dụ cặp 4 của phiếu kiểm tay: ở lần mở đầu, log ghi đã phát khoảng 165 giây nhưng chỉ cách lúc mở 33 giây, trong khi tốc độ gần như luôn được ghi là 1×; chưa rõ do tua hay tốc độ không được ghi đủ, hay do lỗi log.
- Trong 2.095 cặp "xem hết", 44 cặp (2,1%, 21 người) phát nhiều hơn 2 lần thời gian đồng hồ. Bỏ chúng: 2.051/4.930 = 41,6% cặp; 198/583 = 34,0% người (thay vì 42,5% và 35,7%). Ngưỡng 1,5 lần bỏ 80 cặp, còn 40,9%; ngưỡng 1,25 lần bỏ 223 cặp, còn 38,0%. Số giảm nhẹ nên giữ luật chính, coi 42,5% là mức trên. Thời gian đồng hồ tính rộng tay, nên số cặp bất thường là mức tối thiểu.
- Trong 1.995 cặp không có đoạn phát, 1.428 cặp chỉ mở một lần và 1.481 cặp có dấu vết kéo dài dưới 30 giây: phần lớn giống mở rồi bỏ, nhưng không loại trừ được log thiếu. 163 người chỉ có loại cặp này.

## Kiểm tay 10 cặp người × video (Bước 4)
Khớp … / 10 (Tâm, cặp 1–5: **4/5**; Nhật, cặp 6–10: *chưa kiểm*). Chi tiết: [phiếu kiểm tay](analysis/kiem-tay.md). Những trường hợp lệch và vì sao: **cặp 4** – luật ≥ 80% ghi "có" (93%), kiểm tay kết luận "không", vì log ghi phát 164,7 giây trong 33 giây và 108,2 giây trong 9 giây. Luật chỉ cộng đoạn, không so với đồng hồ; mức ảnh hưởng đã đo ở mục kiểm thêm cho N3.

## Đối chiếu với AI (Bước 4)
**Câu hỏi 1:** "Bao nhiêu % người học xem hết video?"
- Câu trả lời của AI (dán nguyên):
- Số của chúng tôi:
- Khác ở đâu, vì sao, bên nào đúng hơn theo tiêu chí nào:

**Câu hỏi 2:** "Bao nhiêu % người học dùng trợ giảng AI?"
- Câu trả lời của AI:
- Số của chúng tôi:
- Khác ở đâu, vì sao:

## Dashboard (Bước 5)

**Ảnh dashboard:** `dashboard/dashboard.png` · **Nguồn:** link Sheets hoặc Looker Studio (quyền xem), hoặc file trong `dashboard/`

### A. Tổng quan (tối đa 6 thẻ)

| Thẻ | Con số | Định nghĩa | Mẫu số | Output hay outcome |
|---|---|---|---|---|
| | | | | |

### B. Theo tính năng
- **Video:**
- **Trợ giảng AI:**
- **Sổ hiểu bài:**

### C. Phân nhóm người dùng (điền ở Chặng 4)

### Ba insight

| # | Điều thấy (có số) | Vì sao có thể như vậy | Nên làm gì hoặc kiểm gì tiếp |
|---|---|---|---|
| 1 | | | |
| 2 | | | |
| 3 | | | |

Giả thuyết ở Bước 1 được kiểm: đúng, sai, hay chưa đủ data?
