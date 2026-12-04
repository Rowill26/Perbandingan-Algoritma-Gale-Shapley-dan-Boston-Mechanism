"""
Analisis sensitivitas (E5): apakah kesimpulan utama bertahan jika parameter sintetis diubah?
Satu parameter diubah dalam satu waktu; parameter lain tetap pada nilai dasar.

Nilai dasar: rasio_kapasitas=0.95, bobot_mutu=6, sd_noise=1.5, L=3.

Jalankan: python sensitivitas.py   -> ../hasil/E5_sensitivitas.csv
"""
import csv
import os
import time

import numpy as np

from simulasi_ppdb import (OUT, boston, buat_instans, daftar_jujur, daftar_strategis,
                           deferred_acceptance, metrik, pasangan_pengganjal, sekolah_aman)

DASAR = {"rasio_kapasitas": 0.95, "bobot_mutu": 6.0, "sd_noise": 1.5, "L": 3}
VARIASI = {
    "rasio_kapasitas": [0.8, 0.95, 1.1],
    "bobot_mutu": [0.0, 3.0, 6.0, 12.0],
    "sd_noise": [0.5, 1.5, 3.0],
    "L": [1, 3, 5],
}

N, M, REPS = 5000, 25, 10            # pengukuran agregat
N3, M3, REPS3, SAMPEL3 = 3000, 15, 3, 40   # uji manipulasi individual
SEED = 5000


def instans(param, n, m, rng):
    return buat_instans(n, m, rng, rasio_kapasitas=param["rasio_kapasitas"],
                        bobot_mutu=param["bobot_mutu"], sd_noise=param["sd_noise"])


def ukur(param):
    L = param["L"]
    acc = {}
    for r in range(REPS):
        rng = np.random.default_rng(SEED + r)
        inst = instans(param, N, M, rng)
        jujur = daftar_jujur(inst["util"], L)
        # (a) semua jujur
        for nama, alg in (("DA", deferred_acceptance), ("Boston", boston)):
            h, _ = alg(jujur, inst["prioritas"], inst["kap"])
            acc.setdefault(f"{nama}_blocking", []).append(
                pasangan_pengganjal(h, jujur, inst["prioritas"], inst["kap"]))
            acc.setdefault(f"{nama}_pilihan1_%", []).append(metrik(h, inst, jujur)["pilihan1_%"])
        # (b) 50% murid strategis: murid jujur yang tidak tertempat
        strat = daftar_strategis(inst, jujur, sekolah_aman(inst, jujur))
        pilih = rng.uniform(size=N) < 0.5
        diajukan = np.where(pilih[:, None], strat, jujur)
        for nama, alg in (("DA", deferred_acceptance), ("Boston", boston)):
            h, _ = alg(diajukan, inst["prioritas"], inst["kap"])
            acc.setdefault(f"{nama}_jujur_tidak_tertempat_%_p50", []).append(100 * np.mean(h[~pilih] < 0))
    # (c) uji manipulasi individual (strategi main aman)
    for nama, alg in (("DA", deferred_acceptance), ("Boston", boston)):
        untung = diuji = 0
        for r in range(REPS3):
            rng = np.random.default_rng(SEED + 100 + r)
            inst = instans(param, N3, M3, rng)
            jujur = daftar_jujur(inst["util"], L)
            strat = daftar_strategis(inst, jujur, sekolah_aman(inst, jujur))
            dasar, _ = alg(jujur, inst["prioritas"], inst["kap"])
            kand = np.nonzero((strat != jujur).any(axis=1))[0]
            if kand.size == 0:
                continue
            for i in rng.choice(kand, size=min(SAMPEL3, kand.size), replace=False):
                d = jujur.copy(); d[i] = strat[i]
                baru, _ = alg(d, inst["prioritas"], inst["kap"])
                u = inst["util"]
                ul = u[i, dasar[i]] if dasar[i] >= 0 else -np.inf
                ub = u[i, baru[i]] if baru[i] >= 0 else -np.inf
                diuji += 1
                untung += ub > ul + 1e-12
        acc[f"{nama}_manipulasi_untung_%"] = [100 * untung / max(diuji, 1)]
        acc[f"{nama}_manipulasi_diuji"] = [diuji]
    return {k: (float(np.mean(v)), float(np.std(v, ddof=1)) if len(v) > 1 else 0.0) for k, v in acc.items()}


def main():
    os.makedirs(OUT, exist_ok=True)
    baris, t0 = [], time.time()
    for nama_param, nilai in VARIASI.items():
        for v in nilai:
            p = dict(DASAR); p[nama_param] = v
            hasil = ukur(p)
            for k, (mean, sd) in hasil.items():
                baris.append({"parameter": nama_param, "nilai": v, "metrik": k, "mean": mean, "sd": sd})
            print(nama_param, v, {k: round(m, 2) for k, (m, _) in hasil.items()}, round(time.time() - t0, 1), "s")
    with open(os.path.join(OUT, "E5_sensitivitas.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(baris[0].keys()))
        w.writeheader(); w.writerows(baris)


if __name__ == "__main__":
    main()
