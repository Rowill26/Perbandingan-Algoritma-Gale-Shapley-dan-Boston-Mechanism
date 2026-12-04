"""Membangkitkan tabel Markdown naskah revisi langsung dari ../hasil/revisi (tanpa ketik ulang angka)."""
import csv, json, os, collections, statistics as st
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "hasil", "revisi")
def f(x, k=1):
    return f"{x:,.{k}f}".replace(",", "X").replace(".", ",").replace("X", ".")
def pm(d, k=1): return f"{f(d['mean'],k)} ± {f(d['sd'],k)}"
J = json.load(open(os.path.join(D, "ringkasan_revisi.json"), encoding="utf-8"))
E1 = J["E1"]; out = []
out.append("TABEL 3 (E1)")
rows = [("*Blocking pair* per instans", "blocking_pair", 1), ("Murid dengan *justified envy* (%)", "murid_justified_envy_%", 1),
        ("Murid di pilihan pertama (%)", "pilihan1_%", 1), ("Murid di salah satu pilihan (%)", "dalam_daftar_%", 1),
        ("Murid tidak diterima di jalur domisili (%)", "tidak_diterima_%", 1), ("Kursi kosong (%)", "kursi_kosong_%", 1),
        ("Rerata peringkat sekolah yang didapat", "rerata_peringkat", 2), ("Rerata utilitas murid yang diterima", "rerata_utilitas_tertempat", 2),
        ("Rerata jarak ke sekolah, murid yang diterima di kedua mekanisme (km)", "rerata_jarak_km_murid_sama", 2), ("Jumlah lamaran", "lamaran", 1)]
for lab, k, p in rows:
    out.append(f"| {lab} | {pm(E1['DA'][k],p)} | {pm(E1['Boston'][k],p)} |")
# Tabel 4
g = collections.defaultdict(list)
for r in csv.DictReader(open(os.path.join(D, "E2_strategi.csv"), encoding="utf-8")):
    for k, v in r.items():
        if ":" in k and v != "":
            g[(r["info"], r["fraksi"], r["algoritma"], k)].append(float(v))
M = lambda i, fr, a, k: st.mean(g[(i, fr, a, k)])
S = lambda i, fr, a, k: st.stdev(g[(i, fr, a, k)])
IK = J["E2_ik_selisih_jujur_tidak_diterima_Boston_minus_DA_strategi_terbaik"]
out.append("TABEL 4 (E2, strategi terbaik)")
for fr in ("0.0", "0.25", "0.5", "0.75"):
    def c(a, grp):
        k = f"{grp}:tidak_diterima_%"
        return f"{f(M('terbaik',fr,a,k))} ± {f(S('terbaik',fr,a,k))}" if g[("terbaik", fr, a, k)] else "–"
    ik = IK[fr]
    out.append(f"| {int(float(fr)*100)}% | {c('DA','jujur')} | {c('DA','strategis')} | {c('Boston','jujur')} | {c('Boston','strategis')} | {f(ik['mean'])} [{f(ik['ik95'][0])}; {f(ik['ik95'][1])}] |")
out.append("TABEL 5 (E2 tambahan: pilihan1 jujur | pilihan1 strategis | semua tidak diterima | kursi kosong | blocking thd jujur; DA/Boston)")
for fr in ("0.0", "0.25", "0.5", "0.75"):
    q = lambda a, k: f(M("terbaik", fr, a, k))
    qs = lambda a_, k: f(M("terbaik", fr, a_, k)) if g[("terbaik", fr, a_, k)] else "–"
    out.append(f"| {int(float(fr)*100)}% | {q('DA','jujur:pilihan1_%')} / {q('Boston','jujur:pilihan1_%')} | {qs('DA','strategis:pilihan1_%')} / {qs('Boston','strategis:pilihan1_%')} | {q('DA','semua:tidak_diterima_%')} / {q('Boston','semua:tidak_diterima_%')} | {q('DA','semua:kursi_kosong_%')} / {q('Boston','semua:kursi_kosong_%')} | {q('DA','semua:blocking_pair_thd_jujur')} / {q('Boston','semua:blocking_pair_thd_jujur')} |")
out.append("TEKS 4.2 skenario lintas (DA jujur TT, DA strat TT)")
for fr in ("0.25", "0.5", "0.75"):
    out.append(f"{fr}: DA jujur {f(M('lintas',fr,'DA','jujur:tidak_diterima_%'))} strat {f(M('lintas',fr,'DA','strategis:tidak_diterima_%'))}")
# Tabel 5
out.append("TABEL 6 (E3)")
E3 = J["E3"]
for strat, lab in (("aman_awal", "Aman di pilihan pertama"), ("aman_akhir", "Aman di pilihan terakhir"), ("tukar_1_2", "Tukar pilihan 1–2")):
    for L in (3, 15):
        for a in ("DA", "Boston"):
            e = E3[f"{a}_L{L}_{strat}"]
            if e["diuji"] == 0:
                out.append(f"| {lab} | {L} | {a} | tidak ada kandidat (sekolah aman sudah ada di daftar) | – | – | {f(e['kandidat_%_murid'])} | 0,0 |"); continue
            out.append(f"| {lab} | {L} | {a} | {f(e['untung_%'])} [{f(e['untung_ik95'][0])}; {f(e['untung_ik95'][1])}] | {f(e['rugi_%'])} | {f(100*e['sama']/e['diuji'])} | {f(e['kandidat_%_murid'])} | {f(e['untung_%_populasi'])} [{f(e['untung_%_populasi_ik95'][0])}; {f(e['untung_%_populasi_ik95'][1])}] |")
# Tabel 6
out.append("TABEL 7 (E4)")
w = collections.defaultdict(list); lp = collections.defaultdict(list); us = collections.defaultdict(list)
for r in csv.DictReader(open(os.path.join(D, "E4_waktu.csv"), encoding="utf-8")):
    k = (r["sapuan"], int(r["n"]), int(r["m"]), int(r["c"]), r["algoritma"])
    w[k].append(float(r["waktu_s"])); lp[k].append(float(r["lamaran_per_murid"])); us[k].append(float(r["mikrodetik_per_lamaran"]))
for sap in ("n", "c"):
    keys = sorted({k[:4] for k in w if k[0] == sap}, key=lambda x: (x[1], x[3]))
    for k in keys:
        a, b = k + ("DA",), k + ("Boston",)
        out.append(f"| {f(k[1],0)} | {k[2]} | {k[3]} | {f(st.mean(w[a]),4)} ± {f(st.stdev(w[a]),4)} | {f(st.mean(w[b]),4)} ± {f(st.stdev(w[b]),4)} | {f(st.mean(lp[a]),2)} / {f(st.mean(lp[b]),2)} | {f(st.mean(us[a]),2)} / {f(st.mean(us[b]),2)} |")
# Tabel 7
out.append("TABEL 8 (E6, murid jujur)")
e6 = {}
for r in csv.DictReader(open(os.path.join(D, "E6_distribusi.csv"), encoding="utf-8")):
    e6[(r["fraksi"], r["algoritma"], r["kuintil_jarak"], r["metrik"])] = float(r["mean"])
for fr in ("0.0", "0.5"):
    for q in "12345":
        v = lambda a, m: f(e6[(fr, a, q, m)])
        out.append(f"| {int(float(fr)*100)}% | K{q} | {v('DA','diterima_%')} / {v('Boston','diterima_%')} | {v('DA','di_sekolah_mutu_tinggi_%')} / {v('Boston','di_sekolah_mutu_tinggi_%')} | {f(e6[(fr,'DA',q,'rerata_mutu_sekolah')],2)} / {f(e6[(fr,'Boston',q,'rerata_mutu_sekolah')],2)} |")
# Tabel 8
out.append("TABEL 9 (E5)")
d = {}; labs = []
for r in csv.DictReader(open(os.path.join(D, "E5_sensitivitas.csv"), encoding="utf-8")):
    d[(r["pengaturan"], r["metrik"])] = float(r["mean"])
    if r["pengaturan"] not in labs: labs.append(r["pengaturan"])
for l in labs:
    gg = lambda m: d[(l, m)]
    out.append(f"| {l} | {f(gg('DA_murid_justified_envy_%'))} / {f(gg('Boston_murid_justified_envy_%'))} | {f(gg('DA_pilihan1_%'))} / {f(gg('Boston_pilihan1_%'))} | {f(gg('DA_jujur_tidak_diterima_%_p50'))} / {f(gg('Boston_jujur_tidak_diterima_%_p50'))} | {f(gg('DA_manipulasi_populasi_%'))} [{f(gg('DA_manipulasi_populasi_ik_bawah'))}; {f(gg('DA_manipulasi_populasi_ik_atas'))}] | {f(gg('Boston_manipulasi_populasi_%'))} [{f(gg('Boston_manipulasi_populasi_ik_bawah'))}; {f(gg('Boston_manipulasi_populasi_ik_atas'))}] | {f(gg('DA_manipulasi_untung_%'))} / {f(gg('Boston_manipulasi_untung_%'))} |")
open(os.path.join(D, "tabel_naskah.md"), "w", encoding="utf-8").write("\n".join(out))
print("\n".join(out))
