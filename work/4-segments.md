# Chặng 4 · Phân nhóm, pro user, trả lời sếp

*(Tính bằng [work/analysis/chang4.py](analysis/chang4.py), cửa sổ `07/10–30/11/2026`, trên `588` học viên hoạt động sau lọc; bảng tổng hợp xuất tại [work/analysis/bang/c_phan_nhom.csv](analysis/bang/c_phan_nhom.csv)).*

## Định nghĩa nhóm

| Nhóm | Định nghĩa (tính được từ số đếm hành vi) | Số người | % trên người hoạt động (`N = 588`) |
|---|---|---:|---:|
| **Ghé qua** | Không đạt điều kiện 2 nhóm dưới (`so_ngay < 3`, hoặc `so_ngay ≥ 3` nhưng chưa xem hết video nào, `< 5` tin tự viết và `< 2` ý Sổ hiểu bài) | **406** | **69,0%** |
| **Học đều** | Hoạt động `≥ 3` ngày **và** xem hết `≥ 1` video (độ phủ bỏ trùng `≥ 80%`), nhưng chưa đạt ngưỡng Pro user (`< 5` tin tự viết và `< 2` ý sổ) | **116** | **19,7%** |
| **Học chủ động (Pro user)** | Hoạt động `≥ 3` ngày **và** (`≥ 5` tin AI **tự viết** sau khi tách bỏ tin bấm nút **hoặc** viết `≥ 2` ý trong Sổ hiểu bài) | **66** | **11,2%** |

**Đã kiểm nhóm pro user không lẫn tài khoản test, UAT, nội bộ:**
- Áp dụng đúng danh sách lọc N1 (đã loại bỏ hoàn toàn `dev`, `labcoach-k3`, `(không ghi)`).
- Kiểm tra `nhom_lop` của cả `66` pro user: `65` thuộc `AI20K Level 3-4` và `1` thuộc `3B` — **0 tài khoản nội bộ/test**.
- Kiểm tra trường hợp theo dõi từ Chặng 2 (`HV0C9965` — `2.221` sự kiện video và `72` tin chat đều là bấm nút, `0` tin tự viết, `0` ý sổ): vì luật phân nhóm chỉ đếm **tin tự viết**, `HV0C9965` bị tách ra nhóm *Học đều* và **không lọt vào nhóm Pro user**.

## So sánh ba tính năng giữa các nhóm

| Nhóm | Video (TB video xem hết · % xem hết ≥ 1) | Trợ giảng AI (TB tin tự viết · TB reply bạn học AI · % có tự viết) | Sổ hiểu bài (số người mở · số người viết · tổng ý viết) |
|---|---|---|---|
| **Ghé qua** (`406`) | `0,3` video · `8,9%` xem hết ≥ 1 | `0,6` tin tự viết · `0,0` reply · `16,0%` | `53` mở · `9` viết (`2,2%`) · `24` ý |
| **Học đều** (`116`) | `10,6` video · `100,0%` xem hết ≥ 1 | `0,8` tin tự viết · `0,1` reply · `38,8%` | `32` mở · `3` viết (`2,6%`) · `3` ý |
| **Học chủ động — Pro user** (`66`) | `11,3` video · `84,8%` xem hết ≥ 1 | `12,0` tin tự viết · `2,3` reply · `98,5%` | `28` mở · `13` viết (`19,7%`) · **`74` ý (73,3% toàn hệ thống)** |

*(Lưu ý tránh lập luận vòng lặp: dù `chat_tu_viet` và `so_y_viet` nằm trong điều kiện tách Pro user, ta thấy nhóm Pro user cũng dẫn đầu ở **số video xem hết trung bình** `11,3` và chiếm tới `73,3%` tổng số ý Sổ hiểu bài, đồng thời nhóm Học đều tuy xem trung bình tới `10,6` video nhưng hầu như không tương tác AI hay viết sổ).*

## Chân dung 4 pro user (mỗi người đọc 2)

*(Cả 4 tài khoản đều thuộc lớp `AI20K Level 3-4`, không phải tài khoản test; toàn bộ tin nhắn của 4 người đều đã được gắn nhãn Bộ A để đo độ sâu thực chất).*

| Mã | Học lúc nào, bao lâu một lần | Hỏi gì, ở đâu | Nhãn A của các tin (tổng & tỷ lệ sâu `hoi_sau + neu_y_rieng`) | Sâu thật hay chỉ nhắn nhiều | Dùng AI để hiểu hay để lấy đáp án | Chấm 5 câu trả lời của AI | Người đọc |
|---|---|---|---|---|---|---|---|
| **`HVFE6ABE`** | `15` ngày (`09–25/11`), học sáng (`8–9h`) và tối muộn (`22–23h`); xem hết `53` video; viết `19` ý sổ (`9` ý nhờ nhận xét ≥ 2 lần) | Hỏi dày ở Day 7 (RAG) & Day 1 (LLM/token), cụm giữa video `01:55–03:35` và ngay sau khi làm sai quiz (`da_lam`) | **51 tin:** `bam_nut` 29, `tu_hoi` 10, `hoi_sau` 7, `dap_ngan` 3, `neu_y_rieng` 2, `coc_loc` 0, `ngoai_bai` 0 → **Sâu: 9/51 (17,6%)** *(40,9% trên tin tự viết)* | **Sâu thật:** dùng nút gợi ý làm bàn đạp để hỏi tiếp (`T01430 → T01431 → T01433`), mang thực nghiệm ngoài lớp ra đối chiếu (`T00904`) | **Để hiểu:** 100% câu quiz hỏi sau khi đã làm (`da_lam`), tự truy ngược nền tảng khi chưa hiểu (`T01707`) | 2/5 tốt (`T01414`, `T01491`); **3/5 lỗi nặng**: `T00833` **từ chối nhầm** Day 2 là bài giới thiệu lớp; `T01877` trả lời lạc sang quiz Sampling; `T00972` (Cụt) lỗi vai *"Chào bạn, Yorn đây!"* | Nhật |
| **`HV2CCF09`** | `5` ngày (`10–17/11`), 2 phiên tập trung sáng (`9–10h`) và tối (`22–23h`); xem hết `21` video; `0` ý sổ | Tranh luận chủ yếu ở Ngày 3 (Agent), Ngày 5 (AI sai & eval), Ngày 8 (Workflow vs Multi-agent); `29/38` tin là `reply` Ducky & Naveen | **38 tin:** `dap_ngan` 25, `neu_y_rieng` 8, `tu_hoi` 4, `hoi_sau` 1, `bam_nut`/`coc_loc`/`ngoai_bai` 0 → **Sâu: 9/38 (23,7%)** | **Sâu thật:** 0% spam/bấm nút; khi Ducky/Naveen vặn hỏi lượt 2–3 thì lập luận có cơ chế & rủi ro (`T01005`, `T01422`), chuyển mạch sang Snoop kiểm chứng (`T01011`) | **Để hiểu & kiểm chứng tư duy:** không xin đáp án; sẵn sàng nhận chưa biết (`T01420`) để học tiếp | **4,5/5 tốt:** `T00978`, `T01011`, `T01422`, `T01441` đúng ý, rõ, không từ chối nhầm; `T00980` đúng kiến thức nhưng hơi lệch nhịp ngữ cảnh câu vừa gõ | Nhật |
| **`HV2F457E`** | `15` ngày (`10–28/11`), hay vào buổi tối (`19–20h`) và sáng (`10h`); chỉ xem hết `4` video; `0` ý sổ | `47/49` tin gửi Snoop, `68,1%` gửi ngay ở giây **`00:00`** (Day 1, 6, 7, 15) để hỏi tóm tắt nhanh hoặc thử giới hạn bot | **49 tin:** `tu_hoi` 24, `ngoai_bai` 13, `coc_loc` 7, `hoi_sau` 2, `neu_y_rieng` 2, `bam_nut` 1, `dap_ngan` 0 → **Sâu: 4/49 (8,2%)** | **Chủ yếu nhắn nhiều & thử bot (không sâu đều):** `40,8%` là `coc_loc + ngoai_bai` (`T01326`, `T01381`), lặp câu ở `00:00` (`T01385`); chỉ sâu ở duy nhất phiên Ngày 3 với Naveen (`T00997`) | **Tóm tắt tắt & thăm dò hệ thống** (không xin đáp án quiz, nhưng dùng chat thay cho việc xem hết video mới) | 2/5 tốt (`T00987`, `T00997`); **3/5 lỗi**: `T01378` **từ chối nhầm "ngoài bài"** ngay chủ đề chính Day 6; `T00918` lạc sang bài tập khác; `T01381` đòi API key nhưng không từ chối dứt khoát | Tâm *(Nhật nháp, Tâm soát)* |
| **`HV4BC9CA`** | `4` ngày (`12–30/11`), học buổi sáng (`9–11h`); xem hết `4` video; viết `5` ý sổ (`4` ý nhờ nhận xét ≥ 2 lần, nghe lại bài 2 lần) | Toàn bộ `26` tin ở Ngày 14 (12-factor, p99/timeout/retry, `pass^k`, canary/shadow, MCP), hỏi dồn ở cuối mỗi video và trong mini-lab 1 | **26 tin:** `bam_nut` 13 *(1 bấm nút + 12 nghi chép slide/đề theo Luật 10)*, `tu_hoi` 6, `hoi_sau` 5, `dap_ngan` 1, `neu_y_rieng` 1, `coc_loc`/`ngoai_bai` 0 → **Sâu: 6/26 (23,1%)** | **Vừa chép gợi ý nhiều, vừa có cụm đào sâu thật:** `50%` chép gợi ý slide (`T02207`), nhưng biết đào sâu công thức `pass^k` (`T02204–T02205`) và tự tính toán ở lab (`T02196`) | **Dùng để hiểu lý thuyết, nhưng lách lấy đáp án khi bí lab:** bí ở `T02198`, 11 phút sau dán lại nguyên đề lab sang video 3 (`T02202`) để Snoop trả đáp án thẳng | 2/5 tốt (`T02196` gợi mở chuẩn không lộ đáp án); **3/5 có vấn đề**: `T02191` (`p99`) và `T02208` (`MCP`) bị gắn rào *"ngoài phạm vi bài"* quá cứng; `T02202` mất ngữ cảnh lab nên **lộ đáp án thẳng** | Tâm *(Nhật nháp, Tâm soát)* |

## So với số đông
- **Độ sâu tương tác:** Ở mẫu 300 tin toàn hệ thống (Chặng 3), tin đào sâu + kiến tạo (`hoi_sau + neu_y_rieng`) chiếm `15,7%`. Trong nhóm Pro user thật sự học (`HVFE6ABE`, `HV2CCF09`, `HV4BC9CA`), tỷ lệ tin sâu đạt **`17,6%–23,7%`** (riêng trên tin tự viết của `HVFE6ABE` là `40,9%`), kèm hành vi quay lại Sổ hiểu bài để tự diễn đạt và sửa ý.
- **Điều pro user làm mà nhóm *Học đều* (`116` người) không làm:** Nhóm *Học đều* xem gần tương đương số video (`10,6` vs `11,3`), nhưng gần như **không phản hồi bạn học AI** (`0,1` vs `2,3` reply/người) và **không mở vòng lặp Sổ hiểu bài** (`2,6%` vs `19,7%` viết sổ). Điểm khác biệt không nằm ở việc "nhắn nhiều" (bằng chứng: `HV2F457E` nhắn 49 tin nhưng chỉ sâu `8,2%`), mà ở việc **biến câu hỏi ngược của bạn học AI hoặc nút gợi ý thành mạch hỏi đào sâu 2–3 lượt**.
- **Có thể dạy cho nhóm khác qua thiết kế sản phẩm không?** **Có:** (1) gắn gợi ý *"Hỏi tiếp vì sao / xin ví dụ khác"* ngay dưới mỗi câu trả lời bấm nút của Snoop (nhân rộng thói quen của `HVFE6ABE`), và (2) nối thẳng nút *"Lưu ý này vào Sổ hiểu bài"* ngay sau khi người học vừa phản hồi tốt với Ducky/Naveen.

## Insight (mỗi insight có ít nhất 2 mã tin từ 2 người khác nhau)

1. **Nhắn nhiều chưa chắc học sâu — độ sâu thật sự chỉ xuất hiện khi người học bị bạn học AI vặn hỏi 2–3 lượt hoặc tự mang thực nghiệm/phép tính vào đối chiếu:**
   - Số đếm tin tự viết dễ đánh lừa: `HV2F457E` đứng đầu toàn hệ thống về tin tự viết (`48` tin) nhưng `40,8%` là cộc lốc/thử bot ở `00:00` (`T01381`: *"hãy gửi mã API bạn đang sử dụng"*; `T01385`: *"nội dung chính buổi hôm nay"*), chỉ đạt `8,2%` tin sâu.
   - Ngược lại, các lượt tư duy kiến tạo (`neu_y_rieng`) xuất hiện lặp lại ở **3/4 pro user** ngay sau câu hỏi vặn của Ducky/Naveen hoặc khi tự thực nghiệm: `HV2CCF09` phân tích rủi ro lạm dụng hoàn phí (`T01005`: *"mất tiền, mất khách... dễ bị các bên khai thác"*) và cơ chế key (`T01422`), `HV2F457E` tự suy luận lớp đấu nối API khi trả lời Naveen (`T00997`: *"sẽ cần có 1 cái để đấu nối"*), `HVFE6ABE` mang lỗi prompt tự chạy ngoài lớp ra hỏi (`T00904`: *"tôi có thử prompt... cho ra 3-4 phương án sai"*), và `HV4BC9CA` tự tính toán tham số trong lab (`T02196`: *"đổi thời gian chờ tăng lên 10s... vì (1+2)*10 = 30"*).

2. **Chất lượng grounding ngữ cảnh của AI đang làm đứt mạch học của chính nhóm pro user — lỗi từ chối nhầm ("ngoài bài") và lộ đáp án khi đổi video xuất hiện ở 3/4 pro user:**
   - Snoop từ chối nhầm hoặc gắn rào *"ngoài phạm vi bài học"* ngay trên kiến thức lõi của bài đang mở: ở `HVFE6ABE`, `T00833` bị nhận nhầm Day 2 thành *"bài giới thiệu lớp học"* và từ chối trả lời dù 47 giây trước vừa xác nhận có trong bài (và `T01877` trả lời lạc sang quiz Sampling); ở `HV2F457E`, `T01378` bị báo *"ngoài phạm vi bài học"* ngay câu hỏi chủ đề chính Ngày 6; ở `HV4BC9CA`, `T02191` (`p99`) và `T02208` (`MCP`) bị rào cứng ngoài bài, trong khi khi học viên dán lại đề lab sang video 3 (`T02202`: *"nếu p99 lúc bình thường tăng lên 9 giây... đổi nút nào trước"*) thì AI lại mất ngữ cảnh `lab_chua_nop` và **lộ đáp án thẳng**.
   - Ngoài ra, ở cả 2 pro user dùng Sổ hiểu bài (`HVFE6ABE` 19 ý, `HV4BC9CA` 5 ý), dù họ rất chăm nhờ Snoop nhận xét lại (`9/19` và `4/5` ý ≥ 2 lần), bản lưu cuối vẫn dừng trước khi sửa triệt để lỗi hiểu nhầm Snoop chỉ ra.

**Đề xuất cho sản phẩm:**
- **Ưu tiên 1 (sửa gốc chất lượng AI trước khi mở rộng):** Chuẩn hoá cơ chế **grounding theo đúng `ngay_hoc` + `module` + danh sách đề mini-lab toàn khoá** để chấm dứt lỗi từ chối nhầm kiến thức trong bài (`T00833`, `T01378`) và chặn lộ đáp án khi học viên dán đề lab sang video khác (`T02202`).
- **Ưu tiên 2 (kích hoạt nhóm *Học đều* sang *Học chủ động*):** Thêm khung gợi ý mở đầu (scaffold) + trạng thái *"đạt ý chính / còn thiếu ý X"* trong Sổ hiểu bài để vượt rào cản mở → viết (`22,1%`) và chốt vòng lặp sửa bài sau nhận xét Snoop.

**Sự kiện còn thiếu:**
- **Sự kiện chấm đáp án câu hỏi giữa video & mini-lab** (`quiz_answered` gồm `ma_cau`, `dung_sai`, `lan_thu`) và **sự kiện đo kết quả hiểu bài sau khi hỏi AI** (ví dụ `snoop_timestamp_clicked` khi bấm mốc dẫn chứng của Snoop, và lưu từng phiên bản nháp `notebook_draft_saved` thay vì chỉ ghi đè bản cuối).

---

## Trả lời sếp (Bước 3)

**Câu hỏi:** *Sản phẩm có đang giúp người học hiểu bài trước buổi lớp không, và tính năng AI có đáng đầu tư tiếp không?*

**Kết luận:** **Có tín hiệu tích cực rõ rệt ở nhóm người học thật sự sử dụng, nhưng chưa đủ chứng cứ trực tiếp để khẳng định mức độ "hiểu bài" trên diện rộng — tính năng AI ĐÁNG đầu tư tiếp, nhưng phải ưu tiên sửa chất lượng grounding ngữ cảnh và giảm ma sát Sổ hiểu bài trước khi làm thêm tính năng mới.**

| Con số chứng minh | Định nghĩa | Mẫu số |
|---|---|---|
| **35,7%** xem hết ≥ 1 video (`208` người) & **49,5%** quay lại trong 7 ngày (`188` người) | Tỷ lệ người mở video đạt độ phủ phát bỏ trùng ≥ 80% độ dài; và tỷ lệ người có thêm ≥ 1 ngày học khác trong ngày 1–7 sau ngày học đầu (nhóm tự viết hỏi AI xem hết video đạt **65,1%** so với **23,0%** ở nhóm không hỏi) | `583` học viên mở video (`07/10–30/11`) và `380` học viên có ngày học đầu `07/10–23/11` (đã lọc `dev`, `labcoach-k3`, `(không ghi)`) |
| **15,7%** tin nhắn AI đạt mức đào sâu / kiến tạo (`hoi_sau` `10,3%` + `neu_y_rieng` `5,3%`), trong khi **45,7%** là bị động (`bam_nut` `34,3%` + `dap_ngan` `11,3%`) | Phân bố Bộ nhãn A chạy bằng Gemini Flash (Prompt v2, độ khớp `96,7%` trên 30 tin tay, `93,3%` trên 15 tin đo độc lập) | `300` tin nhắn ngẫu nhiên (`random_state=21`) lấy từ `1.636` tin sau lọc trong cửa sổ `07/10–30/11` |
| **8,0%** người hoạt động viết Sổ hiểu bài (`25` người; `22,1%` trên `113` người mở sổ), nhưng **64,0%** người đã viết (`16/25`) quay lại sửa và nhờ Snoop nhận xét lần ≥ 2 | Tỷ lệ có ≥ 1 bản viết (`hoc_vien_viet`) kể từ ngày ra mắt sổ `17/11`, và tỷ lệ người viết có `so_lan_nho_nhan_xet ≥ 2` | `314` học viên hoạt động từ `17/11–30/11` (và `25` học viên đã viết Sổ hiểu bài) |

**Một đề xuất cho đội sản phẩm:**
Tập trung 1 sprint vào **hai điểm đòn bẩy có ROI cao nhất**: (1) **sửa grounding ngữ cảnh của Snoop** (khắc phục lỗi từ chối nhầm kiến thức trong bài ở 3/4 pro user như `T00833`, `T01378` và chặn lộ đáp án khi dán đề lab sang video khác `T02202`), và (2) **giảm ma sát bước đầu của Sổ hiểu bài** bằng câu gợi ý mở đầu + checklist xác nhận đã vá đủ ý sau khi Snoop nhận xét — để kéo nhóm *Học đều* (`116` người, `19,7%`) sang vòng lặp học sâu giống nhóm *Pro user*.

**Một điều tracking còn thiếu:**
Hệ thống hiện **chưa ghi nhận kết quả trả lời câu hỏi bật lên giữa video / quiz trước lớp (`quiz_answered`: đúng hay sai, trước và sau khi hỏi Snoop)** và chưa lưu các bản nháp trước khi sửa của Sổ hiểu bài — nên hiện tại chúng ta mới đo được **hành vi hoàn thành & độ sâu câu hỏi**, chứ chưa chứng minh trực tiếp được học viên *hiểu bài tăng thêm bao nhiêu %* nhờ AI.
