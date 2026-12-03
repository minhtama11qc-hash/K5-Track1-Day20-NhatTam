# Phiếu kiểm tay 10 cặp người × video

Chọn ngẫu nhiên (`random_state=20`) trong các cặp sau lọc, từ 07/10. Đọc dấu vết, tự kết luận **xem hết hay không** rồi ghi vào cột. Làm xong mới mở [dap-an-luat.md](dap-an-luat.md). Cặp 1–5: Tâm · 6–10: Nhật.

| # | Người × video | Người kiểm | Xem hết? (có/không) | Lý do |
|---|---|---|---|---|
| 1 | HVCBC3F2 × d02-r2-v05 | Tâm | không | Chỉ có một dòng `video_opened` (mở từ giây 0), không có đoạn phát nào. Có thể mở rồi bỏ, cũng có thể log thiếu |
| 2 | HV539DFD × d09-r2-v01 | Tâm | có | Lần mở thứ hai có các đoạn nối liền 0–113, 113–185,6, 185,6–211,8, 211,8–262,2, phủ 100%. Từ lúc mở tới lúc hết là 481 giây, đủ để phát 262 giây; có thêm `video_ended` |
| 3 | HVFA75C6 × d05-r2-v02 | Tâm | có | Hai đoạn 0–174 và 174–219,8 phủ 100%. Đồng hồ trôi 224 giây, khớp với 220 giây phát; có thêm `video_ended` |
| 4 | HVFAD227 × d03-r2-v06 | Tâm | không | Cộng đoạn: ngày 10/11 phát 164,7/190,9 = 86%, ngày 12/11 phát 108,2/190,9 = 57%, gộp bỏ trùng 178,1 = 93%. Nhưng ngày 10/11 chỉ cách lúc mở 33 giây, ngày 12/11 chỉ 9 giây, không đủ thời gian để xem thật |
| 5 | HV4F0E3E × d07-r2-v01 | Tâm | không | Chỉ có hai dòng `video_opened` cách nhau 14 giây, không có đoạn phát nào. Có thể mở rồi bỏ, cũng có thể log thiếu |
| 6 | HVDD0F67 × d01-r1-v02 | Nhật | không | Chỉ có 1 dòng `video_opened` lúc 0.0s, không có đoạn phát nào được ghi lại |
| 7 | HV2FBEA3 × d15-r1-v03 | Nhật | có | Phát liền mạch 0–87.4s rồi 87.4–136.1s (100% độ dài 136.1s) và có `video_ended` |
| 8 | HVD29C27 × d27-r1-v03 | Nhật | không | Mở từ 357.9s, tua sang 455.2s rồi chỉ phát đoạn cuối 455.2–649s (~30% video); có `video_ended` nhưng thực chất không xem hết |
| 9 | HVFE6ABE × d10-r2-v04 | Nhật | có | Phát liên tục các đoạn 0–3.9s, 3.9–171.7s, 171.7–210.7s, 210.7–216.8s (100% độ dài 216.8s) và `video_ended` |
| 10 | HV4CB043 × d01-r1-v01 | Nhật | không | Chỉ có 1 dòng `video_opened` lúc 0.0s, không có bất kỳ đoạn phát nào |

## Cặp 1: HVCBC3F2 × d02-r2-v05 (dài 223.8 giây)

```
2026-11-13 08:56:18  video_opened            mở từ giây 0.0
```

## Cặp 2: HV539DFD × d09-r2-v01 (dài 262.2 giây)

```
2026-11-17 08:45:15  video_opened            mở từ giây 0.0
2026-11-17 08:46:38  video_segments_flushed  đoạn: 0-77.2 | hidden
2026-11-17 08:46:38  video_segments_flushed  đoạn: (trống) | hidden
2026-11-17 08:46:39  video_opened            mở từ giây 0.0
2026-11-17 08:46:42  video_segments_flushed  đoạn: (trống) | hidden
2026-11-17 08:49:51  video_segments_flushed  đoạn: 0-113 | pause
2026-11-17 08:51:08  video_segments_flushed  đoạn: 113-185.6 | pause
2026-11-17 08:52:54  video_segments_flushed  đoạn: 185.6-211.8 | pause
2026-11-17 08:54:40  video_segments_flushed  đoạn: 211.8-262.2 | ended
2026-11-17 08:54:40  video_ended             
```

## Cặp 3: HVFA75C6 × d05-r2-v02 (dài 219.8 giây)

```
2026-11-16 19:52:26  video_opened            mở từ giây 0.0
2026-11-16 19:55:33  video_segments_flushed  đoạn: 0-174 | pause
2026-11-16 19:56:10  video_segments_flushed  đoạn: 174-219.8 | ended
2026-11-16 19:56:10  video_ended             
```

## Cặp 4: HVFAD227 × d03-r2-v06 (dài 190.9 giây)

```
2026-11-10 17:32:46  video_opened            mở từ giây 0.0
2026-11-10 17:33:11  video_seeked            tua 34.6 -> 47.4
2026-11-10 17:33:17  video_seeked            tua 102.8 -> 116.2
2026-11-10 17:33:19  video_segments_flushed  đoạn: 0-34.6;47.4-102.8;116.2-190.9 | ended
2026-11-10 17:33:19  video_ended             
2026-11-12 08:51:31  video_opened            mở từ giây 0.0
2026-11-12 08:51:38  video_seeked            tua 0.0 -> 9.1
2026-11-12 08:51:40  video_seeked            tua 9.1 -> 82.7
2026-11-12 08:51:40  video_segments_flushed  đoạn: 82.7-190.9 | ended
2026-11-12 08:51:40  video_ended             
```

## Cặp 5: HV4F0E3E × d07-r2-v01 (dài 309.4 giây)

```
2026-11-14 09:37:03  video_opened            mở từ giây 0.0
2026-11-14 09:37:17  video_opened            mở từ giây 0.0
```

## Cặp 6: HVDD0F67 × d01-r1-v02 (dài 369.8 giây)

```
2026-11-08 22:06:42  video_opened            mở từ giây 0.0
```

## Cặp 7: HV2FBEA3 × d15-r1-v03 (dài 136.1 giây)

```
2026-11-26 16:32:22  video_opened            mở từ giây 0.0
2026-11-26 16:33:30  video_segments_flushed  đoạn: 0-87.4 | pause
2026-11-26 16:33:37  video_segments_flushed  đoạn: 87.4-136.1 | ended
2026-11-26 16:33:37  video_ended             
```

## Cặp 8: HVD29C27 × d27-r1-v03 (dài 649 giây)

```
2026-10-15 07:53:58  video_opened            mở từ giây 357.9
2026-10-15 07:54:01  video_seeked            tua 357.9 -> 455.2
2026-10-15 07:54:01  video_segments_flushed  đoạn: 455.2-649 | ended
2026-10-15 07:54:01  video_ended             
2026-10-15 07:55:49  video_opened            mở từ giây 70.6
2026-10-15 07:55:52  video_seeked            tua 70.6 -> 465.0
2026-10-15 07:55:56  video_segments_flushed  đoạn: (trống) | hidden
2026-10-16 07:19:01  video_opened            mở từ giây 0.0
```

## Cặp 9: HVFE6ABE × d10-r2-v04 (dài 216.8 giây)

```
2026-11-19 22:36:45  video_opened            mở từ giây 0.0
2026-11-19 22:36:56  video_segments_flushed  đoạn: 0-3.9 | hidden
2026-11-19 22:40:03  video_segments_flushed  đoạn: 3.9-171.7 | pause
2026-11-19 22:40:53  video_segments_flushed  đoạn: 171.7-210.7 | pause
2026-11-19 22:40:57  video_segments_flushed  đoạn: 210.7-216.8 | ended
2026-11-19 22:40:57  video_ended             
```

## Cặp 10: HV4CB043 × d01-r1-v01 (dài 343.8 giây)

```
2026-11-10 17:34:17  video_opened            mở từ giây 0.0
```
