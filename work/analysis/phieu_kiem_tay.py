"""Tạo phiếu kiểm tay 10 cặp người × video (random_state=20). Không ghi kết quả của luật vào phiếu."""
import pandas as pd
from chang2 import ROOT, START, filt, keep_ids, load, pairs

raw = load(); d = filt(raw, keep_ids(raw), START)
p = pairs(d).sort_values(["ma_hv", "video"]).sample(10, random_state=20)
o = ["# Phiếu kiểm tay 10 cặp người × video", "",
     "Chọn ngẫu nhiên (`random_state=20`) trong các cặp sau lọc, từ 07/10. Đọc dấu vết, tự kết luận **xem hết hay không** rồi ghi vào cột. "
     "Làm xong mới mở [dap-an-luat.md](dap-an-luat.md). Cặp 1–5: Tâm · 6–10: Nhật.", "",
     "| # | Người × video | Người kiểm | Xem hết? (có/không) | Lý do |", "|---|---|---|---|---|"]
for i, r in enumerate(p.itertuples(), 1):
    o.append(f"| {i} | {r.ma_hv} × {r.video} | {'Tâm' if i <= 5 else 'Nhật'} | | |")
for i, r in enumerate(p.itertuples(), 1):
    o += ["", f"## Cặp {i}: {r.ma_hv} × {r.video} (dài {r.L:g} giây)", "", "```"]
    for e in d["ev"][(d["ev"].ma_hv == r.ma_hv) & (d["ev"].video == r.video)].sort_values("t").itertuples():
        a = {"video_opened": f"mở từ giây {e.mo_tu_giay}", "video_segments_flushed": f"đoạn: {e.cac_doan_da_xem if isinstance(e.cac_doan_da_xem, str) else '(trống)'} | {e.ly_do_ghi}",
             "video_seeked": f"tua {e.tua_tu_giay} -> {e.tua_den_giay}", "video_ended": ""}[e.su_kien]
        o.append(f"{e.thoi_diem_vn}  {e.su_kien:<24}{a}")
    o.append("```")
k = ["# Kết quả của luật (mở sau khi kiểm tay xong)", "", "| # | Đã phát (bỏ trùng) | Luật ≥ 80% | Có `video_ended` |", "|---|---|---|---|"]
for i, r in enumerate(p.itertuples(), 1):
    k.append(f"| {i} | {r.phat:.0f}/{r.L:.0f}s = {100*r.pct:.0f}% | {'có' if r.pct >= .8 else 'không'} | {'có' if r.ended else 'không'} |")
h = ROOT / "work/analysis"
(h / "kiem-tay.md").write_text("\n".join(o) + "\n", encoding="utf-8"); (h / "dap-an-luat.md").write_text("\n".join(k) + "\n", encoding="utf-8")
