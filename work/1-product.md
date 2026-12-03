# Chặng 1 · Hiểu sản phẩm

## Bản đồ dấu vết (Bước 1)

| Bước bạn làm | File và sự kiện | Cột quan trọng | Dấu vết này nói được gì, không nói được gì |
|---|---|---|---|
| 1. Đăng nhập và vào màn hình Lớp học AI | `02_app_sessions.csv`: `logged_in`, `session_started`, `view_opened` (`man_hinh = classroom`) | `ma_hv`, thời gian, `thiet_bi`, `man_hinh` | **Nói được:** học viên vào app lúc nào, dùng máy tính hay điện thoại, mở màn hình nào.<br>**Không nói được:** có thật sự bắt đầu học hay chỉ mở tab để đó. |
| 2. Xem video bài giảng ≥ 3 phút (dừng, tua, chuyển tab) | `04_video_events.csv`: `video_opened`, `video_segments_flushed`, `video_seeked`, `video_ended` (nối `03_videos.csv` theo `video`) | `mo_tu_giay`, `cac_doan_da_xem`, `ly_do_ghi`, `so_lan_dung`, `so_lan_chuyen_tab`, `toc_do_phat` | **Nói được:** các đoạn trình phát đã chạy, tốc độ phát, số lần dừng và chuyển tab.<br>**Có thể nói sai:** có `video_ended` chưa chắc đã xem hết bài (có thể tua thẳng tới giây cuối hoặc mở chạy nền rồi làm việc khác). |
| 3. Trả lời câu hỏi bật lên giữa video | **Không có sự kiện riêng ghi nhận đáp án hoặc đúng/sai.** Chỉ có dấu vết gián tiếp ở `04_video_events.csv` (`video_seeked`) hoặc `05_tutor_chat.csv` nếu bấm hỏi sau khi chọn sai | `tua_qua_cau_hoi` (file 04); `dang_lam_bai`, `cau_hoc_vien_viet` (file 05) | **Nói được:** chỉ biết khi học viên tua bỏ qua câu hỏi (`tua_qua_cau_hoi = 1`) hoặc hỏi AI lúc đang làm bài.<br>**Không nói được:** học viên có trả lời câu hỏi không, chọn đáp án nào, đúng hay sai. |
| 4. Hỏi trợ giảng Snoop một câu thắc mắc | `05_tutor_chat.csv`: `kenh = video_question`, `kieu = question` | `ma_tin`, `ngay_hoc`, `vi_tri_trong_video_giay`, `cau_hoc_vien_viet`, `cau_ai_tra_loi`, `do_tre_ms` | **Nói được:** học viên hỏi gì, ở giây thứ mấy của bài, Snoop trả lời thế nào và mất bao lâu.<br>**Không nói được:** học viên có đọc kỹ câu trả lời và thật sự hiểu bài sau đó không; cũng không ghi các câu gõ nháp rồi xoá. |
| 5. Bạn học AI (Ducky, Naveen, Cụt, Dino) lên tiếng và trả lời lại | `06_ai_classmate_messages.csv` (lời AI hiện ra); `05_tutor_chat.csv`: `kenh = video_discussion_reply`, `kieu = reply` hoặc `mention` | `agent`, `loi_ai_ma`, `vi_tri_trong_video_giay` (file 06); `dang_tra_loi_loi_ai_ma`, `loi_ai_dang_duoc_tra_loi`, `cau_hoc_vien_viet` (file 05) | **Nói được:** bạn học AI nào hiện ra ở mốc nào và học viên có phản hồi lại hay không.<br>**Có thể nói sai:** file 06 chỉ báo lời AI *đã hiện* chứ không chắc học viên đọc; `reply` ngắn ("ok", "đúng rồi") không đồng nghĩa với hiểu sâu. |
| 6. Bấm nút hỏi AI tự điền (nút *"Vì sao mình chọn sai câu này?"* hoặc bôi đen gợi ý trên bài dạng slide) | `05_tutor_chat.csv` (mẫu câu app tự điền `"giải thích giúp mình đoạn này trong bài giảng: ..."` hoặc `"Vì sao mình chọn sai câu này?"`) | `cau_hoc_vien_viet`, `kieu`, `kenh` | **Có thể nói sai:** log không có cột cờ tách riêng tin bấm nút với tin tự gõ; nếu đếm thẳng số dòng file 05 sẽ tính nhầm thao tác bấm nút bị động thành câu hỏi chủ động. *(Lưu ý: bài mình vừa thử là dạng video nên đối chiếu thêm từ mô tả app và từ điển data).* |
| 7. Bấm nút mốc thời gian Snoop dẫn chứng trong câu trả lời (`▷ Phần 2 · 02:40`) để xem lại đoạn giảng | **Không có sự kiện riêng trong bản data 30/11** (nếu người học bấm, nhiều nhất chỉ thấy gián tiếp qua `video_seeked` ở `04_video_events.csv`) | `tua_tu_giay`, `tua_den_giay` (file 04, gián tiếp) | **Phát hiện app có nhưng data chưa ghi:** trên app hiện tại Snoop có gắn nút nhảy tới mốc video, nhưng log không tách riêng thao tác bấm dẫn chứng này — nên không đo trực tiếp được câu trả lời của Snoop có kéo học viên quay lại xem đúng đoạn bị hổng hay không. |
| 8. Mở Sổ hiểu bài, viết ý chính và nhờ Snoop nhận xét | `08_notebook_events.csv`: `so_hieu_bai_opened`, `so_hieu_bai_reviewed`, `so_hieu_bai_closed`; `07_notebook_entries.csv` (`che_do = viet`) | `module`, `y_chinh`, `hoc_vien_viet`, `snoop_nhan_xet`, `so_lan_nho_nhan_xet` (file 07); `so_giay`, `lan_nho_nhan_xet` (file 08) | **Nói được:** mở sổ bao lâu, nội dung bản viết cuối cùng, số lần nhờ Snoop nhận xét.<br>**Không nói được:** các bản nháp trước khi sửa (file 07 chỉ lưu bản cuối), và các tính năng mới sau bản xuất 30/11 (ghi chú tự do, chuỗi ngày học...). |

**Câu hỏi Snoop và câu trả lời** (ảnh chụp): ![](./img/snoop-1.png)

Câu trả lời đó có giúp bạn hiểu không, vì sao: Có, câu trả lời của Snoop giúp mình hiểu rõ hơn vì nó trả lời thẳng đúng chỗ mình đang thắc mắc (giải thích rõ cạn token thì câu sẽ bị cắt ngang giữa chừng, khác với việc model tự sinh token báo hết câu), đồng thời trích dẫn đúng mốc thời gian trong bài giảng (Phần 2, mốc 02:40–02:48) để mình bấm xem lại ngay.

## Core Action Card (Bước 2)

**Core job của người học:**

| | Core action (ai · làm gì · với cái gì · thế nào là xong) | Core value event | Vì sao không phải chỉ là thao tác |
|---|---|---|---|
| Cả Preclass | | | |
| Xem video | | | |
| Trợ giảng AI | | | |
| Sổ hiểu bài | | | |

## Kết luận nhịp (Bước 3)

> Với người học Preclass, core action … thường xảy ra …, vì …. Vì vậy nhịp đo hợp là …, không phải ….

**Quan sát từ `02_app_sessions.csv`:**
