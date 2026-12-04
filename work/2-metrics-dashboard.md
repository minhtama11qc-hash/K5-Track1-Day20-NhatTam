# Chặng 2 · Đo và dựng dashboard

## Bộ metric (Bước 1)

| # | Metric | Định nghĩa | Tính từ file và cột nào | Output hay outcome | Vì sao chọn |
|---|---|---|---|---|---|
| 1 | **Tỷ lệ học viên xem hết ≥ 1 video (Activation — Video)** | % học viên mở video (sau lọc, `07/10–30/11`) có ít nhất 1 cặp `người × video` đạt độ phủ bỏ trùng ≥ 80% `do_dai_giay` | `04_video_events.csv` (`cac_doan_da_xem`, `su_kien`) + `03_videos.csv` (`do_dai_giay`) + `01_learners.csv` (`nhom_lop`) | **Outcome** | Đo lần đầu học viên thật sự hoàn tất ít nhất một video bài giảng thay vì chỉ bấm mở rồi thoát |
| 2 | **Tỷ lệ hoàn thành cặp video (Video Completion Rate)** | % cặp `người × video` đã mở đạt độ phủ phát bỏ trùng ≥ 80% độ dài video (bỏ 6 video trống độ dài) | `04_video_events.csv` (`ma_hv`, `video`, `cac_doan_da_xem`) + `03_videos.csv` (`do_dai_giay`) | **Outcome** | Đo độ sâu thực tế của tính năng Xem video; tránh bẫy `video_ended` do tua thẳng tới cuối |
| 3 | **Tỷ lệ học viên quay lại sau 7 ngày (7-Day Learning Retention)** | % học viên có thêm ≥ 1 ngày học khác (phát video, tự viết tin AI, hoặc viết sổ) trong ngày 1–7 sau ngày học đầu | `04_video_events.csv`, `05_tutor_chat.csv`, `07_notebook_entries.csv` (`ma_hv`, `thoi_diem_vn`) | **Outcome** | Chứng minh người học thấy đủ giá trị để quay lại học tiếp ở các buổi sau, không đo phiên mở tab ảo |
| 4 | **Tỷ lệ học viên tự viết hỏi Trợ giảng AI (Active AI Self-Typed)** | % học viên hoạt động (`07/10–30/11`) có ≥ 1 tin nhắn tự viết (đã loại tin bấm nút tự điền) | `05_tutor_chat.csv` (`ma_hv`, `cau_hoc_vien_viet`, `thoi_diem_vn`) + `02, 04, 07, 08` cho mẫu số | **Output** (proxy engagement) | Đo mức độ chủ động tìm đến trợ giảng AI; tách riêng với thao tác bấm nút bị động |
| 5 | **Tỷ lệ dùng Sổ hiểu bài thực chất (Notebook Writing Rate)** | % học viên hoạt động **từ 17/11** có ít nhất 1 bản tự viết ý chính (`hoc_vien_viet` không trống) | `07_notebook_entries.csv` (`ma_hv`, `hoc_vien_viet`) + mẫu số người hoạt động từ `17/11` (`02, 04, 05, 07, 08`) | **Outcome** | Đo việc người học thật sự diễn đạt lại kiến thức bằng lời mình, không tính người chỉ mở tab xem qua |
| 6 | **Tỷ lệ sửa lại ý sau nhận xét Snoop (Notebook Revision Rate)** | % người đã viết Sổ hiểu bài có `so_lan_nho_nhan_xet >= 2` (đọc góp ý của Snoop, sửa lại và nhờ chấm tiếp) | `07_notebook_entries.csv` (`ma_hv`, `so_lan_nho_nhan_xet`) | **Outcome** | Phản ánh rõ nhất vòng lặp "AI nhận xét → người học tự sửa để hiểu sâu hơn" |
| 7 | **Tỷ lệ tin bấm nút trong tổng tin AI (Guardrail — Passive Click Share)** | % tin nhắn thuộc 2 mẫu app tự điền trên tổng số tin nhắn chat AI (`07/10–30/11`) | `05_tutor_chat.csv` (`cau_hoc_vien_viet`) | **Output** (chỉ số canh chừng) | Canh chừng việc đẩy số lượng chat AI bằng cách ép bấm nút gợi ý thay vì hỏi thật |
| 8 | **Độ trễ phản hồi AI & Tua bỏ qua câu hỏi (Guardrail — UX)** | Trung vị / p90 `do_tre_ms` của AI và tỷ lệ lượt tua có `tua_qua_cau_hoi = 1` | `05_tutor_chat.csv` (`do_tre_ms`); `04_video_events.csv` (`tua_qua_cau_hoi`) | **Output** (chỉ số canh chừng) | Canh chừng trải nghiệm: AI trả lời quá chậm hoặc câu hỏi giữa video gây khó chịu khiến học viên tua bỏ qua |

**Activation:**
- **Sự kiện bắt đầu:** Ngày đầu tiên học viên có hành động trên app trong cửa sổ `07/10–30/11/2026` (không dùng `ngay_tao_tai_khoan` vì hơn 2.000 tài khoản được nhập hàng loạt ngày `10/09` và `05/11`).
- **Sự kiện activation:** Hoàn thành xem hết ≥ 1 video (độ phủ phát bỏ trùng ≥ 80% độ dài video) hoặc viết ≥ 1 ý chính trong Sổ hiểu bài.
- **Khung thời gian:** Trong vòng 7 ngày kể từ ngày có hành động đầu tiên.

**Retention (6 thành phần):**
1. **Ai:** Học viên thật sau lọc (bỏ `dev`, `labcoach-k3`, `(không ghi)`) có ít nhất 1 ngày học (phát video, tự viết tin AI, hoặc viết Sổ hiểu bài).
2. **Mốc bắt đầu:** Ngày học đầu tiên của học viên trong giai đoạn `07/10–23/11/2026` (chốt ở `23/11` để mọi học viên đều có đủ 7 ngày theo dõi đến `30/11`).
3. **Hành vi tính là quay lại:** Có ít nhất 1 **ngày học khác** (phát video, tự viết tin AI, hoặc viết Sổ hiểu bài) trong khoảng ngày `+1` đến `+7` sau ngày học đầu.
4. **Nhịp:** Theo tuần / chu kỳ 7 ngày (phù hợp nhịp học theo đợt buổi học, tránh dùng DAU).
5. **Kỳ đo:** Kỳ 1 (7 ngày đầu sau ngày học đầu: ngày 1–7).
6. **Mẫu số:** Tổng số học viên sau lọc có ngày học đầu tiên từ `07/10` đến `23/11/2026` (`N = 380` → kết quả `188/380 = 49,5%`).

**North Star:** Số học viên hoàn thành bài học thực chất (xem hết ≥ 1 video theo luật ≥ 80% bỏ trùng **hoặc** viết ≥ 1 ý chính trong Sổ hiểu bài; hiện đạt `208` học viên xem hết ≥ 1 video / `588` người hoạt động) · **Chỉ báo sớm:** Tỷ lệ học viên tự viết câu hỏi cho Trợ giảng AI (`175/588 = 29,8%`) và tỷ lệ mở Sổ hiểu bài từ 17/11 (`113/314 = 36,0%`) · **Chỉ số canh chừng:** Tỷ lệ tin bấm nút bị động (`526/1.636 = 32,2%`), độ trễ AI (`median = 2,44s`, `p90 = 4,73s`) và số lượt tua qua câu hỏi giữa video (`24/5.732 = 0,4%`).

## Ba giả thuyết
1. Người học chủ động tự viết câu hỏi cho Trợ giảng AI thì có tỷ lệ xem hết video (≥ 80%) cao hơn nhóm không tự viết hỏi AI, vì họ được gỡ vướng ngay tại chỗ thay vì bỏ dở bài.
2. Phần lớn lượt mở video không hoàn thành bị rơi rụng ngay từ lúc mới mở hoặc 10–15% đầu video, vì rào cản lớn nhất nằm ở bước bắt đầu vào bài chứ không phải ở giữa/cuối video.
3. Với Sổ hiểu bài (ra mắt `17/11`), tỷ lệ chuyển từ *mở tab sổ* sang *viết ý chính* còn thấp (< 25%), nhưng nhóm đã viết ý chính sẽ có tỷ lệ nhờ Snoop nhận xét lại (lần ≥ 2) cao (> 50%), cho thấy rào cản nằm ở bước khởi đầu viết chứ không phải chất lượng nhận xét của AI.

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
**Khớp 9 / 10** (Tâm, cặp 1–5: 4/5; Nhật, cặp 6–10: 5/5). Chi tiết: [phiếu kiểm tay](analysis/kiem-tay.md).

Những trường hợp lệch và vì sao: **cặp 4** – luật ≥ 80% ghi "có" (93%), kiểm tay kết luận "không", vì log ghi phát 164,7 giây trong 33 giây và 108,2 giây trong 9 giây. Luật chỉ cộng đoạn, không so với đồng hồ; mức ảnh hưởng đã đo ở mục kiểm thêm cho N3.

- **Phần của Nhật (Cặp 6–10 trong [kiem-tay.md](analysis/kiem-tay.md)):** Khớp **5 / 5** với luật `≥ 80% bỏ trùng` trong [dap-an-luat.md](analysis/dap-an-luat.md).
  - Đáng chú ý nhất là **Cặp 8 (`HVD29C27 × d27-r1-v03`)**: có sự kiện `video_ended` nhưng thực chất mở từ giây 357.9, tua sang 455.2 và chỉ phát đoạn cuối 455.2–649s (~30% video) → cả kiểm tay lẫn luật `≥ 80%` đều kết luận **không xem hết**, chứng minh dùng `video_ended` sẽ bắt nhầm.

## Đối chiếu với AI (Bước 4)
*(Công cụ: **Claude** — đã tắt mục "Giúp cải thiện các mô hình AI của chúng tôi" trong Quyền riêng tư trước khi tải 5 file `01`–`05` lên).*

**Câu hỏi 1:** "Bao nhiêu % người học xem hết video?"
- **Câu trả lời của AI (dán nguyên):**
> Trong số người học có hoạt động, khoảng 29% đã xem hết ít nhất một video, và khoảng 44% đã dùng trợ giảng AI. Tính trên toàn bộ tài khoản đăng ký thì thấp hơn nhiều, vì chỉ khoảng 1/3 tài khoản từng hoạt động.
>
> | Câu hỏi | Trên người học có hoạt động (686) | Trên toàn bộ tài khoản (2.115) |
> |---|---|---|
> | Xem hết ít nhất 1 video | 29,0% (199 người) | 9,4% |
> | Dùng trợ giảng AI | 43,6% (299 người) | 14,1% |
>
> "Có hoạt động" là người có ít nhất một dòng trong dữ liệu video, chat hoặc app. Mình dùng mốc này làm số chính vì nhiều lớp (2A, 2B, labcoach-k3) gần như không có dữ liệu, nên chia cho 2.115 sẽ làm tỉ lệ thấp đi.
>
> **Về việc xem hết video**
> - Mình tính một video là "xem hết" khi các đoạn đã xem (gộp phần trùng, kể cả khi tua lại) phủ từ 90% độ dài trở lên. Cách này gần khớp với sự kiện "kết thúc video" của hệ thống (39,5% so với 40,3%).
> - Trong số 594 người từng mở video, 33,5% xem hết ít nhất một video.
> - Tính theo lượt, 40,3% số cặp (người học, video) đã mở được xem hết. Nếu đổi ngưỡng thành 80% thì là 41,6%, thành 95% thì là 38,7%.
> - Mức xem hết toàn bộ rất thấp: chỉ 17,3% người học xem hết từ một nửa số video họ đã mở, và 0,5% xem hết tất cả. Trung vị là 0 video xem hết mỗi người, vì nhiều người chỉ mở rồi thoát sớm.
> - Sáu video thiếu độ dài trong file 03_videos.csv. Mình ước lượng độ dài bằng điểm xem xa nhất của mọi người học, nên các video này có thể lệch một chút.

- **Số của chúng tôi:** **35,7%** số người mở video xem hết ≥ 1 video (`208/583`), hoặc **42,5%** số cặp `người × video` (`2.095/4.930`), theo luật phủ bỏ trùng ≥ 80% trong cửa sổ `07/10–30/11` sau lọc tài khoản (bỏ 6 video thiếu độ dài).
- **Khác ở đâu, vì sao, bên nào đúng hơn theo tiêu chí nào:**
  - *Điểm AI làm tốt:* Biết gộp đoạn trùng (không cộng thẳng vượt 100%) và biết kiểm độ nhạy ngưỡng (`80%`, `90%`, `95%`).
  - *4 chỗ AI sai / lệch so với nhóm:*
    1. **Không lọc tài khoản nội bộ/test (N1):** Giữ nguyên toàn bộ `2.115` tài khoản (gồm `dev`, `labcoach-k3`, `(không ghi)`), nên mẫu số là `686` người hoạt động / `594` người mở video thay vì `588` / `583`.
    2. **Lệch khoảng thời gian tử số và mẫu số (N2):** Mẫu số `686` lấy toàn bộ data từ `16/09` (gồm cả những người chỉ chat trước `06/10` khi file video `04` chưa bắt đầu ghi), khiến tỷ lệ `199/686 = 29,0%` bị kéo thấp giả tạo.
    3. **Tự ước lượng 6 video thiếu độ dài & chọn ngưỡng 90% (N3):** AI tự lấy điểm xem xa nhất làm độ dài cho 6 video trống thay vì loại bỏ, tạo thêm sai số giả định.
    4. **Chưa thấy hai sai lệch bù nhau của `video_ended`:** AI cho rằng `video_ended` gần khớp độ phủ 90%, nhưng không phát hiện `87` cặp có `video_ended` mà phát `< 80%` (như Cặp 8 kiểm tay chỉ xem 30%) và `205` cặp phát `≥ 80%` không có `video_ended`.
  - *Kết luận:* Số của nhóm đúng hơn theo 3 tiêu chí: lọc sạch tài khoản không phải người học, khớp cùng cửa sổ thời gian giữa tử số và mẫu số, và không tự ước lượng độ dài video bị thiếu.

**Câu hỏi 2:** "Bao nhiêu % người học dùng trợ giảng AI?"
- **Câu trả lời của AI (dán nguyên):**
> *(Cùng bảng trên: **43,6% (299/686 người có hoạt động)**; **14,1% trên 2.115 tài khoản**).*
>
> **Về việc dùng trợ giảng AI**
> - Mình tính người học chủ động hỏi hoặc @gọi một trợ giảng AI, hoặc trả lời một bình luận của AI trong phần thảo luận. Chỉ tính người chủ động hỏi hoặc @gọi thì là 296 người (43,1%).
> - Riêng "Trợ giảng Snoop" có 290 người dùng (42,3%).
> - Trung bình mỗi người dùng hỏi khoảng 6,7 câu, nhưng trung vị chỉ là 3 câu, nên đa số dùng khá ít.
> - Trong 299 người dùng AI, có 79 người không có sự kiện xem video nào. Có thể họ hỏi từ trang khác hoặc việc ghi nhận video bị thiếu.

- **Số của chúng tôi:** **29,8%** người hoạt động có **tự viết** tin hỏi AI (`175/588`), hoặc **34,9%** nếu tính cả tin bấm nút tự điền (`205/588`), trong cửa sổ `07/10–30/11` sau lọc tài khoản.
- **Khác ở đâu, vì sao (chênh tới +13,8 điểm % so với số tự viết):**
  1. **Trộn hai mốc thời gian ghi log (N2) — Lỗi lớn nhất:** File `05_tutor_chat.csv` ghi từ `16/09`, sớm hơn `04_video_events.csv` (`06/10`) gần 3 tuần. AI không phát hiện điều này nên tự đoán *"79 người dùng AI không có sự kiện video do hỏi từ trang khác hoặc ghi nhận bị thiếu"*, làm thổi phồng tỷ lệ dùng AI lên `43,6%`. Khi cắt cùng cửa sổ `07/10–30/11`, tỷ lệ (gồm bấm nút) giảm ngay còn `34,9%`.
  2. **Không tách tin bấm nút tự điền khỏi tin tự viết:** AI coi toàn bộ `question`/`mention` là *"chủ động hỏi"* (`296` người), bỏ sót 2 mẫu câu app tự điền chiếm tới `32,2%` tổng tin (`526/1.636`). Tách ra chỉ còn `175/588 = 29,8%` thực sự tự viết.
  3. **Không lọc tài khoản nội bộ/test (N1):** Giữ cả `dev` (riêng 1 tài khoản `dev` gửi `81` tin test) và `(không ghi)`, kéo tăng cả số người lẫn trung bình `6,7 câu/người`.
  - *Kết luận:* Số của nhóm đáng tin hơn vì cùng khung thời gian, đã lọc tài khoản test và tách bạch tin tự viết với tin bấm nút bị động.

## Dashboard (Bước 5)

**Ảnh dashboard:** `dashboard/dashboard.png` *(chụp lại bản hoàn chỉnh sau khi ghép phần C ở Chặng 4)* · **Nguồn:** [dashboard/dashboard.html](dashboard/dashboard.html) *(dựng từ các bảng tổng hợp trong `work/analysis/bang/`, không chứa data gốc hay chữ của người học)*.

### A. Tổng quan (tối đa 6 thẻ)

| Thẻ | Con số | Định nghĩa | Mẫu số | Output hay outcome |
|---|---|---|---|---|
| 1. Học viên hoạt động | **588** *(28,9%)* | Tài khoản sau lọc có ≥ 1 hành động (`02, 04, 05, 07, 08`) trong `07/10–30/11` | 2.036 tài khoản sau lọc | Output |
| 2. Xem hết ≥ 1 video | **35,7%** *(208 người)* | Học viên mở video có ≥ 1 video phủ bỏ trùng ≥ 80% độ dài | 583 học viên mở video (`07/10–30/11`) | **Outcome** |
| 3. Quay lại trong 7 ngày | **49,5%** *(188 người)* | Học viên có thêm ≥ 1 ngày học khác trong ngày 1–7 sau ngày học đầu | 380 học viên có ngày học đầu `07/10–23/11` | **Outcome** |
| 4. Tự viết hỏi Trợ giảng AI | **29,8%** *(175 người)* | Học viên có ≥ 1 tin tự viết cho AI (đã tách bỏ tin bấm nút tự điền; tính cả bấm nút: 34,9%) | 588 học viên hoạt động (`07/10–30/11`) | Output |
| 5. Viết Sổ hiểu bài | **8,0%** *(25 người)* | Học viên có ≥ 1 bản viết ý chính (`hoc_vien_viet`) từ ngày ra mắt `17/11` | 314 học viên hoạt động từ `17/11` | **Outcome** |
| 6. Tỷ lệ tin bấm nút AI *(Canh chừng)* | **32,2%** *(526 tin)* | Tỷ lệ tin nhắn app tự điền trong tổng số tin gửi Trợ giảng AI | 1.636 tổng tin chat sau lọc (`07/10–30/11`) | Output (Guardrail) |

### B. Theo tính năng
- **Video:** Trong `4.930` cặp `người × video` đã mở, có tới `1.995` cặp (`40,5%`) không phát đoạn nào. Trong `2.935` cặp có phát (`420` người), tỷ lệ giữ chân tụt mạnh nhất ở 0–10% đầu (từ `2.935` xuống `2.622` cặp đạt phủ ≥ 10%), sau đó phẳng dần và còn `2.095` cặp (`71,4%` của nhóm có phát; `42,5%` của tổng cặp mở) đạt ngưỡng ≥ 80%.
- **Trợ giảng AI:** Tổng `1.636` tin sau lọc (`1.110` tự viết, `526` bấm nút). Tin dồn rất mạnh vào **Ngày học 1** (`496` tin: `333` tự viết + `163` bấm nút, chiếm `30,3%` tổng tin) và **phút đầu tiên (phút 0)** của video (`304` tin trên toàn bộ các ngày học). Độ trễ phản hồi AI ổn định ở mức trung vị `2,44 giây` (p90 `4,73 giây`).
- **Sổ hiểu bài (từ 17/11):** `113/314` (`36,0%`) người hoạt động đã mở tab sổ, nhưng chỉ `25` người (`8,0%` người hoạt động; `22,1%` người mở sổ) thật sự viết ý chính. Tuy nhiên, trong `25` người viết có tới **`16/25` (`64,0%`)** sửa lại và nhờ Snoop nhận xét từ lần thứ 2 trở lên. Ngày `27/11` tăng vọt (`45` lượt mở, `9` người viết, `7` người nhờ nhận xét lại).

### C. Phân nhóm người dùng (điền ở Chặng 4)

Định nghĩa nhóm và cách tính: [4-segments.md](4-segments.md). Mẫu số: 588 người hoạt động `07/10–30/11` sau lọc. Bảng đủ số: [analysis/bang/c_phan_nhom.csv](analysis/bang/c_phan_nhom.csv). Cột *in nghiêng* là chỉ số dùng để chia nhóm, chỉ để mô tả.

| Nhóm | Số người (%) | Video mở/người | % cặp có phát xem hết | Trung vị video xem hết | % người dùng nút | % tin là tin nút | *Tin tự viết/người* | % mở sổ (từ 17/11) | *% viết sổ* |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Chưa học | 149 (25,3%) | 2,8 | — | 0 | 1,3% | 100,0% | *0,0* | 20,5% | *0,0%* |
| Ghé qua | 210 (35,7%) | 4,6 | 30,3% | 0 | 9,0% | 11,3% | *1,1* | 38,7% | *4,3%* |
| Học đều | 158 (26,9%) | 14,3 | 76,9% | 2 | 25,9% | 73,6% | *0,6* | 29,9% | *0,0%* |
| **Học chủ động (pro)** | **71 (12,1%)** | **18,0** | **76,8%** | **6** | **52,1%** | **22,7%** | ***11,0*** | **55,0%** | ***22,5%*** |

**Đọc nhanh:** pro không xem kỹ hơn học đều (76,8% so với 76,9% cặp có phát xem hết) mà xem nhiều video hơn; học đều hỏi AI gần như chỉ bằng nút (73,6% tin là tin nút).

### Ba insight *(nháp — Nhật và Tâm cùng rà soát chốt chung)*

| # | Điều thấy (có số) | Vì sao có thể như vậy | Nên làm gì hoặc kiểm gì tiếp |
|---|---|---|---|
| 1 | **Nhóm tự viết hỏi AI xem hết video gấp 2,8 lần nhóm không hỏi:** `114/175` (`65,1%`) người tự viết tin AI xem hết ≥ 1 video, so với chỉ `94/408` (`23,0%`) ở nhóm mở video nhưng không tự viết hỏi AI *(kiểm Giả thuyết 1: tương quan thuận rõ rệt)*. | Người học gặp chỗ khó mà chủ động hỏi AI được gỡ vướng kịp thời nên học trọn bài; hoặc nhóm vốn có động lực học cao sẽ đồng thời vừa xem hết video vừa hỏi AI. | Chặng 3–4 cần đọc & gắn nhãn log chat để tách hai khả năng trên: xem tin tự viết là *hỏi sâu / nêu ý riêng* hay chỉ *cộc lốc*, và kiểm xem hỏi AI có thật sự giúp hiểu bài không. |
| 2 | **Rơi rụng video lớn nhất xảy ra ngay trước khi xem:** `1.995/4.930` (`40,5%`) cặp mở video không có đoạn phát nào; nhưng một khi đã phát qua mốc 10% (`2.622` cặp), có tới `2.095/2.622` (`79,9%`) hoàn thành ≥ 80% video *(kiểm Giả thuyết 2: Đúng)*. | Rào cản lớn nhất là bước khởi động / trải nghiệm tải trang hoặc người học bấm mở thử nhiều bài để xem mục lục rồi thoát ngay, chứ không phải video quá dài hay chán ở đoạn giữa. | Kiểm tra tốc độ tải trình phát và thiết kế lại trang chọn bài (hiển thị tóm tắt bài trước khi bấm mở video) để giảm tỷ lệ mở rồi thoát ngay. |
| 3 | **Sổ hiểu bài bị nghẽn nặng ở bước bắt đầu viết, nhưng có độ dính tốt sau khi viết:** Từ `17/11`, `113/314` (`36,0%`) người mở sổ nhưng chỉ `25/113` (`22,1%`) viết ý chính; ngược lại, trong nhóm đã viết có tới `16/25` (`64,0%`) viết lại để nhờ Snoop nhận xét lần ≥ 2 *(kiểm Giả thuyết 3: Đúng)*. | Người học ngại "trang giấy trắng" khi phải tự tóm tắt lại bài bằng lời mình, nhưng một khi đã nhận được góp ý cụ thể từ Snoop thì họ thấy hữu ích và sẵn sàng sửa lại bài. | Thêm khung gợi ý câu mở đầu (scaffold/prompt nhẹ) khi mở Sổ hiểu bài để giảm ma sát viết dòng đầu tiên; tìm hiểu nguyên nhân ngày `27/11` tăng đột biến (`45` người mở, `9` người viết) để nhân rộng. |

Giả thuyết ở Bước 1 được kiểm:
- **Giả thuyết 1:** **Có tương quan thuận mạnh** (`65,1%` vs `23,0%`), nhưng chưa đủ data để khẳng định nhân quả → kiểm tiếp độ sâu câu hỏi ở Chặng 3–4.
- **Giả thuyết 2:** **Đúng** (`40,5%` cặp mở video không phát đoạn nào; qua mốc 10% thì `79,9%` xem tới ≥ 80%).
- **Giả thuyết 3:** **Đúng** (tỷ lệ mở → viết là `22,1% < 25%`; tỷ lệ đã viết → nhờ nhận xét lại lần ≥ 2 là `64,0% > 50%`).
