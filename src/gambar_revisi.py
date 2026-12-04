"""Membuat gambar naskah revisi dari ../hasil/revisi/*.csv (nama berkas = nomor gambar)."""
import csv
import os
from collections import defaultdict

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, "..", "hasil", "revisi")
WARNA = {"DA": "#1b6ca8", "Boston": "#d1495b"}
LABEL = {"DA": "Deferred Acceptance", "Boston": "Boston"}


def baca(nama):
    with open(os.path.join(D, nama), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def gambar1():
    rows = [r for r in baca("E2_strategi.csv") if r["info"] == "terbaik"]
    fig, ax = plt.subplots(figsize=(6, 4))
    for alg in ("DA", "Boston"):
        g = defaultdict(list)
        for r in rows:
            if r["algoritma"] == alg and r.get("jujur:tidak_diterima_%"):
                g[float(r["fraksi"])].append(float(r["jujur:tidak_diterima_%"]))
        xs = sorted(g)
        ax.errorbar([100 * x for x in xs], [np.mean(g[x]) for x in xs],
                    yerr=[np.std(g[x], ddof=1) for x in xs], fmt="o-", capsize=3,
                    color=WARNA[alg], label=LABEL[alg])
    ax.set_xlabel("Murid yang memakai strategi 'main aman' (%)")
    ax.set_ylabel("Murid jujur tidak diterima di jalur domisili (%)")
    ax.grid(alpha=0.3); ax.legend(); fig.tight_layout()
    fig.savefig(os.path.join(D, "gambar1_dampak_strategi.png"), dpi=200); plt.close(fig)


def gambar2_3():
    rows = baca("E4_waktu.csv")
    for sapuan, xkey, nama, xlabel in (("n", "n", "gambar2_waktu_eksekusi.png", "Jumlah murid (n), c ≈ 190"),
                                      ("c", "c", "gambar3_sapuan_kuota.png", "Kuota per sekolah (c), n = 20.000")):
        fig, axs = plt.subplots(1, 2, figsize=(9, 3.6))
        for alg in ("DA", "Boston"):
            g, gp = defaultdict(list), defaultdict(list)
            for r in rows:
                if r["sapuan"] == sapuan and r["algoritma"] == alg:
                    g[int(r[xkey])].append(float(r["waktu_s"]))
                    gp[int(r[xkey])].append(float(r["mikrodetik_per_lamaran"]))
            xs = sorted(g)
            axs[0].errorbar(xs, [np.mean(g[x]) for x in xs], yerr=[np.std(g[x], ddof=1) for x in xs],
                            fmt="o-", capsize=3, color=WARNA[alg], label=LABEL[alg])
            axs[1].errorbar(xs, [np.mean(gp[x]) for x in xs], yerr=[np.std(gp[x], ddof=1) for x in xs],
                            fmt="o-", capsize=3, color=WARNA[alg], label=LABEL[alg])
        for ax in axs:
            ax.set_xlabel(xlabel); ax.grid(alpha=0.3)
            if sapuan == "c":
                ax.set_xscale("log", base=2)
        axs[0].set_ylabel("Waktu eksekusi (detik)")
        axs[1].set_ylabel("Waktu per lamaran (mikrodetik)")
        axs[0].legend(); fig.tight_layout()
        fig.savefig(os.path.join(D, nama), dpi=200); plt.close(fig)


if __name__ == "__main__":
    gambar1(); gambar2_3(); print("gambar selesai")
