"""Chặng 3 · Đo độ khớp. Chạy ở gốc repo.
  python work/3-labeling/do_khop.py ghep             ghép .local/gan_tay_{tam,nhat}.csv vào hand-labels.csv (không đè nhãn chốt)
  python work/3-labeling/do_khop.py nguoi            khớp người với người, liệt kê tin lệch
  python work/3-labeling/do_khop.py model v1.csv [v2.csv]   so với nhãn chốt (CSV có ma_tin,nhan_A)
  python work/3-labeling/do_khop.py kiem             kiểm labels.csv trước khi nộp
15 tin đầu (stt 1–15) để sửa prompt, 15 tin sau để đo."""
import sys
from pathlib import Path
import pandas as pd
ROOT = Path(__file__).resolve().parents[2]
D = ROOT / "work/3-labeling"; H = D / "hand-labels.csv"
A = "coc_loc ngoai_bai bam_nut dap_ngan tu_hoi hoi_sau neu_y_rieng".split()


def rd(p): return pd.read_csv(p, encoding="utf-8-sig", dtype=str).fillna("").map(str.strip)


def check(s, ten):
    bad = sorted(set(s) - set(A))
    if bad: sys.exit(f"{ten}: nhãn trống hoặc sai: {bad}")


def kappa(a, b):
    po = (a == b).mean(); pe = sum((a == k).mean() * (b == k).mean() for k in A)
    return float("nan") if pe == 1 else (po - pe) / (1 - pe)


def khop(a, b, ten):
    n = int((a == b).sum()); print(f"{ten}: {n}/{len(a)} = {100 * n / len(a):.1f}% (kappa {kappa(a, b):.2f})")


def ghep():
    h = rd(H)
    for cot, ten in (("nhan_nguoi_1", "tam"), ("nhan_nguoi_2", "nhat")):
        f = ROOT / f".local/gan_tay_{ten}.csv"
        if not f.exists(): print("chưa có", f.name); continue
        s = rd(f).set_index("ma_tin").nhan
        if (s == "").all(): print(f.name, "chưa điền, bỏ qua"); continue
        check(s, f.name); h[cot] = h.ma_tin.map(s)
    h.to_csv(H, index=False); print("đã ghép vào", H.name)


def nguoi():
    h = rd(H); check(h.nhan_nguoi_1, "người 1"); check(h.nhan_nguoi_2, "người 2")
    khop(h.nhan_nguoi_1, h.nhan_nguoi_2, "Người 1 với người 2")
    print(h[h.nhan_nguoi_1 != h.nhan_nguoi_2][["stt", "ma_tin", "nhan_nguoi_1", "nhan_nguoi_2"]].to_string(index=False))


def model(fs):
    h = rd(H); check(h.nhan_chot, "nhãn chốt")
    for i, f in enumerate(fs, 1):
        m = rd(f)
        if m.ma_tin.duplicated().any(): sys.exit(f"{f}: mã tin trùng")
        p = h.ma_tin.map(m.set_index("ma_tin").nhan_A).fillna(""); check(p, f)
        print(f"\n### {f}"); khop(h.nhan_chot, p, "Cả 30")
        a = h.stt.astype(int) <= 15
        khop(h.nhan_chot[a], p[a], "15 tin đầu (để sửa)"); khop(h.nhan_chot[~a], p[~a], "15 tin sau (để đo)")
        print("\n| | " + " | ".join(A) + " |\n|" + "---|" * 8)
        for r in A: print(f"| {r} | " + " | ".join(str(int(((h.nhan_chot == r) & (p == k)).sum())) for k in A) + " |")
        print("\nTin sai:"); print(pd.DataFrame(dict(stt=h.stt, ma_tin=h.ma_tin, chot=h.nhan_chot, model=p))[p != h.nhan_chot].to_string(index=False))


def kiem():
    l = rd(D / "labels.csv"); s = rd(D / "mau.csv"); s = set(s[s.mau == "model_300"].ma_tin)
    check(l.nhan_A, "labels.csv")
    print("tin:", len(l), "| trùng:", int(l.ma_tin.duplicated().sum()), "| thiếu:", len(s - set(l.ma_tin)), "| thừa:", len(set(l.ma_tin) - s))
    if (l.nhan_B == "").any(): print("còn", int((l.nhan_B == "").sum()), "tin thiếu nhan_B")
    if "ly_do_ngan" in l: print("ly_do_ngan dài nhất (số chữ):", int(l.ly_do_ngan.str.split().str.len().max()))
    for c in ("nhan_A", "nhan_B"): print((l[c].value_counts(normalize=True) * 100).round(1).to_string())


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8"); pd.set_option("display.width", 200)
    k = sys.argv[1] if len(sys.argv) > 1 else ""
    {"ghep": ghep, "nguoi": nguoi, "kiem": kiem}[k]() if k in ("ghep", "nguoi", "kiem") else model(sys.argv[2:]) if k == "model" else print(__doc__)
