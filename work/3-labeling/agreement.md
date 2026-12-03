# Độ khớp (Chặng 3)

| So sánh | Khớp / 30 | % | 15 tin đầu (sửa prompt) | 15 tin sau (đo độc lập) |
|---|---|---|---|---|
| Người 1 (Tâm) với người 2 (Nhật) trước khi chốt | 16 / 30 | 53,3% (kappa 0,43) | — | — |
| Model (Prompt v1 — Gemini Flash) với nhãn chốt | 27 / 30 | 90,0% (kappa 0,88) | 14 / 15 (93,3%, kappa 0,92) | 13 / 15 (86,7%, kappa 0,82) |
| Model (Prompt v2 — Gemini Flash) với nhãn chốt | **29 / 30** | **96,7% (kappa 0,96)** | 15 / 15 (100,0%, kappa 1,00) | **14 / 15 (93,3%, kappa 0,91)** |

> **Nhận xét độ khớp:** Model khớp với nhãn chốt (`90,0%` ở v1 và `96,7%` ở v2) cao hơn nhiều so với mức hai người khớp nhau trước khi chốt (`53,3%`). Lý do là ở vòng gắn tay đầu tiên, hai người hiểu khác nhau ở ranh giới giữa `hoi_sau` vs `tu_hoi` và `ngoai_bai` vs `coc_loc`; sau khi ngồi chốt theo đúng 11 luật phân xử và đưa rõ luật vào Prompt v2, độ khớp trên **15 tin đo độc lập** vẫn tăng từ `86,7%` lên `93,3%`.

## Bảng nhầm lẫn (Prompt v1): hàng là nhãn chốt, cột là nhãn model

| | coc_loc | ngoai_bai | bam_nut | dap_ngan | tu_hoi | hoi_sau | neu_y_rieng |
|---|---|---|---|---|---|---|---|
| **coc_loc** | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| **ngoai_bai** | 0 | 3 | 0 | 0 | 2 | 0 | 0 |
| **bam_nut** | 0 | 0 | 5 | 0 | 0 | 0 | 0 |
| **dap_ngan** | 0 | 0 | 0 | 3 | 0 | 0 | 0 |
| **tu_hoi** | 0 | 0 | 0 | 0 | 7 | 1 | 0 |
| **hoi_sau** | 0 | 0 | 0 | 0 | 0 | 6 | 0 |
| **neu_y_rieng** | 0 | 0 | 0 | 0 | 0 | 0 | 2 |

*(Ở **Prompt v2**, hai lỗi `T00288` và `T00421` đều được sửa đúng; chỉ còn duy nhất 1 ô lệch là `ngoai_bai → tu_hoi` tại `T02188`).*

## Ba tin model gắn sai (ở Prompt v1)

| Mã tin | Nhãn chốt | Model gắn (v1) | Vì sao sai (định nghĩa mơ hồ, thiếu ngữ cảnh, bị câu trong tin lái…) |
|---|---|---|---|
| `T00288` | `tu_hoi` | `hoi_sau` | **Thiếu luật phân xử lặp câu cũ trong Prompt v1:** Tin này lặp lại gần y nguyên tin trước nhưng thêm từ nối *"thế..."*. Prompt v1 chưa ghi rõ *"hỏi lặp lại gần y câu cũ vẫn là `tu_hoi`"* nên model bị từ nối đánh lừa. Sau khi bổ sung luật ở v2, model đã gắn đúng `tu_hoi`. |
| `T00421` | `ngoai_bai` | `tu_hoi` | **Định nghĩa ranh giới câu hỏi ngoài bài còn rộng ở v1:** Người học hỏi về sĩ số lớp chứ không hỏi kiến thức bài giảng. Prompt v1 ghi `tu_hoi` gồm cả câu hỏi *"về lớp học"* nên model gắn `tu_hoi`; khi v2 làm rõ `ngoai_bai` là không nhằm học kiến thức bài, model đã sửa đúng thành `ngoai_bai`. |
| `T02188` | `ngoai_bai` | `tu_hoi` | **Vùng xám giữa Luật 9 và nhãn chốt (còn lệch ở cả v2):** Người học hỏi về một sự cố kỹ thuật thực tế của Anthropic (kiến thức AI ngoài slide). Theo nhãn chốt nhóm coi là ngoài phạm vi bài học (`ngoai_bai`), nhưng theo Luật 9 bộ nhãn A (*"câu hỏi để học, kể cả kiến thức ngoài bài, là `tu_hoi`"*), model gắn `tu_hoi` thực ra có lý — cho thấy ranh giới `ngoai_bai` vs `tu_hoi` cần quy ước chặt hơn nếu áp dụng quy mô lớn. |

## Phân bố nhãn trên mẫu 300 tin (Prompt v2 · Gemini Flash)

Nguồn: `300` tin ngẫu nhiên (`random_state=21`) từ `1.636` tin sau lọc (`07/10–30/11/2026`), kiểm tra bằng `python work/3-labeling/do_khop.py kiem` (`300` tin, `0` trùng, `0` thiếu, `0` thừa).

### Bộ nhãn A — Mức chủ động & độ sâu

| Mức | Nhãn | Số tin | Tỷ lệ (%) |
|---|---|---:|---:|
| 1 · Bị động | `bam_nut` | 103 | 34,3% |
| 2 · Chủ động | `tu_hoi` | 89 | 29,7% |
| 1 · Bị động | `dap_ngan` | 34 | 11,3% |
| 3 · Đào sâu | `hoi_sau` | 31 | 10,3% |
| 4 · Kiến tạo | `neu_y_rieng` | 16 | 5,3% |
| 0 · Không về bài | `ngoai_bai` | 14 | 4,7% |
| 0 · Không về bài | `coc_loc` | 13 | 4,3% |
| **Tổng** | | **300** | **100,0%** |

- **Đọc nhanh Bộ A:** Hơn một nửa lượng tin chat (`54,7%` = `45,7%` bị động + `9,0%` không về bài) chưa đạt mức chủ động học. Chỉ **`15,7%`** (`31` tin `hoi_sau` + `16` tin `neu_y_rieng`) thực sự đạt mức đào sâu / kiến tạo.
- **Quyết định cho thẻ "Dùng trợ giảng AI" trên Dashboard:** Không tính `bam_nut` (`34,3%`) và `coc_loc` (`4,3%`) là chủ động dùng AI. Trên dashboard giữ rõ cả 2 số: `29,8%` người hoạt động có tin tự viết (`175/588`) so với `34,9%` nếu gộp cả bấm nút (`205/588`).
- **Kiểm lại Giả thuyết 1 (Chặng 2):** Mặc dù nhóm tự viết tin hỏi AI có tỷ lệ xem hết video cao hơn (`65,1%` vs `23,0%`), phân bố nhãn A cho thấy phần lớn tương tác AI vẫn dừng ở mức bị động (`45,7%`) hoặc hỏi đơn lẻ (`29,7%`); chỉ `15,7%` thật sự đào sâu/kiến tạo → cần đào sâu 4 pro user ở Chặng 4 để xem ai mới thực sự học sâu.

### Bộ nhãn B — Nhu cầu người học khi nhắn AI

| Nhãn | Số tin | Tỷ lệ (%) |
|---|---:|---:|
| `giai_thich_khai_niem` | 158 | 52,7% |
| `ho_tro_lam_bai` | 37 | 12,3% |
| `thao_luan_ban_hoc_ai` | 36 | 12,0% |
| `kiem_chung_hieu_bai` | 29 | 9,7% |
| `ngoai_hoc_tap_khac` | 27 | 9,0% |
| `tom_tat_bai` | 8 | 2,7% |
| `dieu_huong_khoa_hoc` | 5 | 1,7% |
| **Tổng** | **300** | **100,0%** |

- **Đọc nhanh Bộ B:** Hơn một nửa nhu cầu (`52,7%`) là nhờ AI giải thích lại khái niệm trong bài (trong đó phần lớn kích hoạt từ nút gợi ý slide). Hai nhóm nhu cầu thể hiện tư duy sâu (`thao_luan_ban_hoc_ai` `12,0%` + `kiem_chung_hieu_bai` `9,7%`) chiếm `21,7%`. Nhãn `ngoai_hoc_tap_khac` chiếm `9,0%` (đạt yêu cầu `< 10%`).
