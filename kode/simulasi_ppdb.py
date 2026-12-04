"""
Simulasi penempatan murid jalur domisili (eks-zonasi):
Gale-Shapley (Deferred Acceptance, DA) vs Boston Mechanism (Immediate Acceptance, IA).

Semua data bersifat sintetis (bukan data PPDB/SPMB riil). Lihat bagian Metode artikel.

Jalankan:  python simulasi_ppdb.py            (semua eksperimen)
           python simulasi_ppdb.py --cepat    (versi singkat untuk uji coba)
Keluaran: folder ../hasil (CSV, JSON ringkasan, dan gambar PNG).
"""

import argparse
import heapq
import json
import os
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "hasil")


# ---------------------------------------------------------------------------
# 1. Pembangkitan instans
# ---------------------------------------------------------------------------
def buat_instans(n, m, rng, rasio_kapasitas=0.95, luas_km=20.0,
                 bobot_jarak=1.0, bobot_mutu=6.0, sd_noise=1.5):
    """Membangkitkan n murid dan m sekolah di wilayah persegi luas_km x luas_km.

    - Prioritas sekolah: jarak domisili ke sekolah (lebih dekat = lebih tinggi),
      pemecah seri acak kecil.
    - Preferensi murid (utilitas sebenarnya): -bobot_jarak*jarak + bobot_mutu*mutu + noise.
      Mutu sekolah ~ U(0,1) sehingga sebagian sekolah menjadi 'favorit'.
    """
    pos_murid = rng.uniform(0, luas_km, size=(n, 2))
    pos_sek = rng.uniform(0, luas_km, size=(m, 2))
    jarak = np.sqrt(((pos_murid[:, None, :] - pos_sek[None, :, :]) ** 2).sum(-1))  # n x m (km)

    total = int(round(rasio_kapasitas * n))
    kap = np.full(m, total // m, dtype=int)
    kap[: total - kap.sum()] += 1

    mutu = rng.uniform(0, 1, size=m)
    util = -bobot_jarak * jarak + bobot_mutu * mutu[None, :] + rng.normal(0, sd_noise, size=(n, m))

    # skor prioritas: makin kecil makin diutamakan
    prioritas = jarak + rng.uniform(0, 1e-6, size=(n, m))
    return {"jarak": jarak, "kap": kap, "util": util, "prioritas": prioritas, "mutu": mutu}


def daftar_jujur(util, L):
    """L sekolah teratas menurut utilitas sebenarnya (urutan menurun)."""
    L = min(L, util.shape[1])
    idx = np.argpartition(-util, L - 1, axis=1)[:, :L]
    urut = np.take_along_axis(util, idx, axis=1).argsort(axis=1)[:, ::-1]
    return np.take_along_axis(idx, urut, axis=1)


def sekolah_aman(inst, jujur, mekanisme=None):
    """Sekolah 'aman' bagi murid i: jarak i ke s lebih kecil dari 'jarak batas' s, yaitu
    jarak murid terakhir yang diterima di s ketika semua murid jujur pada `mekanisme`
    (bawaan: Boston; versi revisi memakai mekanisme yang sedang berlaku).
    Analog dengan melihat jarak/nilai batas tahun sebelumnya. Sekolah yang tidak penuh
    dianggap aman bagi semua murid."""
    alg = boston if mekanisme is None else mekanisme
    hasil, _ = alg(jujur, inst["prioritas"], inst["kap"])
    m = len(inst["kap"])
    batas = np.full(m, np.inf)
    terisi = np.bincount(hasil[hasil >= 0], minlength=m)
    for s in range(m):
        if terisi[s] >= inst["kap"][s]:
            batas[s] = inst["prioritas"][hasil == s, s].max()
    return inst["prioritas"] < batas[None, :]


def daftar_tukar(jujur):
    """Manipulasi sederhana: menukar pilihan 1 dan 2."""
    d = jujur.copy()
    if d.shape[1] >= 2:
        d[:, [0, 1]] = d[:, [1, 0]]
    return d


def daftar_strategis(inst, jujur, aman):
    """Heuristik 'main aman': pilihan 1 = sekolah aman dengan utilitas tertinggi,
    lalu sisa daftar jujur (tanpa duplikasi), dipotong ke panjang L."""
    n, L = jujur.shape
    util = inst["util"]
    hasil = jujur.copy()
    u_aman = np.where(aman, util, -np.inf)
    terbaik = u_aman.argmax(axis=1)
    punya = np.isfinite(u_aman.max(axis=1))
    for i in np.nonzero(punya)[0]:
        s = terbaik[i]
        sisa = [x for x in jujur[i] if x != s]
        hasil[i] = [s] + sisa[: L - 1]
    return hasil


# ---------------------------------------------------------------------------
# 2. Algoritma
# ---------------------------------------------------------------------------
def deferred_acceptance(daftar, prioritas, kap):
    """Gale-Shapley sisi murid. O(n*L*log c). Mengembalikan (penempatan, jumlah_lamaran)."""
    n, L = daftar.shape
    m = len(kap)
    tampung = [[] for _ in range(m)]  # max-heap via (-skor, murid)
    ptr = np.zeros(n, dtype=int)
    hasil = np.full(n, -1, dtype=int)
    bebas = list(range(n))
    lamaran = 0
    while bebas:
        i = bebas.pop()
        if ptr[i] >= L:
            continue
        s = daftar[i, ptr[i]]
        ptr[i] += 1
        lamaran += 1
        skor = prioritas[i, s]
        h = tampung[s]
        if len(h) < kap[s]:
            heapq.heappush(h, (-skor, i))
            hasil[i] = s
        elif -h[0][0] > skor:  # murid i lebih diutamakan daripada yang terburuk
            _, j = heapq.heapreplace(h, (-skor, i))
            hasil[i] = s
            hasil[j] = -1
            bebas.append(j)
        else:
            bebas.append(i)
    return hasil, lamaran


def boston(daftar, prioritas, kap):
    """Immediate Acceptance. Putaran r: murid yang belum diterima melamar pilihan ke-r;
    penerimaan bersifat final. O(n*L*log n)."""
    n, L = daftar.shape
    sisa = kap.copy()
    hasil = np.full(n, -1, dtype=int)
    lamaran = 0
    for r in range(L):
        belum = np.nonzero(hasil == -1)[0]
        if belum.size == 0:
            break
        tujuan = daftar[belum, r]
        lamaran += belum.size
        skor = prioritas[belum, tujuan]
        urut = np.lexsort((skor, tujuan))  # kelompokkan per sekolah, lalu prioritas
        for k in urut:
            s = tujuan[k]
            if sisa[s] > 0:
                hasil[belum[k]] = s
                sisa[s] -= 1
    return hasil, lamaran


# ---------------------------------------------------------------------------
# 3. Metrik
# ---------------------------------------------------------------------------
def pasangan_pengganjal(hasil, daftar, prioritas, kap):
    """Jumlah blocking pair (justified envy) relatif terhadap daftar yang diajukan:
    murid i lebih memilih s (di daftarnya) daripada penempatannya, dan s masih punya kursi
    kosong atau menerima murid berprioritas lebih rendah dari i."""
    n, L = daftar.shape
    m = len(kap)
    terburuk = np.full(m, -np.inf)
    terisi = np.bincount(hasil[hasil >= 0], minlength=m)
    for i in np.nonzero(hasil >= 0)[0]:
        s = hasil[i]
        terburuk[s] = max(terburuk[s], prioritas[i, s])
    total = 0
    for i in range(n):
        for s in daftar[i]:
            if s == hasil[i]:
                break
            if terisi[s] < kap[s] or prioritas[i, s] < terburuk[s]:
                total += 1
    return total


def metrik(hasil, inst, daftar_jujur_):
    """Dinilai terhadap preferensi jujur (daftar_jujur_)."""
    n, L = daftar_jujur_.shape
    peringkat = np.full(n, L + 1, dtype=float)  # L+1 = tidak diterima di sekolah mana pun dalam daftar jujur
    cocok = daftar_jujur_ == hasil[:, None]
    ada = cocok.any(axis=1)
    peringkat[ada] = cocok[ada].argmax(axis=1) + 1
    tertempat = hasil >= 0
    jarak_tempuh = inst["jarak"][np.nonzero(tertempat)[0], hasil[tertempat]]
    return {
        "pilihan1_%": 100 * np.mean(peringkat == 1),
        "dalam_daftar_%": 100 * np.mean(ada),
        "tidak_tertempat_%": 100 * np.mean(~tertempat),
        "rerata_peringkat": float(peringkat[ada].mean()) if ada.any() else float("nan"),
        "rerata_jarak_km": float(jarak_tempuh.mean()),
    }


# ---------------------------------------------------------------------------
# 4. Eksperimen
# ---------------------------------------------------------------------------
def ringkas(daftar_nilai):
    a = np.array(daftar_nilai, dtype=float)
    return {"mean": float(a.mean()), "sd": float(a.std(ddof=1)) if len(a) > 1 else 0.0}


def eksperimen1(reps, n, m, L, seed0=1000):
    """Perbandingan utama dengan preferensi jujur."""
    data = {"DA": {}, "Boston": {}}
    for r in range(reps):
        rng = np.random.default_rng(seed0 + r)
        inst = buat_instans(n, m, rng)
        jujur = daftar_jujur(inst["util"], L)
        for nama, alg in (("DA", deferred_acceptance), ("Boston", boston)):
            t0 = time.perf_counter()
            hasil, lamaran = alg(jujur, inst["prioritas"], inst["kap"])
            dt = time.perf_counter() - t0
            mt = metrik(hasil, inst, jujur)
            mt["blocking_pair"] = pasangan_pengganjal(hasil, jujur, inst["prioritas"], inst["kap"])
            mt["waktu_s"] = dt
            mt["lamaran"] = lamaran
            for k, v in mt.items():
                data[nama].setdefault(k, []).append(v)
    return {alg: {k: ringkas(v) for k, v in d.items()} for alg, d in data.items()}


def eksperimen2(reps, n, m, L, fraksi, seed0=2000):
    """Sebagian murid memakai strategi 'main aman'. Dampak pada murid jujur vs strategis."""
    baris = []
    for p in fraksi:
        acc = {}
        for r in range(reps):
            rng = np.random.default_rng(seed0 + r)
            inst = buat_instans(n, m, rng)
            jujur = daftar_jujur(inst["util"], L)
            strat = daftar_strategis(inst, jujur, sekolah_aman(inst, jujur))
            pilih = rng.uniform(size=n) < p
            diajukan = np.where(pilih[:, None], strat, jujur)
            for nama, alg in (("DA", deferred_acceptance), ("Boston", boston)):
                hasil, _ = alg(diajukan, inst["prioritas"], inst["kap"])
                for grup, mask in (("jujur", ~pilih), ("strategis", pilih)):
                    if mask.sum() == 0:
                        continue
                    mt = metrik(hasil[mask], {"jarak": inst["jarak"][mask]}, jujur[mask])
                    for k in ("pilihan1_%", "tidak_tertempat_%", "rerata_jarak_km"):
                        acc.setdefault((nama, grup, k), []).append(mt[k])
                mt_all = metrik(hasil, inst, jujur)
                acc.setdefault((nama, "semua", "tidak_tertempat_%"), []).append(mt_all["tidak_tertempat_%"])
                acc.setdefault((nama, "semua", "blocking_pair_thd_jujur"), []).append(
                    pasangan_pengganjal(hasil, jujur, inst["prioritas"], inst["kap"]))
        for (nama, grup, k), v in acc.items():
            s = ringkas(v)
            baris.append({"fraksi_strategis": p, "algoritma": nama, "grup": grup,
                          "metrik": k, "mean": s["mean"], "sd": s["sd"]})
    return baris


def eksperimen3(reps, n, m, panjang_list, sampel, seed0=3000):
    """Uji manipulasi unilateral: murid sampel mengganti daftar jujurnya dengan
    daftar strategis sementara murid lain jujur. Dihitung berapa yang memperoleh
    sekolah dengan utilitas sebenarnya lebih tinggi."""
    keluaran = {}
    for L in panjang_list:
      for nama_strat in ("main_aman", "tukar_1_2"):
        for nama, alg in (("DA", deferred_acceptance), ("Boston", boston)):
            untung, rugi, diuji = 0, 0, 0
            for r in range(reps):
                rng = np.random.default_rng(seed0 + r)
                inst = buat_instans(n, m, rng)
                jujur = daftar_jujur(inst["util"], L)
                if nama_strat == "main_aman":
                    strat = daftar_strategis(inst, jujur, sekolah_aman(inst, jujur))
                else:
                    strat = daftar_tukar(jujur)
                dasar, _ = alg(jujur, inst["prioritas"], inst["kap"])
                kandidat = np.nonzero((strat != jujur).any(axis=1))[0]
                if kandidat.size == 0:
                    continue
                pilih = rng.choice(kandidat, size=min(sampel, kandidat.size), replace=False)
                u = inst["util"]
                for i in pilih:
                    d = jujur.copy()
                    d[i] = strat[i]
                    baru, _ = alg(d, inst["prioritas"], inst["kap"])
                    u_lama = u[i, dasar[i]] if dasar[i] >= 0 else -np.inf
                    u_baru = u[i, baru[i]] if baru[i] >= 0 else -np.inf
                    diuji += 1
                    if u_baru > u_lama + 1e-12:
                        untung += 1
                    elif u_baru < u_lama - 1e-12:
                        rugi += 1
            keluaran[f"{nama}_L{L}_{nama_strat}"] = {"diuji": diuji, "untung": untung, "rugi": rugi,
                                        "untung_%": 100 * untung / max(diuji, 1)}
    return keluaran


def eksperimen4(reps, ukuran, L, seed0=4000):
    """Skalabilitas waktu eksekusi; m = n/200."""
    baris = []
    for n in ukuran:
        m = max(5, n // 200)
        for r in range(reps):
            rng = np.random.default_rng(seed0 + r)
            inst = buat_instans(n, m, rng)
            jujur = daftar_jujur(inst["util"], L)
            for nama, alg in (("DA", deferred_acceptance), ("Boston", boston)):
                t0 = time.perf_counter()
                _, lamaran = alg(jujur, inst["prioritas"], inst["kap"])
                baris.append({"n": n, "m": m, "algoritma": nama, "ulangan": r,
                              "waktu_s": time.perf_counter() - t0, "lamaran": lamaran})
    return baris


# ---------------------------------------------------------------------------
# 5. Gambar
# ---------------------------------------------------------------------------
def gambar(e2, e4):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    warna = {"DA": "#1b6ca8", "Boston": "#d1495b"}

    # Gambar 1: waktu eksekusi
    fig, ax = plt.subplots(figsize=(6, 4))
    for alg in ("DA", "Boston"):
        ns = sorted({b["n"] for b in e4})
        mean = [np.mean([b["waktu_s"] for b in e4 if b["n"] == n and b["algoritma"] == alg]) for n in ns]
        ax.plot(ns, mean, "o-", color=warna[alg], label="Deferred Acceptance" if alg == "DA" else "Boston")
    ax.set_xlabel("Jumlah murid (n)")
    ax.set_ylabel("Waktu eksekusi rata-rata (detik)")
    ax.grid(alpha=0.3)
    ax.legend()
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "gambar1_waktu_eksekusi.png"), dpi=200)
    plt.close(fig)

    # Gambar 2: murid jujur yang tidak tertempat vs fraksi strategis
    fig, ax = plt.subplots(figsize=(6, 4))
    for alg in ("DA", "Boston"):
        rows = [b for b in e2 if b["algoritma"] == alg and b["grup"] == "jujur"
                and b["metrik"] == "tidak_tertempat_%"]
        rows.sort(key=lambda b: b["fraksi_strategis"])
        ax.errorbar([100 * b["fraksi_strategis"] for b in rows], [b["mean"] for b in rows],
                    yerr=[b["sd"] for b in rows], fmt="o-", capsize=3, color=warna[alg],
                    label="Deferred Acceptance" if alg == "DA" else "Boston")
    ax.set_xlabel("Murid yang memakai strategi 'main aman' (%)")
    ax.set_ylabel("Murid jujur tidak tertempat (%)")
    ax.grid(alpha=0.3)
    ax.legend()
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "gambar2_dampak_strategi.png"), dpi=200)
    plt.close(fig)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cepat", action="store_true")
    a = ap.parse_args()
    os.makedirs(OUT, exist_ok=True)

    if a.cepat:
        cfg = dict(reps=3, n=2000, m=10, L=3, fraksi=[0, 0.5, 1.0], reps3=1, sampel=30,
                   ukuran=[1000, 2000], reps4=2)
    else:
        cfg = dict(reps=30, n=10000, m=50, L=3, fraksi=[0, 0.25, 0.5, 0.75], reps3=5, sampel=60,
                   ukuran=[1000, 2000, 5000, 10000, 20000, 50000], reps4=5)

    t0 = time.time()
    e1 = eksperimen1(cfg["reps"], cfg["n"], cfg["m"], cfg["L"])
    print("E1 selesai", round(time.time() - t0, 1), "s")
    e2 = eksperimen2(cfg["reps"], cfg["n"], cfg["m"], cfg["L"], cfg["fraksi"])
    print("E2 selesai", round(time.time() - t0, 1), "s")
    n3, m3 = (2000, 10) if a.cepat else (3000, 15)
    e3 = eksperimen3(cfg["reps3"], n3, m3, [cfg["L"], m3], cfg["sampel"])
    print("E3 selesai", round(time.time() - t0, 1), "s")
    e4 = eksperimen4(cfg["reps4"], cfg["ukuran"], cfg["L"])
    print("E4 selesai", round(time.time() - t0, 1), "s")

    ringkasan = {"konfigurasi": cfg, "n3_m3": [n3, m3], "E1": e1, "E3": e3}
    with open(os.path.join(OUT, "ringkasan.json"), "w", encoding="utf-8") as f:
        json.dump(ringkasan, f, indent=2, ensure_ascii=False)
    import csv
    for nama, rows in (("E2_strategi.csv", e2), ("E4_skalabilitas.csv", e4)):
        with open(os.path.join(OUT, nama), "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
            w.writeheader()
            w.writerows(rows)
    gambar(e2, e4)
    print(json.dumps(ringkasan, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
