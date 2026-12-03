"""Chặng 2 · Tính từ data. Chạy ở gốc repo: python work/analysis/chang2.py
Chỉ xuất bảng tổng hợp vào work/analysis/bang/. Nhật dùng lại: from chang2 import load"""
import sys
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent / "bang"
NOI_BO = {"dev", "labcoach-k3"}
KHONG_GHI = "(không ghi)"
START, LAUNCH, END = map(pd.Timestamp, ("2026-10-07", "2026-11-17", "2026-11-30"))
XEM_HET = 0.80
SLIDE, SAI = "giải thích giúp mình đoạn này trong bài giảng", "vì sao mình chọn sai câu này"
FILES = dict(learners="01_learners.csv", app="02_app_sessions.csv", videos="03_videos.csv",
             ev="04_video_events.csv", chat="05_tutor_chat.csv", cm="06_ai_classmate_messages.csv",
             note="07_notebook_entries.csv", nev="08_notebook_events.csv")


def load():
    d = {k: pd.read_csv(ROOT / "data" / f, encoding="utf-8-sig", low_memory=False) for k, f in FILES.items()}
    for k in ("app", "ev", "chat", "cm", "nev"):
        d[k]["t"] = pd.to_datetime(d[k].thoi_diem_vn)
    d["note"]["t"] = pd.to_datetime(d["note"].tao_luc_vn)
    for k in ("app", "ev", "chat", "cm", "nev", "note"):
        d[k]["ngay"] = d[k].t.dt.normalize()
    q = d["chat"].cau_hoc_vien_viet.fillna("").str.strip().str.lower()
    d["chat"]["nut"] = q.str.startswith((SLIDE, SAI))
    d["viet"] = d["note"][d["note"].hoc_vien_viet.notna()]
    d["play"] = d["ev"][d["ev"].cac_doan_da_xem.notna()]
    return d


def keep_ids(d, muc="chinh"):
    """khong = không lọc; noibo = bỏ dev, labcoach; chinh = bỏ thêm (không ghi)."""
    L = d["learners"]
    bo = {"khong": set(), "noibo": NOI_BO, "chinh": NOI_BO | {KHONG_GHI}}[muc]
    return set(L[~L.nhom_lop.isin(bo)].ma_hv)


def filt(d, ids, start=None):
    o = {}
    for k, x in d.items():
        if "ma_hv" in x: x = x[x.ma_hv.isin(ids)]
        if start is not None and "t" in x: x = x[x.t >= start]
        o[k] = x
    return o


def segs(xs):
    return sorted(tuple(map(float, p.split("-"))) for x in xs.dropna() for p in x.split(";") if p.strip())


def union(iv):
    t, end = 0.0, -1.0
    for a, b in iv:
        t += max(0, b - max(a, end)); end = max(end, b)
    return t


def pairs(d):
    """Một dòng = một cặp người × video có độ dài."""
    L = d["videos"].set_index("video").do_dai_giay
    rows = []
    for (h, v), g in d["ev"].groupby(["ma_hv", "video"]):
        if pd.isna(L.get(v)): continue
        iv = segs(g.cac_doan_da_xem)
        rows.append((h, v, L[v], union(iv), sum(b - a for a, b in iv), (g.su_kien == "video_ended").any(),
                     (g.su_kien == "video_opened").sum(), (g.su_kien == "video_ended").sum(),
                     max((b for _, b in iv), default=0)))
    p = pd.DataFrame(rows, columns="ma_hv video L phat tong ended n_open n_ended xa".split())
    p["pct"], p["pct_trung"] = p.phat / p.L, p.tong / p.L
    return p


def hoc(d):
    """Ngày có học: có đoạn video đã phát, hoặc tin tự viết (không do nút), hoặc bản viết trong sổ."""
    return pd.concat([d["play"][["ma_hv", "ngay"]], d["chat"][~d["chat"].nut][["ma_hv", "ngay"]],
                      d["viet"][["ma_hv", "ngay"]]]).drop_duplicates()


def ids_of(d, *ks):
    return set().union(*(d[k].ma_hv for k in ks))


def pc(a, b): return f"{a}/{b} = {100 * a / b:.1f}%" if b else f"{a}/0"


def core(d):
    """Các số chính, d đã lọc tài khoản và khoảng thời gian."""
    act = ids_of(d, "app", "ev", "chat", "nev", "note")
    p = pairs(d)
    xh = set(p[p.pct >= XEM_HET].ma_hv)
    own = set(d["chat"][~d["chat"].nut].ma_hv)
    return dict(tk=len(d["learners"]), act=len(act), act_ids=act, p=p, xh=xh, own=own,
                chat=set(d["chat"].ma_hv), viet=set(d["viet"].ma_hv), mo=set(d["nev"][d["nev"].su_kien == "so_hieu_bai_opened"].ma_hv))


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    OUT.mkdir(exist_ok=True)
    raw = load()
    print("## N1 lọc tài khoản (cửa sổ 07/10–30/11)")
    rows = []
    for muc in ("khong", "noibo", "chinh"):
        d = filt(raw, keep_ids(raw, muc), START); c = core(d)
        rows.append(dict(muc=muc, tai_khoan=c["tk"], hoat_dong=c["act"], nguoi_xem_het=len(c["xh"]), nguoi_chat=len(c["chat"]),
                         nguoi_tu_viet=len(c["own"]), tin=len(d["chat"]), tin_tu_viet=int((~d["chat"].nut).sum()),
                         mo_so=len(c["mo"]), viet_so=len(c["viet"]), su_kien_video=len(d["ev"])))
    ids = keep_ids(raw); d = filt(raw, ids, START); c = core(d); act = c["act_ids"]
    x = filt(raw, ids - {"HV0C9965"}, START); cx = core(x)
    rows.append(dict(muc="chinh, bỏ thêm HV0C9965", tai_khoan=cx["tk"], hoat_dong=cx["act"], nguoi_xem_het=len(cx["xh"]), nguoi_chat=len(cx["chat"]),
                     nguoi_tu_viet=len(cx["own"]), tin=len(x["chat"]), tin_tu_viet=int((~x["chat"].nut).sum()), mo_so=len(cx["mo"]), viet_so=len(cx["viet"]), su_kien_video=len(x["ev"])))
    t = pd.DataFrame(rows); t.to_csv(OUT / "n1_loc.csv", index=False); print(t.T.to_string())
    allg = raw["learners"].assign(a=raw["learners"].ma_hv.isin(ids_of(raw, "app", "ev", "chat", "nev", "note", "cm")))
    gt = allg.groupby("nhom_lop").agg(tai_khoan=("a", "size"), co_dau_vet=("a", "sum")); gt.to_csv(OUT / "nhom_lop.csv"); print(gt)
    print("không dấu vết (mọi tài khoản):", int((~allg.a).sum()), "/", len(allg))

    print("\n## N2 hoạt động")
    full = filt(raw, ids); ft = ids_of(full, "app", "ev", "chat", "nev", "note", "cm")
    h = hoc(d); hs = set(h.ma_hv); chat_only = set(d["chat"].ma_hv) - ids_of(d, "app")
    co_phien = set(d["app"][d["app"].su_kien == "session_started"].ma_hv)
    print("mọi dấu vết, toàn data:", len(ft), "| chọn:", len(act), "| có học:", len(hs), "| có session_started:", len(co_phien))
    print("có chat nhưng không có dòng 02 (cửa sổ):", len(chat_only), "| toàn data:", len(set(full["chat"].ma_hv) - ids_of(full, "app")))
    print("chat toàn data:", full["chat"].ma_hv.nunique(), "| % dùng chat lệch kỳ (chat toàn data / act cửa sổ):", pc(full["chat"].ma_hv.nunique(), len(act)), "| đúng:", pc(len(c["chat"]), len(act)))

    print("\n## N3 xem hết")
    p = c["p"]; n = p.ma_hv.nunique()
    print("cặp:", len(p), "người mở:", n, "| không có đoạn phát:", int((p.phat == 0).sum()))
    for lb, m in (("≥80%", p.pct >= .8), ("≥90%", p.pct >= .9), ("≥95%", p.pct >= .95), ("≥70%", p.pct >= .7), ("video_ended", p.ended), ("cộng trùng ≥80%", p.pct_trung >= .8)):
        print(f"{lb}: cặp {pc(int(m.sum()), len(p))} | người {pc(p[m].ma_hv.nunique(), n)} | người/hoạt động {pc(p[m].ma_hv.nunique(), len(act))}")
    op = int((d["ev"][d["ev"].video.isin(p.video)].su_kien == "video_opened").sum())
    print("mỗi lần mở: ended/opened", pc(int(p.n_ended.sum()), op))
    print("ended nhưng <80%:", pc(int((p.ended & (p.pct < .8)).sum()), int(p.ended.sum())), "| <50%:", int((p.ended & (p.pct < .5)).sum()), "| ≥80% nhưng không ended:", int(((p.pct >= .8) & ~p.ended).sum()))
    print("pct_trung>100%:", int((p.pct_trung > 1.001).sum()), "| pct>100%:", int((p.pct > 1.001).sum()))
    pp = p[p.phat > 0]; print("chỉ cặp có đoạn phát, ≥80%:", pc(int((pp.pct >= .8).sum()), len(pp)))
    cur = pd.DataFrame({"moc_pct": range(0, 101, 5)}); cur["cap_da_phat_toi"] = [int((pp.xa / pp.L >= m / 100 - 1e-9).sum()) for m in cur.moc_pct]
    cur["nguoi_da_phat_toi"] = [int(pp[pp.xa / pp.L >= m / 100 - 1e-9].ma_hv.nunique()) for m in cur.moc_pct]
    cur["cap_phu_toi_thieu"] = [int((pp.pct >= m / 100 - 1e-9).sum()) for m in cur.moc_pct]; cur.to_csv(OUT / "b_video_bo_do.csv", index=False); print(cur.to_string(index=False))

    print("\n## N4 sổ (từ 17/11)")
    s = filt(raw, ids, LAUNCH); cs = core(s); a2 = cs["act_ids"]
    for lb, den in (("toàn bộ tài khoản", c["tk"]), ("hoạt động 07/10–30/11", len(act)), ("hoạt động từ 17/11", len(a2))):
        print(lb, "| mở", pc(len(cs["mo"]), den), "| viết", pc(len(cs["viet"]), den))
    re = s["nev"][(s["nev"].su_kien == "so_hieu_bai_reviewed")]
    print("được nhận xét:", re.ma_hv.nunique(), "| ≥2 lần cùng ý:", re[re.lan_nho_nhan_xet >= 2].ma_hv.nunique(), "| bản viết:", len(s["viet"]))
    dd = pd.DataFrame({"mo_so": s["nev"][s["nev"].su_kien == "so_hieu_bai_opened"].groupby("ngay").ma_hv.nunique(), "nguoi_viet": s["viet"].groupby("ngay").ma_hv.nunique(),
                       "nguoi_nho_nhan_xet_lai": re[re.lan_nho_nhan_xet >= 2].groupby("ngay").ma_hv.nunique()}).reindex(pd.date_range(LAUNCH, END)).fillna(0).astype(int)
    dd.rename_axis("ngay").to_csv(OUT / "b_so_theo_ngay.csv")

    print("\n## N5 quay lại")
    ss = d["app"][d["app"].su_kien == "session_started"]; nh = h.groupby("ma_hv").ngay.nunique(); ns = ss.groupby("ma_hv").size()
    print("≥2 phiên:", pc(int((ns >= 2).sum()), len(act)), "| ≥2 ngày có học:", pc(int((nh >= 2).sum()), len(act)), "| ≥2 ngày có phiên:", pc(int((ss.groupby("ma_hv").ngay.nunique() >= 2).sum()), len(act)))
    print("≥2 phiên nhưng 1 ngày có phiên:", int(((ns >= 2) & (ss.groupby("ma_hv").ngay.nunique() == 1)).sum()))
    first = h.groupby("ma_hv").ngay.min(); coh = first[first <= END - pd.Timedelta(days=7)]
    hh = h.merge(coh.rename("f"), left_on="ma_hv", right_index=True); k = (hh.ngay - hh.f).dt.days
    print("học lại trong ngày 1–7:", pc(hh[k.between(1, 7)].ma_hv.nunique(), len(coh)), "| ngày 8–14 (mốc ≤16/11):", pc(hh[k.between(8, 14) & (hh.f <= END - pd.Timedelta(days=14))].ma_hv.nunique(), int((coh <= END - pd.Timedelta(days=14)).sum())))
    ses2 = ss.merge(coh.rename("f"), left_on="ma_hv", right_index=True); nn = ses2[(ses2.ngay >= ses2.f) & (ses2.ngay <= ses2.f + pd.Timedelta(days=7))].groupby("ma_hv").size()
    print("phương án bỏ, ≥2 phiên trong 0–7 ngày:", pc(int((nn >= 2).sum()), len(coh)))
    pl = d["play"].groupby(["ma_hv", "ngay_hoc"]).ngay.min().reset_index().merge(coh.rename("f"), left_on="ma_hv", right_index=True)
    kk = (pl.ngay - pl.f).dt.days
    print("học ngày học mới (chưa xem trước đó) trong ngày 1–7:", pc(pl[kk.between(1, 7)].ma_hv.nunique(), len(coh)))

    print("\n## Chat")
    ch = d["chat"]; print("người chat", pc(len(c["chat"]), len(act)), "| tự viết", pc(len(c["own"]), len(act)), "| chỉ bấm nút", len(c["chat"] - c["own"]), "| tin nút", pc(int(ch.nut.sum()), len(ch)))
    ch.groupby(["ngay_hoc", "nut"]).size().unstack(fill_value=0).rename(columns={False: "tu_viet", True: "bam_nut"}).to_csv(OUT / "b_chat_theo_ngay_hoc.csv")
    b = ch[~ch.nut & ch.vi_tri_trong_video_giay.notna()]; b = b.assign(phut=(b.vi_tri_trong_video_giay // 60).astype(int)).groupby(["ngay_hoc", "phut"]).size().rename("so_tin").reset_index(); b.to_csv(OUT / "b_chat_vi_tri.csv", index=False)
    print("tin tự viết có vị trí:", int(b.so_tin.sum()), "/", int((~ch.nut).sum()))

    print("\n## Trước/sau 17/11 (cho thẻ KPI)")
    w = h.groupby("ngay").ma_hv.nunique().reindex(pd.date_range(START, END), fill_value=0)
    w.rename("nguoi_hoc").rename_axis("ngay").to_csv(OUT / "a_nguoi_hoc_theo_ngay.csv")
    out = pd.DataFrame([("Tài khoản sau lọc", c["tk"]), ("Hoạt động 07/10–30/11", len(act)), ("Có học", len(hs)), ("Xem hết ≥1 video", len(c["xh"])), ("Chat tự viết", len(c["own"])), ("Hoạt động từ 17/11", len(a2)), ("Mở sổ", len(cs["mo"])), ("Viết sổ", len(cs["viet"]))], columns=["chi_so", "so_nguoi"])
    out.to_csv(OUT / "a_tong_quan.csv", index=False)



if __name__ == "__main__":
    main()
