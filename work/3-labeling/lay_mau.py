"""Chặng 3 · Lấy mẫu tin. Chạy ở gốc repo: python work/3-labeling/lay_mau.py
Cùng seed nên hai máy ra cùng mẫu. File có chữ người học nằm ở .local/ (gitignore); repo chỉ giữ mã tin."""
import csv, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "work/analysis"))
sys.dont_write_bytecode = True
import pandas as pd
from chang2 import START, filt, keep_ids, load
SEED, LO = 20, 50
sys.stdout.reconfigure(encoding="utf-8")
LOC = ROOT / ".local"; LOC.mkdir(exist_ok=True)
raw = load()
c = raw["chat"].sort_values(["ma_hv", "t", "ma_tin"])
g = c.groupby(["ma_hv", "video"], dropna=False)
c["tin_truoc"] = g.cau_hoc_vien_viet.shift(1).where((c.t - g.t.shift(1)) <= pd.Timedelta(minutes=45))
c["ai_tra_loi_tin_truoc"] = g.cau_ai_tra_loi.shift(1).where(c.tin_truoc.notna())
pool = c[c.ma_tin.isin(filt(raw, keep_ids(raw), START)["chat"].ma_tin)].sort_values("ma_tin")
sheet = pd.read_csv(ROOT / "data/hand_label_sheet.csv", encoding="utf-8-sig", dtype=str)
m50 = pool[~pool.ma_tin.isin(sheet.ma_tin)].sample(50, random_state=SEED)      # dựng bộ B, không đụng phiếu tay
m300 = pool.sample(300, random_state=SEED + 1)                                 # chạy model
cols = ["ma_tin", "kieu", "agent_duoc_goi", "loi_ai_dang_duoc_tra_loi", "tin_truoc", "ai_tra_loi_tin_truoc", "dang_lam_bai", "cau_hoc_vien_viet"]
def out(d, ten): d[cols].to_csv(LOC / ten, index=False, encoding="utf-8-sig", quoting=csv.QUOTE_ALL)
out(m50, "mau_50.csv"); out(m300, "mau_300.csv")
for i in range(0, 300, LO): out(m300.iloc[i:i + LO], f"lo_300_{i // LO + 1}.csv")
out(c[c.ma_tin.isin(sheet.ma_tin)].set_index("ma_tin").loc[sheet.ma_tin].reset_index(), "phieu_30_cho_model.csv")
for ten in ("tam", "nhat"):                                                    # mỗi người một phiếu riêng
    f = LOC / f"gan_tay_{ten}.csv"
    if not f.exists():
        sheet.drop(columns=["nhan_nguoi_1", "nhan_nguoi_2", "nhan_chot"]).assign(nhan="", ghi_chu="").to_csv(f, index=False, encoding="utf-8-sig")
pd.concat([m50.assign(mau="bo_nhan_B_50"), m300.assign(mau="model_300")])[["mau", "ma_tin"]].to_csv(ROOT / "work/3-labeling/mau.csv", index=False)
print(f"Nguồn {len(pool)} tin sau lọc; 50 tin và 300 tin đã lấy; trùng nhau {m50.ma_tin.isin(m300.ma_tin).sum()}, 300 trùng phiếu tay {m300.ma_tin.isin(sheet.ma_tin).sum()}")
print("Tin bấm nút trong mẫu 300:", int(m300.nut.sum()), "/ 300; trong nguồn:", int(pool.nut.sum()), "/", len(pool))
