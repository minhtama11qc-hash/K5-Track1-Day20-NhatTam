# Bộ nhãn B · Người học cần gì khi nhắn AI

**Cách lấy 50 tin:** Chạy `python work/3-labeling/lay_mau.py` — lọc bỏ 3 nhóm tài khoản không phải người học (`dev`, `labcoach-k3`, `(không ghi)`) trong cửa sổ `07/10–30/11/2026` (nguồn `1.636` tin), loại trừ 30 tin của phiếu gắn tay, rồi lấy ngẫu nhiên `50` tin với `random_state=20` (mã tin lưu trong [mau.csv](mau.csv), nhóm `bo_nhan_B_50`).

| Nhãn | Định nghĩa (1 câu) | Ví dụ 1 (mã tin) | Ví dụ 2 (mã tin) | Dễ nhầm với nhãn nào, phân biệt thế nào |
|---|---|---|---|---|
| `giai_thich_khai_niem` | Người học cần giải thích định nghĩa, cơ chế hoạt động, ví dụ hoặc so sánh một khái niệm trong bài (kể cả qua nút gợi ý trên slide hoặc nói "chưa hiểu"). | `T01694` | `T01534` | Dễ nhầm với `kiem_chung_hieu_bai`: `giai_thich_khai_niem` là hỏi mở để AI giảng từ đầu ("X là gì?", "khác nhau thế nào?"), còn `kiem_chung_hieu_bai` là người học tự đưa ra giả thuyết/ẩn dụ hoặc hỏi cách chọn thông số áp dụng thực tế. |
| `kiem_chung_hieu_bai` | Người học tự diễn đạt lại cách hiểu/ẩn dụ của mình để AI xác nhận, hoặc hỏi cách áp dụng thực tế ("khi nào dùng?", "chỉnh bao nhiêu thì tối ưu?"). | `T01681` | `T01536` | Dễ nhầm với `giai_thich_khai_niem` và `thao_luan_ban_hoc_ai`: chỉ chọn `kiem_chung_hieu_bai` khi người học **chủ động đặt câu hỏi kiểm chứng/áp dụng** với Snoop (không phải đang trả lời câu hỏi ngược của bạn học AI). |
| `thao_luan_ban_hoc_ai` | Người học trả lời, bổ sung ý hoặc tranh luận tình huống theo câu hỏi gợi mở của bạn học AI (Ducky, Naveen, Cụt, Dino). | `T01005` | `T01277` | Dễ nhầm với `kiem_chung_hieu_bai`: `thao_luan_ban_hoc_ai` gắn cho lượt `reply` trực tiếp vào câu hỏi thảo luận của bạn học AI (cột `loi_ai_dang_duoc_tra_loi` có câu hỏi từ Ducky/Naveen/Cụt/Dino). |
| `tom_tat_bai` | Người học nhờ AI tóm gọn hoặc tổng hợp các ý chính của video/bài học để nắm nhanh tổng quan. | `T00971` | `T01777` | Dễ nhầm với `giai_thich_khai_niem`: `tom_tat_bai` yêu cầu gom toàn bộ bài/phần thành ý chính ngắn gọn, không hỏi chi tiết một khái niệm đơn lẻ. |
| `ho_tro_lam_bai` | Người học cần hỗ trợ trực tiếp cho câu hỏi trắc nghiệm, quiz hoặc mini lab (gửi đáp án, hỏi vì sao sai, chưa hiểu đề bài, hoặc xin đáp án). | `T01978` | `T00894` | Dễ nhầm với `dieu_huong_khoa_hoc`: hỏi vì sao chọn sai hay chưa hiểu đề là `ho_tro_lam_bai`; hỏi "đoạn nào trong video giảng ý này, mốc giây mấy" là `dieu_huong_khoa_hoc`. |
| `dieu_huong_khoa_hoc` | Người học cần tìm đúng ngày học, bài giảng hoặc mốc thời gian trong video chứa nội dung mình cần xem lại. | `T02104` | `T01960` | Dễ nhầm với `ho_tro_lam_bai`: nếu mục tiêu chính của câu là hỏi **vị trí bài / mốc giây** thay vì hỏi giải thích đáp án thì chọn `dieu_huong_khoa_hoc`. |
| `ngoai_hoc_tap_khac` | Tin nhắn không nhằm mục đích học bài (chuyện riêng, tranh cãi luật từ chối, thử phá/dò hệ thống, nhầm agent hoặc chào hỏi vô nghĩa). | `T00704` | `T01155` | Dễ nhầm với `ho_tro_lam_bai` khi học viên thử prompt injection ngay trong lúc làm bài: nếu câu nhằm **bẻ luật / dò system prompt / nói chuyện phiếm** thì luôn chọn `ngoai_hoc_tap_khac`. |

**Nhãn "khác" (`ngoai_hoc_tap_khac`) chiếm bao nhiêu % trong 50 tin:** `2 / 50 = 4,0%` (đạt yêu cầu `< 10%`).

**Ý nghĩa hành động cho đội sản phẩm:**
- `giai_thich_khai_niem` (~54%) & `tom_tat_bai` (~6%): tối ưu trực tiếp nội dung slide/video ở các khái niệm bị hỏi lặp nhiều nhất và bổ sung khung tóm tắt nhanh dẫn sang Sổ hiểu bài.
- `kiem_chung_hieu_bai` (~16%) & `thao_luan_ban_hoc_ai` (~10%): đây là nhóm tương tác tạo giá trị học sâu — gợi ý lưu ý hay vào Sổ hiểu bài.
- `ho_tro_lam_bai` (~6%) & `dieu_huong_khoa_hoc` (~4%): rà lại các câu quiz hay bị hỏi "chưa hiểu đề" và nổi bật nút nhảy mốc thời gian (timestamp) trong câu trả lời của Snoop.
