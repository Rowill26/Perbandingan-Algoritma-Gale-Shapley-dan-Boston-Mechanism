"""
Uji kebenaran implementasi DA dan Boston terhadap implementasi acuan yang ditulis
terpisah dengan cara paling sederhana (tanpa heap, tanpa vektorisasi), pada instans kecil.

Jalankan: python uji_algoritma.py
"""
import itertools

import numpy as np

from simulasi_ppdb import (boston, buat_instans, daftar_jujur, daftar_strategis,
                           deferred_acceptance, pasangan_pengganjal, sekolah_aman)


def da_acuan(daftar, prioritas, kap):
    """DA versi naif: tiap putaran semua murid bebas melamar, sekolah menyaring ulang."""
    n, L = daftar.shape
    ptr = [0] * n
    diterima = {s: [] for s in range(len(kap))}
    while True:
        pelamar = {}
        for i in range(n):
            if any(i in v for v in diterima.values()) or ptr[i] >= L:
                continue
            s = int(daftar[i, ptr[i]])
            ptr[i] += 1
            pelamar.setdefault(s, []).append(i)
        if not pelamar:
            break
        for s, baru in pelamar.items():
            semua = diterima[s] + baru
            semua.sort(key=lambda i: prioritas[i, s])
            diterima[s] = semua[: kap[s]]
    hasil = np.full(n, -1)
    for s, v in diterima.items():
        for i in v:
            hasil[i] = s
    return hasil


def boston_acuan(daftar, prioritas, kap):
    n, L = daftar.shape
    sisa = list(kap)
    hasil = np.full(n, -1)
    for r in range(L):
        for s in range(len(kap)):
            pel = [i for i in range(n) if hasil[i] == -1 and daftar[i, r] == s]
            pel.sort(key=lambda i: prioritas[i, s])
            for i in pel[: sisa[s]]:
                hasil[i] = s
            sisa[s] -= min(sisa[s], len(pel))
    return hasil


def blocking_brute(hasil, daftar, prioritas, kap):
    n = len(hasil)
    total = 0
    for i in range(n):
        for s in daftar[i]:
            if s == hasil[i]:
                break
            penghuni = [j for j in range(n) if hasil[j] == s]
            if len(penghuni) < kap[s] or any(prioritas[i, s] < prioritas[j, s] for j in penghuni):
                total += 1
    return total


def stabil_terbaik_brute(daftar, prioritas, kap):
    """Untuk instans sangat kecil: cari semua penempatan stabil dan pastikan DA paling baik
    bagi setiap murid (student-optimal)."""
    n, L = daftar.shape
    opsi = [list(daftar[i]) + [-1] for i in range(n)]
    stabil = []
    for comb in itertools.product(*opsi):
        h = np.array(comb)
        if any((h == s).sum() > kap[s] for s in range(len(kap))):
            continue
        if blocking_brute(h, daftar, prioritas, kap) == 0:
            stabil.append(h)
    return stabil


def peringkat(daftar_i, s):
    lst = list(daftar_i)
    return lst.index(s) if s in lst else len(lst)


def main():
    gagal = 0
    # 1) Kesamaan dengan implementasi acuan + perhitungan blocking pair
    for seed in range(200):
        rng = np.random.default_rng(seed)
        n, m = int(rng.integers(5, 40)), int(rng.integers(2, 6))
        inst = buat_instans(n, m, rng)
        L = int(rng.integers(1, m + 1))
        d = daftar_jujur(inst["util"], L)
        if np.any(rng.uniform(size=1) < 0.5):
            d = daftar_strategis(inst, d, sekolah_aman(inst, d))
        h_da, _ = deferred_acceptance(d, inst["prioritas"], inst["kap"])
        h_b, _ = boston(d, inst["prioritas"], inst["kap"])
        if not np.array_equal(h_da, da_acuan(d, inst["prioritas"], inst["kap"])):
            gagal += 1; print("DA beda dari acuan, seed", seed)
        if not np.array_equal(h_b, boston_acuan(d, inst["prioritas"], inst["kap"])):
            gagal += 1; print("Boston beda dari acuan, seed", seed)
        for h in (h_da, h_b):
            if pasangan_pengganjal(h, d, inst["prioritas"], inst["kap"]) != blocking_brute(h, d, inst["prioritas"], inst["kap"]):
                gagal += 1; print("hitung blocking pair beda, seed", seed)
        if pasangan_pengganjal(h_da, d, inst["prioritas"], inst["kap"]) != 0:
            gagal += 1; print("DA tidak stabil, seed", seed)
        for h in (h_da, h_b):
            if any((h == s).sum() > inst["kap"][s] for s in range(m)):
                gagal += 1; print("kuota terlampaui, seed", seed)
    # 2) DA = penempatan stabil terbaik bagi murid (instans sangat kecil)
    for seed in range(100):
        rng = np.random.default_rng(10_000 + seed)
        inst = buat_instans(6, 3, rng)
        d = daftar_jujur(inst["util"], 3)
        h_da, _ = deferred_acceptance(d, inst["prioritas"], inst["kap"])
        for h in stabil_terbaik_brute(d, inst["prioritas"], inst["kap"]):
            if any(peringkat(d[i], h[i]) < peringkat(d[i], h_da[i]) for i in range(6)):
                gagal += 1; print("DA bukan student-optimal, seed", seed); break
    print("SEMUA UJI LULUS" if gagal == 0 else f"{gagal} UJI GAGAL")


if __name__ == "__main__":
    main()
