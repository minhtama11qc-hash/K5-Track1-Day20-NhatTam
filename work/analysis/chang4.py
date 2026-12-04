"""Chặng 4 · Phân nhóm người dùng & xuất log 4 pro user. Chạy ở gốc repo: python work/analysis/chang4.py
Chỉ xuất bảng tổng hợp vào work/analysis/bang/c_phan_nhom.csv. Log chi tiết 4 pro user lưu ở .local/ (gitignore)."""
import csv, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "work/analysis"))
sys.dont_write_bytecode = True
import pandas as pd
from chang2 import START, XEM_HET, filt, keep_ids, load, pairs

PRO_4 = ["HVFE6ABE", "HV2CCF09", "HV2F457E", "HV4BC9CA"]


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    raw = load()
    d = filt(raw, keep_ids(raw), START)

    active_ids = sorted(
        set(d["app"].ma_hv) | set(d["ev"].ma_hv) | set(d["chat"].ma_hv)
        | set(d["viet"].ma_hv) | set(d["nev"].ma_hv)
    )
    day_frames = [d[k][["ma_hv", "ngay"]] for k in ("app", "ev", "chat", "viet", "nev") if len(d[k])]
    n_days = pd.concat(day_frames).drop_duplicates().groupby("ma_hv").ngay.nunique()

    p = pairs(d)
    vid_done = p[p.pct >= XEM_HET].groupby("ma_hv").video.nunique()
    vid_open = d["ev"].groupby("ma_hv").video.nunique()

    ch = d["chat"]
    chat_all = ch.groupby("ma_hv").ma_tin.count()
    chat_self = ch[~ch.nut].groupby("ma_hv").ma_tin.count()
    chat_btn = ch[ch.nut].groupby("ma_hv").ma_tin.count()
    chat_reply = ch[(~ch.nut) & (ch.kieu == "reply")].groupby("ma_hv").ma_tin.count()

    nb_open = d["nev"][d["nev"].su_kien == "so_hieu_bai_opened"].groupby("ma_hv").su_kien.count()
    nb_written = d["viet"].groupby("ma_hv").y_chinh.count()
    nb_rev = d["viet"][d["viet"].so_lan_nho_nhan_xet >= 2].groupby("ma_hv").y_chinh.count()

    u = pd.DataFrame({"ma_hv": active_ids}).merge(
        raw["learners"][["ma_hv", "nhom_lop", "khoa"]], on="ma_hv", how="left"
    )
    u["so_ngay"] = u.ma_hv.map(n_days).fillna(0).astype(int)
    u["vid_mo"] = u.ma_hv.map(vid_open).fillna(0).astype(int)
    u["vid_xem_het"] = u.ma_hv.map(vid_done).fillna(0).astype(int)
    u["chat_tong"] = u.ma_hv.map(chat_all).fillna(0).astype(int)
    u["chat_tu_viet"] = u.ma_hv.map(chat_self).fillna(0).astype(int)
    u["chat_bam_nut"] = u.ma_hv.map(chat_btn).fillna(0).astype(int)
    u["chat_reply"] = u.ma_hv.map(chat_reply).fillna(0).astype(int)
    u["so_mo"] = (u.ma_hv.map(nb_open).fillna(0) > 0).astype(int)
    u["so_y_viet"] = u.ma_hv.map(nb_written).fillna(0).astype(int)
    u["so_y_sua"] = u.ma_hv.map(nb_rev).fillna(0).astype(int)

    is_pro = (u.so_ngay >= 3) & ((u.chat_tu_viet >= 5) | (u.so_y_viet >= 2))
    is_steady = (~is_pro) & (u.so_ngay >= 3) & (u.vid_xem_het >= 1)
    u["nhom"] = "Ghé qua"
    u.loc[is_steady, "nhom"] = "Học đều"
    u.loc[is_pro, "nhom"] = "Học chủ động (Pro user)"

    # Export aggregated segment summary
    order = ["Ghé qua", "Học đều", "Học chủ động (Pro user)"]
    rows = []
    for nh in order:
        g = u[u.nhom == nh]
        rows.append(dict(
            nhom=nh,
            so_nguoi=len(g),
            ty_le_pct=round(len(g) / len(u) * 100, 1),
            tb_ngay=round(g.so_ngay.mean(), 1),
            tv_ngay=round(g.so_ngay.median(), 1),
            tb_vid_xem_het=round(g.vid_xem_het.mean(), 1),
            ty_le_xem_het_pct=round((g.vid_xem_het >= 1).mean() * 100, 1),
            tb_chat_tu_viet=round(g.chat_tu_viet.mean(), 1),
            tb_chat_reply=round(g.chat_reply.mean(), 1),
            ty_le_chat_tu_viet_pct=round((g.chat_tu_viet >= 1).mean() * 100, 1),
            nguoi_mo_so=int(g.so_mo.sum()),
            nguoi_viet_so=int((g.so_y_viet >= 1).sum()),
            ty_le_viet_so_pct=round((g.so_y_viet >= 1).mean() * 100, 1),
            tong_y_viet=int(g.so_y_viet.sum()),
        ))
    seg_df = pd.DataFrame(rows)
    out_csv = ROOT / "work/analysis/bang/c_phan_nhom.csv"
    seg_df.to_csv(out_csv, index=False, encoding="utf-8-sig")
    print("=== BẢNG PHÂN NHÓM ===")
    print(seg_df.to_string(index=False))

    # Verify HV0C9965 and nhom_lop of all Pro users
    print("\n=== KIỂM TRA NHÓM PRO USER ===")
    print("Lớp của Pro user:", u[u.nhom == "Học chủ động (Pro user)"].nhom_lop.value_counts().to_dict())
    print("HV0C9965 thuộc nhóm:", u[u.ma_hv == "HV0C9965"].nhom.tolist())

    # Export detailed logs of 4 pro users to .local/pro_users/ (gitignored)
    loc = ROOT / ".local/pro_users"
    loc.mkdir(parents=True, exist_ok=True)
    c = raw["chat"].sort_values(["ma_hv", "t", "ma_tin"])
    g = c.groupby(["ma_hv", "video"], dropna=False)
    c["tin_truoc"] = g.cau_hoc_vien_viet.shift(1).where((c.t - g.t.shift(1)) <= pd.Timedelta(minutes=45))
    c["ai_tra_loi_tin_truoc"] = g.cau_ai_tra_loi.shift(1).where(c.tin_truoc.notna())

    for pid in PRO_4:
        pc = c[(c.ma_hv == pid) & (c.t >= START)][
            ["ma_tin", "thoi_diem_vn", "ngay_hoc", "kieu", "agent_duoc_goi",
             "vi_tri_trong_video_giay", "loi_ai_dang_duoc_tra_loi", "tin_truoc",
             "cau_hoc_vien_viet", "cau_ai_tra_loi", "dang_lam_bai", "do_tre_ms"]
        ]
        pc.to_csv(loc / f"{pid}_chat.csv", index=False, encoding="utf-8-sig", quoting=csv.QUOTE_ALL)
        pnb = d["viet"][d["viet"].ma_hv == pid][
            ["tao_luc_vn", "module", "y_chinh", "che_do", "so_lan_nho_nhan_xet", "hoc_vien_viet", "snoop_nhan_xet"]
        ]
        pnb.to_csv(loc / f"{pid}_notebook.csv", index=False, encoding="utf-8-sig", quoting=csv.QUOTE_ALL)
        # Print concise behavioral stats (no learner text)
        pe = d["ev"][d["ev"].ma_hv == pid]
        hrs = pe.t.dt.hour.value_counts().head(4).to_dict() if len(pe) else {}
        days = sorted(set(pe.ngay.dt.strftime("%m-%d")) | set(pc.thoi_diem_vn.str.slice(5, 10)))
        print(f"\nPro {pid}: chat={len(pc)} (self={int((~d['chat'][d['chat'].ma_hv==pid].nut).sum())}), "
              f"nb={len(pnb)}, days={len(days)} ({days[0]}..{days[-1]}), top_hours={hrs}")


if __name__ == "__main__":
    main()
