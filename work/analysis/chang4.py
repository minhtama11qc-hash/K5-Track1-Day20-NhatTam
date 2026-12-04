"""Chặng 4 · Phân nhóm theo số đếm hành vi. Chạy ở gốc repo: python work/analysis/chang4.py
Nhóm loại trừ nhau, xét theo thứ tự: Chưa học → Ghé qua → Học chủ động → Học đều."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent)); sys.dont_write_bytecode = True
import pandas as pd
from chang2 import LAUNCH, OUT, START, core, filt, hoc, keep_ids, load

TU_VIET, TL_AI, VIET_SO = 5, 2, 1     # ngưỡng "chủ động": một trong ba


def bang_nguoi(d):
    c = core(d); act = sorted(c["act_ids"]); h = hoc(d); p = c["p"]; ch = d["chat"]
    U = pd.DataFrame(index=pd.Index(act, name="ma_hv"))
    U["ngay_hoc"] = h.groupby("ma_hv").ngay.nunique()
    U["tu_viet"] = ch[~ch.nut].groupby("ma_hv").size()
    U["tl_ai"] = ch[ch.kieu == "reply"].groupby("ma_hv").size()
    U["nut"] = ch[ch.nut].groupby("ma_hv").size()
    U["viet_so"] = d["viet"].groupby("ma_hv").size()
    U["mo_v"] = p.groupby("ma_hv").size(); U["co_phat"] = p[p.phat > 0].groupby("ma_hv").size(); U["xh"] = p[p.pct >= .8].groupby("ma_hv").size()
    U = U.fillna(0).astype(int)
    U["mo_so"] = U.index.isin(d["nev"][d["nev"].su_kien == "so_hieu_bai_opened"].ma_hv)
    U["tu_17_11"] = U.index.isin(core(filt(d, set(U.index), LAUNCH))["act_ids"])
    chu_dong = (U.tu_viet >= TU_VIET) | (U.tl_ai >= TL_AI) | (U.viet_so >= VIET_SO)
    U["nhom"] = "4 Học đều"
    U.loc[(U.ngay_hoc >= 2) & chu_dong, "nhom"] = "3 Học chủ động (pro)"
    U.loc[U.ngay_hoc == 1, "nhom"] = "2 Ghé qua"
    U.loc[U.ngay_hoc == 0, "nhom"] = "1 Chưa học"
    return U


def so_sanh(U):
    g = U.groupby("nhom")
    t = pd.DataFrame({
        "so_nguoi": g.size(), "pct_hoat_dong": (g.size() / len(U) * 100).round(1),
        # không dùng để chia nhóm
        "video_mo_tb": g.mo_v.mean().round(1),
        "pct_cap_xem_het": (g.xh.sum() / g.mo_v.sum() * 100).round(1),
        "pct_cap_xem_het_trong_cap_co_phat": (g.xh.sum() / g.co_phat.sum() * 100).round(1),
        "video_xem_het_trung_vi": g.xh.median(),
        "pct_nguoi_dung_nut": (g.nut.apply(lambda x: (x > 0).mean()) * 100).round(1),
        "pct_tin_nut": (g.nut.sum() / (g.nut.sum() + g.tu_viet.sum()) * 100).round(1),
        "pct_mo_so_tu_17_11": (g.apply(lambda x: x[x.tu_17_11].mo_so.mean(), include_groups=False) * 100).round(1),
        # dùng để chia nhóm (chỉ mô tả, không kết luận)
        "ngay_hoc_tb": g.ngay_hoc.mean().round(1), "tu_viet_tb": g.tu_viet.mean().round(1),
        "tl_ai_tb": g.tl_ai.mean().round(1), "pct_viet_so": (g.viet_so.apply(lambda x: (x > 0).mean()) * 100).round(1),
    })
    return t


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8"); pd.set_option("display.width", 250)
    raw = load(); d = filt(raw, keep_ids(raw), START); U = bang_nguoi(d)
    t = so_sanh(U); t.to_csv(OUT / "c_phan_nhom.csv"); print(t.T.to_string())
    pro = U[U.nhom.str.startswith("3")]
    L = raw["learners"].set_index("ma_hv")
    print("\nPro theo lớp:", L.loc[pro.index].nhom_lop.value_counts().to_dict())
    print("Pro chỉ vì một điều kiện:", {"tu_viet": int(((pro.tu_viet >= TU_VIET) & (pro.tl_ai < TL_AI) & (pro.viet_so < VIET_SO)).sum()),
          "tl_ai": int(((pro.tu_viet < TU_VIET) & (pro.tl_ai >= TL_AI) & (pro.viet_so < VIET_SO)).sum()), "viet_so": int(((pro.tu_viet < TU_VIET) & (pro.tl_ai < TL_AI) & (pro.viet_so >= VIET_SO)).sum())})
    for k, v in (("tu_viet ≥ 3", dict(TU_VIET=3)), ("tu_viet ≥ 10", dict(TU_VIET=10))):
        globals().update(v); print("Độ nhạy", k, "→ pro:", int(bang_nguoi(d).nhom.str.startswith("3").sum()))
    globals().update(TU_VIET=5)
    top = pro.assign(lop=L.nhom_lop).sort_values(["tu_viet", "tl_ai"], ascending=False)
    print("\nPro nhiều tin tự viết nhất:\n", top.head(10).to_string())
