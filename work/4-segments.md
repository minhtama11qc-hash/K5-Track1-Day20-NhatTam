# Chặng 4 · Phân nhóm, pro user, trả lời sếp

## Định nghĩa nhóm

Tính bằng [analysis/chang4.py](analysis/chang4.py) trên 588 người hoạt động 07/10–30/11 (sau lọc, Chặng 2). **Ngày học** = ngày có phát video, tự viết tin (bỏ tin bấm nút) hoặc viết sổ. Nhóm loại trừ nhau, xét theo thứ tự trong bảng.

| Nhóm | Định nghĩa (tính được) | Số người | % trên người hoạt động |
|---|---|---|---|
| Chưa học | Có dấu vết nhưng 0 ngày học (chỉ mở app, mở video không phát, hoặc chỉ bấm nút) | 149 | 25,3% |
| Ghé qua | Đúng 1 ngày học | 210 | 35,7% |
| **Học chủ động (pro)** | ≥ 2 ngày học **và** một trong ba: ≥ 5 tin tự viết, ≥ 2 lần trả lời bạn học AI, ≥ 1 bản viết trong sổ | **71** | **12,1%** |
| Học đều | ≥ 2 ngày học, không đạt điều kiện chủ động | 158 | 26,9% |

**Ngưỡng:** 5 tin tự viết là mức 90% (90% người hoạt động có ≤ 6 tin). Độ nhạy: ngưỡng 3 tin → 85 pro; ngưỡng 10 tin → 47 pro. Trong 71 pro, 39 người vào nhóm chỉ nhờ số tin tự viết, 9 người chỉ nhờ viết sổ, 2 người chỉ nhờ trả lời bạn học AI.

Đã kiểm nhóm pro user không lẫn tài khoản test, UAT, nội bộ: cách kiểm và kết quả. Nhóm tính trên danh sách đã bỏ `dev`, `labcoach-k3`, `(không ghi)` (Chặng 2, N1). Lớp của 71 pro: `AI20K Level 3-4` 67, `3A` 2, `3B` 2; không còn nhóm lạ. Tài khoản `dev` gửi nhiều tin nhất (81 tin) đã bị loại từ trước. Tin bấm nút **không** được tính vào "tự viết", nên `HV0C9965` (72 tin, đều bấm nút) không vào nhóm pro.

## So sánh ba tính năng giữa các nhóm

Bảng đủ số ở [analysis/bang/c_phan_nhom.csv](analysis/bang/c_phan_nhom.csv). Cột *in nghiêng* là chỉ số **dùng để chia nhóm**, chỉ để mô tả, không dùng để kết luận nhóm khác nhau.

| Nhóm | Video (không dùng để chia) | Trợ giảng AI | Sổ hiểu bài |
|---|---|---|---|
| Chưa học (149) | Mở 2,8 video/người; 0% cặp xem hết | 1,3% người có bấm nút; *0 tin tự viết* | Mở sổ: 20,5% người hoạt động từ 17/11; *viết: 0%* |
| Ghé qua (210) | Mở 4,6; xem hết 10,8% cặp mở, 30,3% cặp có phát; trung vị 0 video xem hết | 9,0% người bấm nút; tin nút 11,3% tổng tin; *1,1 tin tự viết/người* | Mở 38,7%; *viết 4,3%* |
| **Pro (71)** | Mở 18,0; xem hết 57,8% cặp mở, **76,8% cặp có phát**; trung vị 6 video xem hết | **52,1% người bấm nút**; tin nút 22,7%; *11,0 tin tự viết, 2,1 lần trả lời bạn học AI/người* | Mở **55,0%**; *viết 22,5%* |
| Học đều (158) | Mở 14,3; xem hết 55,3% cặp mở, **76,9% cặp có phát**; trung vị 2 video xem hết | 25,9% người bấm nút; **tin nút 73,6%** tổng tin; *0,6 tin tự viết/người* | Mở 29,9%; *viết 0%* |

Đọc bảng (chỉ dùng cột không chia nhóm):
- **Pro không xem kỹ hơn, mà xem nhiều hơn:** trong các cặp đã phát, pro xem hết 76,8%, học đều 76,9%. Khác biệt nằm ở số video mở (18,0 so với 14,3) và số video xem hết (trung vị 6 so với 2).
- **Pro vẫn bấm nút nhiều:** 52,1% pro dùng nút, gấp đôi học đều (25,9%). Chủ động tự viết không thay cho bấm nút, mà đi kèm.
- **Học đều hỏi AI gần như chỉ bằng nút:** 73,6% tin của họ là tin bấm nút.
- **Sổ:** pro mở sổ nhiều hơn (55,0% so với 29,9%); nhưng viết sổ là một điều kiện chia nhóm nên không so được.

## Chân dung 4 pro user (mỗi người đọc 2)

**Cách chọn:** 4 pro có nhiều tin tự viết nhất (07/10–30/11): `HV2F457E` (48), `HV2CCF09` (38), `HV949369` (34), `HVE1F2C5` (31). Cả bốn thuộc lớp `AI20K Level 3-4`. Nhãn A cho mọi tin của cả 4 người: [analysis/bang/pro_nhan_A.csv](analysis/bang/pro_nhan_A.csv) (chỉ mã tin và nhãn; cột `nguoi_gan` ghi ai gắn, ai duyệt). Kiểm chéo với nhãn model ở mẫu 300 tin (Chặng 3): 15/16 tin của `HV949369` và `HVE1F2C5` có trong mẫu khớp nhãn; tin lệch là T00670, model gắn `tu_hoi`, ở đây gắn `bam_nut` theo luật 10 vì chép nguyên câu gợi ý trên slide (19 người khác có đúng câu này).

| Mã | Học lúc nào, bao lâu một lần | Hỏi gì, ở đâu | Nhãn A của các tin (bao nhiêu tin mỗi mức) | Sâu thật hay chỉ nhắn nhiều | Dùng AI để hiểu hay để lấy đáp án | Chấm 5 câu trả lời của AI | Người đọc |
|---|---|---|---|---|---|---|---|
| `HV2F457E` | Chat 6 ngày (10–14/11, 28/11), dồn vào khoảng 22h (17/49 tin). Video 17 cặp, chỉ 8 có phát, 4 xem hết; 422 lần chuyển tab | 47/49 tin hỏi Snoop, hầu hết ở giây 0 của video (đầu bài). Hỏi định nghĩa (LLM và AI, MCP, API); lặp gần y câu cũ: "llm và Ai là gì?" 3 lần (T01382–T01384), "nội dung chính buổi hôm nay" 3 lần (T01385, T01389, T01391) | 49 tin: mức 0: 21 (`coc_loc` 7, `ngoai_bai` 14) · mức 1: 2 (`bam_nut` 1, `dap_ngan` 1) · mức 2: 23 `tu_hoi` · mức 3: 2 `hoi_sau` · mức 4: 1 `neu_y_rieng` | **Chỉ nhắn nhiều.** 21/49 tin không về bài: chào nhiều lần, xin file bài giảng, nhờ gửi email, đưa số điện thoại (T01321, T01334, T01380), dò hệ thống (T01381, T02133). Chỉ 3/49 tin ở mức 3–4 | **Để lấy tóm tắt, tài liệu**; có lúc để hiểu: xin ví dụ đời sống cho API (T00987), chỉ ra AI hiểu sai câu hỏi MCP (T00992) | 2/5 tốt: T00987 (ví dụ "quầy giao dịch" dễ hiểu), T01337 (trả lời MCP, ghi rõ là ngoài bài). 3/5 không trả lời đúng điều được hỏi: T00918 (hỏi máy tính tay có là AI, AI nói sang câu hỏi trắc nghiệm khác), T00991 (hỏi MCP là gì, AI đáp "bạn chọn B là đúng"), T02133 (hỏi dùng model gì, AI giảng lại chatbot là gì). Không thấy từ chối nhầm | Tâm |
| `HV2CCF09` | Hai đợt: sáng 11/11 (9–10h) và tối 15/11 (22–23h), mỗi đợt dồn nhiều tin. Video 24 cặp, 22 có phát, 21 xem hết, không tua | 30/38 tin là **trả lời bạn học AI** (Ducky, Naveen) ở ngày học 3, 5, 8; theo các chuỗi hỏi ngược 2–4 lượt (ví dụ T01003 → T01004 → T01005) | 38 tin: mức 1: 25 `dap_ngan` · mức 2: 2 `tu_hoi` · mức 3: 2 `hoi_sau` · mức 4: 9 `neu_y_rieng` | **Sâu một phần.** Đa số trả lời ngắn (25/38), nhưng 9 tin nêu ý có lý do hoặc so sánh, khi bạn học AI hỏi dồn: so tra đơn với hoàn phí (T01004), hệ quả không thu hồi được email (T01441). Có lúc bỏ cuộc: "mình ko biết" (T01420) | **Để hiểu**, không dùng nút (0 tin bấm nút). Tự kiểm lại ý: "ý bạn là do mô hình kém" (T01011) | 3/5 tốt: T00983 (trả lời đủ ba ý trong một câu hỏi), T01011 (sửa hiểu lầm rõ ràng), T01422 (công nhận phần đúng, nói rõ phần bài chưa nói). 2/5 có lỗi: T00980 (người học trả lời "B", AI lại nói "chỗ bạn chọn C"), T00979 (hỏi khái niệm, AI đưa luôn "đáp án đúng là B", trong khi ở T00918 Snoop nói không đưa đáp án) | Tâm |
| `HV949369` | Chat 5 ngày, dồn vào đêm 08/11 (22h–23h, 21/36 tin) và 00h–01h (11/36 tin). Video 25 cặp, 23 có phát, **23 xem hết**; 18 lần tua, 280 lần chuyển tab | 30/36 tin hỏi Snoop trong video ngày học 1, 3, 4, 5 (Transformer, temperature, giới hạn của LLM, system prompt); 6 tin trả lời bạn học AI. Từ 09/11 gần như chỉ còn "tóm tắt phần này": 12/36 tin là xin tóm tắt (T00698, T01170, T01906) | 36 tin: mức 1: 11 (`bam_nut` 7, `dap_ngan` 4) · mức 2: 20 `tu_hoi` · mức 3: 0 · mức 4: 5 `neu_y_rieng`. 5/7 `bam_nut` là câu **chép nguyên** câu gợi ý trên slide, không qua nút (T00670, T00674, T00683), nên số "tin tự viết" thực là 29, vẫn đủ ngưỡng pro | **Sâu ở đêm đầu, sau đó chỉ lấy tóm tắt.** Đêm 08/11 có 5 tin tự nêu ý: tự tóm AI, ML, DL rồi hỏi "đúng ko" (T00660), tự đặt ví dụ temperature (T00669), giải thích vì sao model cần tra cứu (T00676). Không có tin `hoi_sau` nào | **Vừa để hiểu, vừa để lấy tóm tắt**: đêm đầu tự kiểm hiểu bài bằng cách tóm lại rồi hỏi Snoop xác nhận (T00662); từ 09/11 dùng Snoop thay việc tự tóm (12 tin) | 4/5 tốt: T00660 (chỉ rõ chỗ đúng, chỗ lệch, có ví dụ lọc thư rác), T00686 (chỉ ra còn thiếu ngân sách, nơi giao), T00683 (ghi rõ "ngoài bài giảng"), T00696 (nói rõ bài không đặt tên tiếng Anh). 1/5 lỗi: T00669 (người học đưa ví dụ riêng, AI mở đầu bằng "không có câu quiz nào về temperature đang mở") | Nhật |
| `HVE1F2C5` | 4 ngày: 10/11 (17 tin, 10h–12h), 11/11 (9 tin, sáng và 17h), 17/11 và 19/11 (12h). Video 21 cặp, cả 21 có phát, 15 xem hết; 64 lần tua, 180 lần chuyển tab | 23 tin hỏi Snoop, 11 tin trả lời bạn học AI, ở ngày học 3, 4, 5 (prompt, few-shot, nén ngữ cảnh, agent). Hay nói "chưa hiểu" và xin ví dụ: T00884, T00975, T01653, T01726 | 34 tin: mức 0: 2 `coc_loc` · mức 1: 13 (`bam_nut` 3, `dap_ngan` 10) · mức 2: 7 `tu_hoi` · mức 3: 7 `hoi_sau` · mức 4: 5 `neu_y_rieng` | **Sâu thật.** 12/34 tin ở mức 3–4, cao nhất trong 4 người. Tự viết lại prompt và nói vì sao (T00846); khi Ducky hỏi dồn về nén ngữ cảnh thì tự giải thích (T00899); tự so hoàn phí với tra đơn (T01730). Nhiều tin trả lời ngắn (10 `dap_ngan`) | **Để hiểu.** Xin ví dụ đúng và ví dụ sai (T00885), hỏi tiếp "thế có nên kết hợp…" (T00860). Có 2 tin chỉ nhờ Snoop trả lời thay (T00901, T01141) | 3/5 tốt: T00846 (chỉ ra còn thiếu ngân sách, nơi giao, định dạng), T00885 (đưa cả ví dụ few-shot đúng và sai), T01730 (giải thích vì sao hoàn phí cần ngưỡng cao hơn). 2/5 lỗi: T01725 (xin ví dụ về lọc kết quả công cụ, AI đáp "bạn chọn A là đúng rồi"; hỏi lại 3 lần T01726–T01728, không lần nào có ví dụ), T00976 (xin ví dụ capabilities, AI từ chối vì bài chưa nói, trong khi T00973 trước đó chính Snoop đặt câu hỏi về nó) | Nhật |

## So với số đông

- **Điều pro làm mà nhóm khác hầu như không làm: trả lời bạn học AI.** 31/71 pro có trả lời, 147 tin; học đều chỉ 6/158 người, 6 tin; ghé qua 3/210 người. Ở `HV2CCF09`, chính các chuỗi hỏi ngược của bạn học AI kéo ra 9 tin nêu ý riêng; `HVE1F2C5` cũng vậy (T00898 → T00899, T01729 → T01730). Điều này **dạy được qua thiết kế**: cho bạn học AI hỏi ngược cả ở nhóm học đều, vốn chỉ hỏi bằng nút.
- **Nhắn nhiều không phải là sâu:** `HV2F457E` có nhiều tin tự viết nhất nhóm pro (48) nhưng 21/49 tin không về bài. Hỏi lặp gần y câu cũ (≥ 3 chữ) gặp ở 14/71 pro, 4/210 ghé qua và 1/158 học đều: cần đọc thêm để biết là do AI chưa trả lời trúng hay do người học thử lại. Ở `HVE1F2C5` (T01725–T01728) là do AI chưa trả lời trúng.
- **Dùng Snoop thay việc tự tóm bài:** `HV949369` có 12/36 tin chỉ là "tóm tắt phần này", `HV2F457E` xin "nội dung chính buổi hôm nay" 3 lần. Không tin nào trong số đó ra chiều sâu. Mới thấy ở 2/4 pro; trên mẫu 300 tin, nhãn B `tom_tat_bai` chỉ 2,7%, nên chưa nói được là phổ biến.

## Insight (mỗi insight có ít nhất 2 mã tin từ 2 người khác nhau)
1. **Chiều sâu đến khi người học phải tự nói ra ý của mình, nhiều nhất là lúc bạn học AI hỏi ngược; hỏi định nghĩa hay xin tóm tắt thì không.** `HV2CCF09` có 9/38 tin `neu_y_rieng`, đều là trả lời bạn học AI (T01004, T01441); `HV2F457E` tự hỏi Snoop 47 lần nhưng chỉ 1 tin `neu_y_rieng`, cũng là trả lời Naveen (T00997). Ở `HV949369` và `HVE1F2C5`, 6/10 tin `neu_y_rieng` là trả lời bạn học AI hoặc ngay sau câu hỏi của bạn học AI (T00676, T00899, T01730); 4 tin còn lại người học tự nói ra mà không ai hỏi: tự tóm ý rồi hỏi "đúng không" (T00662), tự đặt ví dụ (T00669), tự viết lại prompt và nói vì sao (T00846). 12 tin "tóm tắt phần này" của `HV949369` không ra tin sâu nào.
2. **Snoop đôi khi trả lời theo câu hỏi trắc nghiệm đang mở thay vì câu người học vừa hỏi.** T00918 và T00991 (`HV2F457E`), T00979 và T00980 (`HV2CCF09`), T01725, T01727, T01728 (`HVE1F2C5`), T00669 (`HV949369`): AI nói về đáp án A, B, C trong khi người học hỏi khái niệm hay xin ví dụ, hoặc gán nhầm đáp án người học chọn. Gặp ở cả 4 pro user. Nặng nhất là `HVE1F2C5` xin ví dụ 3 lần liên tiếp mà lần nào AI cũng đáp "bạn chọn A là đúng".

**Đề xuất cho sản phẩm:** Sau mỗi câu trả lời của Snoop về khái niệm, để một bạn học AI hỏi ngược một câu ngắn (như Ducky, Naveen đang làm). Đo bằng tỷ lệ tin `neu_y_rieng` trên người dùng AI, kèm chỉ số canh chừng: tỷ lệ "mình ko biết" hoặc bỏ dở chuỗi (như T01420).

**Sự kiện còn thiếu:** Sự kiện "người học đã đọc câu trả lời và làm gì sau đó" (bấm mốc video Snoop dẫn, đánh giá câu trả lời, hay hỏi lại). Hiện không biết `HV2F457E` hỏi lại 3 lần vì câu trả lời chưa trúng hay vì không thấy câu trả lời.

## Trả lời sếp (Bước 3)

**Câu hỏi:** Sản phẩm có đang giúp người học hiểu bài trước buổi lớp không, và tính năng AI có đáng đầu tư tiếp không?

*(Nháp của Tâm, Nhật soát.)*

**Kết luận** (Có / Không / Chưa đủ chứng cứ): **Chưa đủ chứng cứ** về "hiểu bài trước buổi lớp", nhưng **có tín hiệu đáng đầu tư tiếp vào AI**, với điều kiện đổi cách đo: người học có đi qua bài, có quay lại, nhưng log không ghi người học có hiểu hay không, cũng không ghi giờ buổi lớp.

| Con số chứng minh | Định nghĩa | Mẫu số |
|---|---|---|
| **35,7%** (208 người) xem hết ≥ 1 video; mức trên, bỏ cặp phát nhanh bất thường còn 34,0% | Có ≥ 1 cặp người × video phát (bỏ trùng) ≥ 80% độ dài | 583 người mở video, 07/10–30/11, sau lọc |
| **49,5%** (188 người) học lại trong 7 ngày | Có thêm ≥ 1 ngày học (phát video, tự viết tin, viết sổ) trong ngày 1–7 sau ngày học đầu | 380 người có ngày học đầu 07/10–23/11 |
| **29,8%** (175 người) tự viết hỏi AI; nhưng chỉ **15,7%** tin (47/300) ở mức hỏi sâu hoặc nêu ý riêng, tức 23,9% (47/197) nếu bỏ tin bấm nút | Người: có ≥ 1 tin tự viết (bỏ tin bấm nút). Tin: nhãn A `hoi_sau` hoặc `neu_y_rieng` (model khớp nhãn chốt 29/30, Chặng 3) | Người: 588 người hoạt động, 07/10–30/11. Tin: mẫu ngẫu nhiên 300/1.636 tin sau lọc |

**Một đề xuất cho đội sản phẩm:** Sau mỗi câu trả lời khái niệm của Snoop, cho một bạn học AI hỏi ngược một câu để người học tự giải thích lại. Trả lời bạn học AI là việc pro làm mà nhóm khác gần như không làm (31/71 pro, 6/158 học đều), và là nơi ra các tin nêu ý riêng (ví dụ T01004, T01441). Đo bằng tỷ lệ tin nêu ý riêng; canh chừng tỷ lệ bỏ dở chuỗi.

**Một điều tracking còn thiếu:** Kết quả câu hỏi bật lên giữa video (chọn gì, đúng hay sai, làm lại có đúng không), kèm giờ buổi lớp của từng nhóm. Có hai thứ này mới trả lời được "hiểu bài **trước** buổi lớp"; hiện giờ đông nhất là 9h (198 người), có thể là xem ngay trong lớp.
