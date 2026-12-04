"""
Eksperimen revisi (putaran 1) untuk menjawab roadmap reviewer.

Perubahan utama dibanding simulasi_ppdb.py:
- Strategi "main aman" memakai jarak batas dari mekanisme yang sedang berlaku (RM-02);
  skenario lama (jarak batas Boston untuk kedua mekanisme) tetap dihitung sebagai pembanding.
- E1 dan E2 memakai instans yang sama (seed 1000+r) (RM-16).
- Metrik tambahan: murid dengan justified envy, kursi kosong, rerata utilitas,
  jarak pada murid yang tertempat di kedua mekanisme (RM-06, RM-07, RM-11, RM-28).
- Uji manipulasi: 30 instans, interval bootstrap per instans, kolom untung/rugi/sama (RM-13, RM-15).
- Waktu: median 3 pengukuran, waktu per lamaran, sapuan kuota c dengan n tetap (RM-04, RM-24).
- Sensitivitas: L = 1..5 (RM-12).
- Distribusi menurut kuintil jarak ke sekolah bermutu tinggi (RM-10).

Jalankan: python simulasi_revisi.py      -> ../hasil/revisi/
"""
import csv
import json
import os
import platform
import time

import numpy as np

from simulasi_ppdb import (boston, buat_instans, daftar_jujur, daftar_strategis,
                           daftar_tukar, deferred_acceptance, pasangan_pengganjal,
                           sekolah_aman)

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "hasil", "revisi")
ALG = {"DA": deferred_acceptance, "Boston": boston}
T29 = 2.045  # t(0,975; df = 29)


# ---------------------------------------------------------------- utilitas statistik
def ms(v):
    a = np.asarray(v, dtype=float)
    return {"mean": float(a.mean()), "sd": float(a.std(ddof=1)) if a.size > 1 else 0.0}


def selisih_berpasangan(a, b):
    """Rerata selisih a-b dan IK 95% (t, df = n-1; dipakai untuk n = 30)."""
    d = np.asarray(a, float) - np.asarray(b, float)
    se = d.std(ddof=1) / np.sqrt(d.size)
    return {"mean": float(d.mean()), "ik95": [float(d.mean() - T29 * se), float(d.mean() + T29 * se)]}


def bootstrap_rasio(untung, diuji, B=2000, seed=0):
    """IK 95% persentil untuk sum(untung)/sum(diuji), resampling instans (klaster)."""
    u, d = np.asarray(untung, float), np.asarray(diuji, float)
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, u.size, size=(B, u.size))
    r = u[idx].sum(1) / np.maximum(d[idx].sum(1), 1)
    return [float(100 * np.percentile(r, 2.5)), float(100 * np.percentile(r, 97.5))]


# ---------------------------------------------------------------- strategi
def daftar_aman_akhir(inst, jujur, aman):
    """Sekolah aman dengan utilitas tertinggi menggantikan pilihan terakhir
    (jika belum ada di daftar). Pada DA, bentuk ini tidak pernah mengorbankan pilihan atas."""
    util = inst["util"]
    hasil = jujur.copy()
    u_aman = np.where(aman, util, -np.inf)
    terbaik = u_aman.argmax(axis=1)
    punya = np.isfinite(u_aman.max(axis=1))
    for i in np.nonzero(punya)[0]:
        if terbaik[i] not in jujur[i]:
            hasil[i, -1] = terbaik[i]
    return hasil


def strategi_terbaik(nama, inst, jujur):
    """Strategi 'main aman' dalam bentuk yang sesuai mekanismenya, memakai jarak batas
    mekanisme itu sendiri: DA -> aman di pilihan terakhir; Boston -> aman di pilihan pertama."""
    alg = ALG[nama]
    aman = sekolah_aman(inst, jujur, alg)
    if nama == "DA":
        return daftar_aman_akhir(inst, jujur, aman)
    return daftar_strategis(inst, jujur, aman)


def bootstrap_rerata(v, B=2000, seed=0):
    a = np.asarray(v, float)
    rng = np.random.default_rng(seed)
    m = a[rng.integers(0, a.size, size=(B, a.size))].mean(1)
    return [float(np.percentile(m, 2.5)), float(np.percentile(m, 97.5))]


# ---------------------------------------------------------------- metrik
def murid_iri(hasil, daftar, prioritas, kap):
    """(jumlah murid dengan justified envy berbasis prioritas,
        jumlah murid yang hanya terhalang kursi kosong)."""
    n, _ = daftar.shape
    m = len(kap)
    terburuk = np.full(m, -np.inf)
    ok = hasil >= 0
    np.maximum.at(terburuk, hasil[ok], prioritas[np.nonzero(ok)[0], hasil[ok]])
    terisi = np.bincount(hasil[ok], minlength=m)
    iri = sisa = 0
    for i in range(n):
        a = b = False
        for s in daftar[i]:
            if s == hasil[i]:
                break
            if terisi[s] < kap[s]:
                b = True
            elif prioritas[i, s] < terburuk[s]:
                a = True
        iri += a
        sisa += b and not a
    return iri, sisa


def ringkas_hasil(hasil, inst, jujur, mask=None):
    if mask is None:
        mask = np.ones(len(hasil), bool)
    h, d = hasil[mask], jujur[mask]
    L = d.shape[1]
    cocok = d == h[:, None]
    ada = cocok.any(1)
    pk = np.where(ada, cocok.argmax(1) + 1, L + 1)
    ok = h >= 0
    idx = np.nonzero(mask)[0]
    u = inst["util"][idx[ok], h[ok]]
    return {
        "pilihan1_%": 100 * np.mean(pk == 1),
        "dalam_daftar_%": 100 * np.mean(ada),
        "tidak_diterima_%": 100 * np.mean(~ok),
        "rerata_peringkat": float(pk[ada].mean()) if ada.any() else float("nan"),
        "rerata_utilitas_tertempat": float(u.mean()) if u.size else float("nan"),
    }


# ---------------------------------------------------------------- E1 + E2 (instans sama)
def e1_e2(reps=30, n=10000, m=50, L=3, fraksi=(0.0, 0.25, 0.5, 0.75), seed0=1000):
    e1 = {k: {} for k in ALG}
    e2 = []
    pasangan = {}  # untuk IK selisih berpasangan
    distribusi = {}
    for r in range(reps):
        rng = np.random.default_rng(seed0 + r)
        inst = buat_instans(n, m, rng)
        jujur = daftar_jujur(inst["util"], L)
        pr, kap = inst["prioritas"], inst["kap"]
        # --- E1: semua jujur
        h_all = {}
        for nama, alg in ALG.items():
            h, lam = alg(jujur, pr, kap)
            h_all[nama] = h
            mt = ringkas_hasil(h, inst, jujur)
            mt["blocking_pair"] = pasangan_pengganjal(h, jujur, pr, kap)
            iri, sisa = murid_iri(h, jujur, pr, kap)
            mt["murid_justified_envy_%"] = 100 * iri / n
            mt["murid_terhalang_kursi_kosong_%"] = 100 * sisa / n
            mt["kursi_kosong_%"] = 100 * (kap.sum() - (h >= 0).sum()) / kap.sum()
            mt["lamaran"] = lam
            for k, v in mt.items():
                e1[nama].setdefault(k, []).append(v)
        both = (h_all["DA"] >= 0) & (h_all["Boston"] >= 0)
        for nama in ALG:
            h = h_all[nama]
            e1[nama].setdefault("rerata_jarak_km_murid_sama", []).append(
                float(inst["jarak"][np.nonzero(both)[0], h[both]].mean()))
        # --- E2: fraksi strategis, dua skenario
        #   "terbaik": jarak batas dari mekanisme yang berlaku + bentuk strategi terbaiknya
        #              (DA: sekolah aman di pilihan terakhir; Boston: di pilihan pertama)
        #   "lintas" : jarak batas Boston + sekolah aman di pilihan pertama untuk kedua mekanisme
        u_pilih = rng.uniform(size=n)
        strat = {nama: strategi_terbaik(nama, inst, jujur) for nama in ALG}
        strat_lintas = daftar_strategis(inst, jujur, sekolah_aman(inst, jujur, boston))
        for p in fraksi:
            pilih = u_pilih < p
            for info in ("terbaik", "lintas"):
                for nama, alg in ALG.items():
                    s = strat[nama] if info == "terbaik" else strat_lintas
                    diajukan = np.where(pilih[:, None], s, jujur)
                    h, _ = alg(diajukan, pr, kap)
                    row = {"rep": r, "fraksi": p, "info": info, "algoritma": nama}
                    for grup, msk in (("jujur", ~pilih), ("strategis", pilih), ("semua", None)):
                        if msk is not None and msk.sum() == 0:
                            continue
                        mt = ringkas_hasil(h, inst, jujur, msk)
                        for k, v in mt.items():
                            row[f"{grup}:{k}"] = v
                    row["semua:blocking_pair_thd_jujur"] = pasangan_pengganjal(h, jujur, pr, kap)
                    row["semua:kursi_kosong_%"] = 100 * (kap.sum() - (h >= 0).sum()) / kap.sum()
                    e2.append(row)
                    if info == "terbaik":
                        pasangan.setdefault((p, nama), []).append(row["jujur:tidak_diterima_%"])
                    # --- E6 distribusi murid jujur (skenario terbaik, fraksi 0 dan 0,5)
                    if info == "terbaik" and p in (0.0, 0.5):
                        e6_tambah(distribusi, p, nama, h, inst, ~pilih)
    ringkas_e1 = {nama: {k: ms(v) for k, v in d.items()} for nama, d in e1.items()}
    ik = {str(p): selisih_berpasangan(pasangan[(p, "Boston")], pasangan[(p, "DA")])
          for p in fraksi}
    return ringkas_e1, e2, ik, distribusi


def e6_tambah(acc, p, nama, h, inst, jujur_mask, ambang_mutu=0.8):
    """Kuintil jarak murid ke sekolah bermutu tinggi (q >= kuantil 0,8) terdekat.
    Kuintil dihitung atas semua murid; metrik dihitung hanya atas murid jujur."""
    q = inst["mutu"]
    tinggi = q >= np.quantile(q, ambang_mutu)
    dmin = inst["jarak"][:, tinggi].min(1)
    kuint = np.searchsorted(np.quantile(dmin, [0.2, 0.4, 0.6, 0.8]), dmin)
    for k in range(5):
        msk = (kuint == k) & jujur_mask
        hk = h[msk]
        ok = hk >= 0
        acc.setdefault((p, nama, k, "diterima_%"), []).append(100 * ok.mean())
        acc.setdefault((p, nama, k, "rerata_mutu_sekolah"), []).append(
            float(q[hk[ok]].mean()) if ok.any() else float("nan"))
        acc.setdefault((p, nama, k, "di_sekolah_mutu_tinggi_%"), []).append(
            100 * np.mean(ok & tinggi[np.where(ok, hk, 0)]))


def e6_distribusi(acc):
    out = []
    for (p, nama, k, met), v in sorted(acc.items()):
        s = ms(v)
        out.append({"fraksi": p, "algoritma": nama, "kuintil_jarak": k + 1, "metrik": met,
                    "mean": s["mean"], "sd": s["sd"]})
    return out


# ---------------------------------------------------------------- E3 manipulasi individual
def e3(n=3000, m=15, inst_n=30, sampel=20, Ls=(3, 15), seed0=3000):
    out = {}
    for L in Ls:
        for strat_nama in ("aman_awal", "aman_akhir", "tukar_1_2"):
            for nama, alg in ALG.items():
                untung, rugi, sama, diuji, kand_frac = [], [], [], [], []
                for r in range(inst_n):
                    rng = np.random.default_rng(seed0 + r)
                    inst = buat_instans(n, m, rng)
                    jujur = daftar_jujur(inst["util"], L)
                    if strat_nama == "aman_awal":
                        st = daftar_strategis(inst, jujur, sekolah_aman(inst, jujur, alg))
                    elif strat_nama == "aman_akhir":
                        st = daftar_aman_akhir(inst, jujur, sekolah_aman(inst, jujur, alg))
                    else:
                        st = daftar_tukar(jujur)
                    dasar, _ = alg(jujur, inst["prioritas"], inst["kap"])
                    kand = np.nonzero((st != jujur).any(1))[0]
                    kand_frac.append(kand.size / n)
                    pilih = rng.choice(kand, size=min(sampel, kand.size), replace=False) if kand.size else []
                    u_, r_, s_ = 0, 0, 0
                    U = inst["util"]
                    for i in pilih:
                        d = jujur.copy(); d[i] = st[i]
                        baru, _ = alg(d, inst["prioritas"], inst["kap"])
                        ul = U[i, dasar[i]] if dasar[i] >= 0 else -np.inf
                        ub = U[i, baru[i]] if baru[i] >= 0 else -np.inf
                        if ub > ul + 1e-12: u_ += 1
                        elif ub < ul - 1e-12: r_ += 1
                        else: s_ += 1
                    untung.append(u_); rugi.append(r_); sama.append(s_); diuji.append(len(pilih))
                D = sum(diuji)
                kf = float(np.mean(kand_frac))
                pop = [100 * k * u / d for k, u, d in zip(kand_frac, untung, diuji) if d > 0]
                out[f"{nama}_L{L}_{strat_nama}"] = {
                    "untung_%_populasi": float(np.mean(pop)) if pop else 0.0,
                    "untung_%_populasi_ik95": bootstrap_rerata(pop) if pop else [0.0, 0.0],
                    "diuji": D, "untung": sum(untung), "rugi": sum(rugi), "sama": sum(sama),
                    "untung_%": 100 * sum(untung) / max(D, 1),
                    "untung_ik95": bootstrap_rasio(untung, diuji),
                    "rugi_%": 100 * sum(rugi) / max(D, 1),
                    "kandidat_%_murid": 100 * kf,
                    "untung_%_semua_murid_perkiraan": 100 * kf * sum(untung) / max(D, 1),
                }
    return out


# ---------------------------------------------------------------- E4 waktu
def ukur_waktu(alg, d, pr, kap, ulang=3):
    t = []
    for _ in range(ulang):
        t0 = time.perf_counter()
        _, lam = alg(d, pr, kap)
        t.append(time.perf_counter() - t0)
    return float(np.median(t)), lam


def e4(ukuran=(1000, 2000, 5000, 10000, 20000, 50000), reps=5, L=3, seed0=4000):
    rows = []
    for n in ukuran:
        m = max(5, n // 200)
        for r in range(reps):
            inst = buat_instans(n, m, np.random.default_rng(seed0 + r))
            d = daftar_jujur(inst["util"], L)
            for nama, alg in ALG.items():
                t, lam = ukur_waktu(alg, d, inst["prioritas"], inst["kap"])
                rows.append({"sapuan": "n", "n": n, "m": m, "c": int(inst["kap"].mean()),
                             "algoritma": nama, "ulangan": r, "waktu_s": t, "lamaran": lam,
                             "lamaran_per_murid": lam / n, "mikrodetik_per_lamaran": 1e6 * t / lam})
    n = 20000
    for c in (25, 50, 100, 200, 400, 800):
        m = max(2, int(round(0.95 * n / c)))
        for r in range(reps):
            inst = buat_instans(n, m, np.random.default_rng(seed0 + 100 + r))
            d = daftar_jujur(inst["util"], L)
            for nama, alg in ALG.items():
                t, lam = ukur_waktu(alg, d, inst["prioritas"], inst["kap"])
                rows.append({"sapuan": "c", "n": n, "m": m, "c": int(inst["kap"].mean()),
                             "algoritma": nama, "ulangan": r, "waktu_s": t, "lamaran": lam,
                             "lamaran_per_murid": lam / n, "mikrodetik_per_lamaran": 1e6 * t / lam})
    return rows


# ---------------------------------------------------------------- E5 sensitivitas
DASAR = {"rasio_kapasitas": 0.95, "bobot_mutu": 6.0, "sd_noise": 1.5, "L": 3}
VARIASI = {"rasio_kapasitas": [0.8, 0.95, 1.1], "bobot_mutu": [0.0, 3.0, 6.0, 12.0],
           "sd_noise": [0.5, 1.5, 3.0], "L": [1, 2, 3, 4, 5]}


def e5(reps=10, n=5000, m=25, n3=3000, m3=15, inst3=30, sampel3=10, seed=5000):
    rows = []
    for pn, nilai in VARIASI.items():
        for v in nilai:
            p = dict(DASAR); p[pn] = v
            if pn != "L" and v == DASAR[pn] and pn != "rasio_kapasitas":
                continue  # baris dasar cukup dihitung sekali (di kelompok kapasitas)
            mk = lambda nn, mm, rng: buat_instans(nn, mm, rng, rasio_kapasitas=p["rasio_kapasitas"],
                                                  bobot_mutu=p["bobot_mutu"], sd_noise=p["sd_noise"])
            acc = {}
            for r in range(reps):
                rng = np.random.default_rng(seed + r)
                inst = mk(n, m, rng)
                jujur = daftar_jujur(inst["util"], p["L"])
                pilih = rng.uniform(size=n) < 0.5
                for nama, alg in ALG.items():
                    h, _ = alg(jujur, inst["prioritas"], inst["kap"])
                    iri, _ = murid_iri(h, jujur, inst["prioritas"], inst["kap"])
                    acc.setdefault(f"{nama}_murid_justified_envy_%", []).append(100 * iri / n)
                    acc.setdefault(f"{nama}_pilihan1_%", []).append(ringkas_hasil(h, inst, jujur)["pilihan1_%"])
                    st = strategi_terbaik(nama, inst, jujur)
                    h2, _ = alg(np.where(pilih[:, None], st, jujur), inst["prioritas"], inst["kap"])
                    acc.setdefault(f"{nama}_jujur_tidak_diterima_%_p50", []).append(100 * np.mean(h2[~pilih] < 0))
            for nama, alg in ALG.items():
                untung, diuji, kf = [], [], []
                for r in range(inst3):
                    rng = np.random.default_rng(seed + 100 + r)
                    inst = mk(n3, m3, rng)
                    jujur = daftar_jujur(inst["util"], p["L"])
                    st = strategi_terbaik(nama, inst, jujur)
                    dasar, _ = alg(jujur, inst["prioritas"], inst["kap"])
                    kand = np.nonzero((st != jujur).any(1))[0]
                    kf.append(kand.size / n3)
                    u_ = 0
                    sel = rng.choice(kand, size=min(sampel3, kand.size), replace=False) if kand.size else []
                    for i in sel:
                        d = jujur.copy(); d[i] = st[i]
                        baru, _ = alg(d, inst["prioritas"], inst["kap"])
                        ul = inst["util"][i, dasar[i]] if dasar[i] >= 0 else -np.inf
                        ub = inst["util"][i, baru[i]] if baru[i] >= 0 else -np.inf
                        u_ += ub > ul + 1e-12
                    untung.append(u_); diuji.append(len(sel))
                acc[f"{nama}_manipulasi_untung_%"] = [100 * sum(untung) / max(sum(diuji), 1)]
                lo, hi = bootstrap_rasio(untung, diuji)
                acc[f"{nama}_manipulasi_ik_bawah"] = [lo]
                acc[f"{nama}_manipulasi_ik_atas"] = [hi]
                acc[f"{nama}_manipulasi_diuji"] = [sum(diuji)]
                pop = [100 * k * u / d for k, u, d in zip(kf, untung, diuji) if d > 0]
                acc[f"{nama}_manipulasi_populasi_%"] = [float(np.mean(pop)) if pop else 0.0]
                plo, phi = bootstrap_rerata(pop) if pop else (0.0, 0.0)
                acc[f"{nama}_manipulasi_populasi_ik_bawah"] = [plo]
                acc[f"{nama}_manipulasi_populasi_ik_atas"] = [phi]
            label = "dasar" if (pn == "rasio_kapasitas" and v == 0.95) else f"{pn}={v}"
            for k, vals in acc.items():
                s = ms(vals)
                rows.append({"pengaturan": label, "metrik": k, "mean": s["mean"], "sd": s["sd"]})
            print("  E5", label, "selesai")
    return rows


# ---------------------------------------------------------------- utama
def tulis_csv(nama, rows):
    with open(os.path.join(OUT, nama), "w", newline="", encoding="utf-8") as f:
        keys = []
        for r in rows:
            for k in r:
                if k not in keys:
                    keys.append(k)
        w = csv.DictWriter(f, fieldnames=keys)
        w.writeheader(); w.writerows(rows)


def main():
    os.makedirs(OUT, exist_ok=True)
    t0 = time.time()
    r_e1, r_e2, ik_e2, dist = e1_e2(); print("E1+E2", round(time.time() - t0), "s")
    r_e6 = e6_distribusi(dist); del dist; print("E6", round(time.time() - t0), "s")
    r_e3 = e3(); print("E3", round(time.time() - t0), "s")
    r_e4 = e4(); print("E4", round(time.time() - t0), "s")
    r_e5 = e5(); print("E5", round(time.time() - t0), "s")
    meta = {"python": platform.python_version(), "numpy": np.__version__,
            "platform": platform.platform(), "prosesor": platform.processor()}
    with open(os.path.join(OUT, "ringkasan_revisi.json"), "w", encoding="utf-8") as f:
        json.dump({"meta": meta, "E1": r_e1, "E2_ik_selisih_jujur_tidak_diterima_Boston_minus_DA_strategi_terbaik": ik_e2,
                   "E3": r_e3}, f, indent=2, ensure_ascii=False)
    tulis_csv("E2_strategi.csv", r_e2)
    tulis_csv("E4_waktu.csv", r_e4)
    tulis_csv("E5_sensitivitas.csv", r_e5)
    tulis_csv("E6_distribusi.csv", r_e6)
    print("selesai", round(time.time() - t0), "s")


if __name__ == "__main__":
    main()
