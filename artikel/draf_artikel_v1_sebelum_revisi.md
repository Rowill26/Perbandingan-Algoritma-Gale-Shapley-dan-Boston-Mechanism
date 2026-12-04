# Perbandingan Algoritma Gale-Shapley (Deferred Acceptance) dan Boston Mechanism untuk Penempatan Murid Jalur Domisili: Analisis Stabilitas, Ketahanan terhadap Manipulasi, dan Kompleksitas

**Comparing the Gale-Shapley (Deferred Acceptance) Algorithm and the Boston Mechanism for Residence-Based Student Placement: An Analysis of Stability, Manipulation Resistance, and Complexity**

[Nama Penulis 1]¹, [Nama Penulis 2]¹, [Nama Penulis 3]¹, [Nama Penulis 4]¹

¹ Program Studi Informatika, [Nama Universitas], [Kota], Indonesia

Korespondensi: [email penulis korespondensi]

---

## Abstrak

Seleksi murid baru jalur domisili (sebelumnya jalur zonasi) menempatkan ribuan murid ke sekolah berdasarkan pilihan murid dan prioritas jarak tempat tinggal. Cara memproses pilihan tersebut menentukan apakah hasilnya adil dan apakah murid perlu "main strategi". Penelitian ini membandingkan dua algoritma penempatan, yaitu Gale-Shapley *Deferred Acceptance* (DA) dan *Boston Mechanism* (*Immediate Acceptance*), melalui analisis kompleksitas dan simulasi pada data sintetis. Simulasi utama memakai 10.000 murid, 50 sekolah, tiga pilihan per murid, dan 30 ulangan. DA tidak menghasilkan satu pun *blocking pair*, sedangkan Boston menghasilkan rata-rata 2.162,5 *blocking pair* per instans. Boston memang menempatkan lebih banyak murid di pilihan pertama (53,6% berbanding 43,0%), tetapi keunggulan itu hilang ketika sebagian murid menyusun pilihan secara strategis. Saat 75% murid memakai strategi "main aman", murid yang jujur dan tidak tertempat naik dari 29,6% menjadi 43,0% pada Boston, tetapi hanya dari 28,4% menjadi 29,8% pada DA. Pada uji manipulasi individual, strategi "main aman" menguntungkan 52,7% murid yang diuji pada Boston dan 13,0% pada DA dengan batas tiga pilihan. Tidak ada murid yang diuntungkan pada DA tanpa batas pilihan. Analisis sensitivitas pada sembilan variasi parameter menunjukkan arah temuan ini tetap sama selama murid boleh memilih minimal tiga sekolah. Kedua algoritma berjalan dalam sekitar 0,1 detik atau kurang untuk 50.000 murid, sehingga biaya komputasi bukan alasan untuk menolak DA. Temuan ini menunjukkan bahwa DA lebih adil dan lebih aman bagi murid yang jujur, dan bahwa batas jumlah pilihan sekolah ikut menentukan seberapa besar manfaat tersebut.

**Kata kunci:** *Deferred Acceptance*, Gale-Shapley, *Boston Mechanism*, *stable matching*, penerimaan murid baru

## Abstract

Residence-based student admission (formerly the zoning pathway) assigns thousands of students to schools using their stated choices and a distance-based priority. How those choices are processed determines whether the outcome is fair and whether students need to strategize. This study compares two placement algorithms, Gale-Shapley Deferred Acceptance (DA) and the Boston (Immediate Acceptance) mechanism, through complexity analysis and simulation on synthetic data. The main simulation uses 10,000 students, 50 schools, three choices per student, and 30 replications. DA produced no blocking pairs, while Boston produced an average of 2,162.5 blocking pairs per instance. Boston placed more students in their first choice (53.6% versus 43.0%), but this advantage disappears once some students report strategically. When 75% of students adopt a "play-it-safe" strategy, the share of truthful students left unassigned rises from 29.6% to 43.0% under Boston but only from 28.4% to 29.8% under DA. In unilateral manipulation tests, the play-it-safe strategy benefited 52.7% of tested students under Boston and 13.0% under DA with a three-choice limit. No student benefited under DA without a list limit. A sensitivity analysis over nine parameter variations shows that the direction of these findings holds whenever students may list at least three schools. Both algorithms ran in about 0.1 seconds or less for 50,000 students, so computational cost is no reason to reject DA. The results indicate that DA is fairer and safer for truthful students, and that the limit on the number of school choices shapes how large that benefit is.

**Keywords:** Deferred Acceptance, Gale-Shapley, Boston Mechanism, stable matching, school admission

---

## 1. Pendahuluan

Setiap tahun ajaran, pemerintah daerah di Indonesia menempatkan murid baru ke sekolah negeri melalui beberapa jalur penerimaan. Peraturan Menteri Pendidikan Dasar dan Menengah Nomor 3 Tahun 2025 menetapkan empat jalur, yaitu domisili, afirmasi, prestasi, dan mutasi (Pasal 6 ayat 2) [1]. Jalur domisili menggantikan jalur zonasi dan mendapat porsi paling sedikit 40% daya tampung SMP serta 30% daya tampung SMA (Pasal 30 ayat 2) [1]. Wilayah penerimaannya ditetapkan dengan prinsip mendekatkan domisili murid dengan sekolah (Pasal 25 ayat 1) [1].

Aturan tersebut menetapkan siapa yang diprioritaskan, tetapi tidak dengan sendirinya menentukan algoritma yang memproses pilihan murid. Pilihan algoritma ini penting. Pada mekanisme yang menerima murid secara final di setiap putaran pilihan, murid yang menaruh sekolah favorit di pilihan pertama lalu ditolak dapat kehilangan kursi di pilihan keduanya, karena kursi itu sudah diisi murid yang memilihnya sebagai pilihan pertama. Akibatnya, orang tua terdorong menyusun pilihan secara strategis, bukan menurut keinginan sebenarnya. Abdulkadiroğlu dan Sönmez [2] menganalisis rencana penempatan murid di Boston, Columbus, Minneapolis, dan Seattle, menunjukkan kelemahan seperti ini pada mekanisme Boston, lalu mengusulkan algoritma *Deferred Acceptance* (DA) dari Gale dan Shapley [3] sebagai salah satu alternatif.

Penelitian di Indonesia yang membahas penerimaan murid berbasis zonasi umumnya memakai pendekatan sistem pendukung keputusan. Salaputa dkk. [4] misalnya memakai *Simple Additive Weighting* (SAW) untuk menganalisis distribusi penerimaan murid di Maluku Tengah. Pendekatan ini memeringkat murid menurut kriteria, tetapi tidak membahas bagaimana pilihan murid dicocokkan dengan kursi sekolah. Sandra dkk. [5] sudah menerapkan Gale-Shapley pada preferensi penerimaan sekolah, tetapi pengujiannya terbatas pada kasus 4 murid dan 4 sekolah. Penelitian tersebut belum membandingkan DA dengan mekanisme lain, belum menguji skala realistis, dan belum mengukur perilaku murid yang menyusun pilihan secara strategis.

Penelitian ini mengisi celah tersebut dengan tiga pertanyaan:

1. Seberapa besar perbedaan stabilitas (jumlah *blocking pair*) dan kepuasan murid antara DA dan Boston pada skala ribuan murid?
2. Seberapa rentan masing-masing algoritma terhadap penyusunan pilihan secara strategis, dan siapa yang dirugikan?
3. Bagaimana kompleksitas waktu kedua algoritma, secara teoretis dan empiris?

Kontribusi penelitian ini adalah (a) implementasi kedua algoritma beserta analisis kompleksitasnya, (b) simulasi dengan hingga 50.000 murid yang dapat direproduksi, dan (c) pengukuran empiris seberapa besar batas jumlah pilihan sekolah mengurangi ketahanan DA terhadap manipulasi dalam konteks jalur domisili.

## 2. Tinjauan Pustaka

### 2.1 Masalah *matching* dan stabilitas

Gale dan Shapley [3] merumuskan masalah penerimaan perguruan tinggi sebagai masalah *matching* dua sisi. Setiap pelamar punya urutan preferensi atas institusi, dan setiap institusi punya urutan preferensi atas pelamar serta kuota. Sebuah penempatan disebut **stabil** jika tidak ada pasangan pelamar dan institusi yang sama-sama lebih memilih satu sama lain daripada penempatan yang mereka dapat. Pasangan seperti ini disebut *blocking pair*. Gale dan Shapley membuktikan bahwa penempatan stabil selalu ada dan dapat ditemukan dengan algoritma *Deferred Acceptance* [3].

Dalam konteks penerimaan murid, sekolah tidak memilih murid berdasarkan selera, tetapi berdasarkan **prioritas** yang ditetapkan aturan, misalnya jarak domisili. Abdulkadiroğlu dan Sönmez [2] menyebut kondisi ini *justified envy*: murid *i* lebih menginginkan sekolah *s* daripada sekolah yang ia dapat, dan prioritas *i* di *s* lebih tinggi daripada murid lain yang diterima di *s*. Penelitian ini juga menghitung kasus ketika *s* masih punya kursi kosong sebagai *blocking pair*, karena murid *i* dapat langsung mengisi kursi tersebut. Bagi orang tua, kondisi ini terlihat sebagai ketidakadilan yang nyata: anaknya ditolak padahal anak lain yang rumahnya lebih jauh diterima.

### 2.2 *Deferred Acceptance* dan *Boston Mechanism*

Pada **DA** sisi murid, setiap murid melamar sekolah pilihan teratasnya yang belum menolaknya. Sekolah menyimpan pelamar terbaik sesuai prioritas sebanyak kuota secara *sementara* dan menolak sisanya. Murid yang ditolak melamar pilihan berikutnya. Proses berhenti ketika tidak ada lagi murid yang ditolak dan masih punya pilihan [3]. Abdulkadiroğlu dan Sönmez [2] merangkum dua sifat penting mekanisme ini. Pertama, hasilnya paling disukai setiap murid di antara semua penempatan stabil. Kedua, mekanisme ini *strategy-proof*: murid tidak bisa memperoleh hasil lebih baik dengan berbohong tentang preferensinya, sehingga mengisi pilihan secara jujur adalah strategi dominan.

Pada **Boston Mechanism** (*Immediate Acceptance*), putaran pertama hanya memproses pilihan pertama setiap murid. Sekolah menerima pelamar menurut prioritas sampai kuota penuh, dan penerimaan itu **final**. Putaran kedua memproses pilihan kedua murid yang belum diterima, tetapi hanya untuk kursi yang tersisa, dan seterusnya. Menurut Abdulkadiroğlu dan Sönmez [2], kelemahan utama mekanisme ini adalah tidak *strategy-proof*. Murid yang prioritasnya tinggi di suatu sekolah kehilangan prioritas itu jika tidak menaruh sekolah tersebut di pilihan pertama, sehingga keluarga terdorong menaikkan peringkat sekolah tempat mereka punya prioritas tinggi [2]. Kehilangan prioritas ini juga berarti Boston dapat menghasilkan *justified envy*, yang diukur langsung dalam penelitian ini.

Haeringer dan Klijn [6] mempelajari mekanisme penempatan murid ketika setiap murid hanya boleh mencantumkan sejumlah terbatas sekolah, seperti batas tiga pilihan pada banyak sistem penerimaan. Penelitian ini memakai pengaturan serupa dalam simulasi.

### 2.3 Penelitian terdahulu di Indonesia

**Tabel 1.** Posisi penelitian ini terhadap penelitian terdahulu

| Penelitian | Pendekatan | Skala uji | Membandingkan mekanisme | Menguji manipulasi |
| --- | --- | --- | --- | --- |
| Salaputa dkk. [4] | SAW (sistem pendukung keputusan) | Data 5 tahun, 3 sekolah | Tidak | Tidak |
| Sandra dkk. [5] | Gale-Shapley, simulasi Python | 4 murid × 4 sekolah | Tidak | Tidak |
| Penelitian ini | DA vs Boston, simulasi Python | Hingga 50.000 murid × 250 sekolah | Ya | Ya |

## 3. Metode Penelitian

### 3.1 Tahapan penelitian

Penelitian dilakukan dalam lima tahap: (1) memodelkan penerimaan jalur domisili sebagai masalah *matching* dengan kuota, (2) mengimplementasikan DA dan Boston dalam Python, (3) membangkitkan instans sintetis, (4) menjalankan empat eksperimen, dan (5) menganalisis hasil serta kompleksitas. Kode sumber, pembangkit data, dan seluruh keluaran tersedia di repositori penelitian (lihat Pernyataan Ketersediaan Data).

### 3.2 Model masalah

Terdapat himpunan murid *I* dengan |*I*| = *n* dan himpunan sekolah *S* dengan |*S*| = *m*. Setiap sekolah *s* punya kuota *c*ₛ. Setiap murid *i* menyerahkan daftar paling banyak *L* sekolah yang diurutkan menurut preferensinya. Prioritas sekolah *s* atas murid *i* ditentukan oleh jarak *d*ᵢₛ: makin dekat, makin diutamakan. Asumsi ini mengikuti prinsip mendekatkan domisili murid dengan sekolah [1]. Aturan rinci pemeringkatan saat pendaftar melebihi kuota dapat berbeda antarjenjang. Oleh karena itu, prioritas berbasis jarak murni dalam penelitian ini adalah penyederhanaan, bukan salinan aturan seleksi daerah tertentu.

### 3.3 Pembangkitan data sintetis

Data PPDB/SPMB tingkat individu tidak tersedia untuk umum, sehingga penelitian ini memakai data sintetis yang dibangkitkan secara acak dengan *seed* tetap. Rinciannya sebagai berikut:

- Murid dan sekolah ditempatkan acak seragam di wilayah 20 km × 20 km. Jarak dihitung dengan jarak Euclidean.
- Total kuota adalah 95% dari jumlah murid dan dibagi rata ke semua sekolah. Jadi kursi lebih sedikit dari pelamar, seperti pada sekolah negeri yang kelebihan peminat.
- Setiap sekolah punya mutu *q*ₛ ~ U(0, 1), sehingga sebagian sekolah menjadi "favorit".
- Utilitas sebenarnya murid *i* atas sekolah *s* adalah *u*ᵢₛ = −*d*ᵢₛ + 6*q*ₛ + ε, dengan ε ~ N(0; 1,5). Murid menyukai sekolah yang dekat dan bermutu, dengan selera yang berbeda-beda.
- Daftar jujur murid berisi *L* sekolah dengan utilitas tertinggi, diurutkan menurun.
- Seri prioritas dipecah dengan bilangan acak sangat kecil.

### 3.4 Strategi murid

Dua strategi manipulasi diuji:

1. **Main aman.** Murid melihat "jarak batas" setiap sekolah, yaitu jarak murid terakhir yang diterima ketika semua murid jujur pada Boston. Jarak batas ini dihitung dari instans yang sama, sehingga murid diasumsikan punya informasi sempurna. Dalam praktik, informasi ini analog dengan nilai atau jarak batas tahun sebelumnya yang hanya merupakan perkiraan. Murid lalu menaruh sekolah aman dengan utilitas tertinggi di pilihan pertama, diikuti sisa daftar jujurnya.
2. **Tukar pilihan 1–2.** Murid menukar urutan pilihan pertama dan kedua.

### 3.5 Algoritma dan analisis kompleksitas

**Algoritma 1.** *Deferred Acceptance* sisi murid

```text
Masukan: daftar[i] (panjang ≤ L), prioritas[i][s], kuota[s]
Untuk setiap sekolah s: tampung[s] ← max-heap kosong (kunci: skor prioritas)
bebas ← semua murid; ptr[i] ← 0
selama bebas tidak kosong:
    i ← ambil dari bebas
    jika ptr[i] = panjang daftar[i]: lanjut            ▷ i kehabisan pilihan
    s ← daftar[i][ptr[i]]; ptr[i] ← ptr[i] + 1
    jika |tampung[s]| < kuota[s]: sisipkan i ke tampung[s]
    lain jika i lebih diutamakan daripada murid terburuk j di tampung[s]:
        ganti j dengan i; masukkan j ke bebas
    lain: masukkan i ke bebas
kembalikan isi semua tampung
```

**Algoritma 2.** *Boston Mechanism*

```text
sisa[s] ← kuota[s]; semua murid belum diterima
untuk r = 1 sampai L:
    P ← murid belum diterima; tiap i ∈ P melamar daftar[i][r]
    urutkan P per sekolah tujuan, lalu menurut prioritas
    untuk setiap i dalam urutan tersebut:
        jika sisa[sekolah tujuan i] > 0: terima i secara final; kurangi sisa
kembalikan penempatan
```

Pada DA, setiap murid melamar paling banyak *L* kali, sehingga jumlah lamaran paling banyak *nL*. Setiap lamaran memerlukan satu operasi *heap* berukuran paling besar *c*, yang berbiaya O(log *c*) [7]. Kompleksitas waktu DA adalah **O(*nL* log *c*)**, dengan memori O(*n* + Σ*c*ₛ). Pada Boston, ada paling banyak *L* putaran, dan setiap putaran mengurutkan paling banyak *n* pelamar dengan biaya O(*n* log *n*) [7]. Kompleksitas waktu Boston adalah **O(*Ln* log *n*)**. Pemeriksaan *blocking pair* berjalan dalam O(*nL* + *n*), karena untuk setiap murid hanya sekolah di atas penempatannya yang diperiksa terhadap prioritas terendah yang diterima sekolah itu.

### 3.6 Rancangan eksperimen dan metrik

**Tabel 2.** Rancangan eksperimen

| Eksperimen | Tujuan | Parameter | Ulangan |
| --- | --- | --- | --- |
| E1 | Perbandingan utama dengan murid jujur | *n* = 10.000; *m* = 50; *L* = 3 | 30 |
| E2 | Dampak strategi "main aman" | Seperti E1; fraksi murid strategis 0%, 25%, 50%, 75% | 30 per fraksi |
| E3 | Uji manipulasi individual | *n* = 3.000; *m* = 15; *L* = 3 dan *L* = 15 (semua sekolah); 60 murid sampel per instans | 5 instans (300 uji per sel) |
| E4 | Skalabilitas waktu | *n* = 1.000 sampai 50.000; *m* = *n*/200; *L* = 3 | 5 per ukuran |
| E5 | Analisis sensitivitas | *n* = 5.000; *m* = 25; satu parameter diubah dalam satu waktu: kapasitas (0,80; 0,95; 1,10 × *n*), bobot mutu (0; 3; 6; 12), simpangan baku *noise* (0,5; 1,5; 3,0), dan *L* (1; 3; 5). Uji manipulasi memakai *n* = 3.000 dan *m* = 15 | 10 per pengaturan (uji manipulasi: 3 instans × 40 murid) |

Metrik yang diukur:

- **Jumlah *blocking pair*** terhadap daftar yang diajukan (E1) atau terhadap daftar jujur (E2).
- **Persentase murid di pilihan pertama** dan **di salah satu pilihan** menurut daftar jujurnya.
- **Persentase murid tidak tertempat** pada sekolah mana pun dalam daftarnya.
- **Rerata peringkat** sekolah yang didapat (1 = pilihan pertama) dan **rerata jarak** murid ke sekolah tempatnya diterima.
- Pada E3, **persentase murid yang untung**, yaitu memperoleh sekolah dengan utilitas sebenarnya lebih tinggi setelah mengganti daftarnya sendiri sementara murid lain tetap jujur. Sampel hanya diambil dari murid yang daftar strategisnya berbeda dari daftar jujurnya.
- **Waktu eksekusi** dan **jumlah lamaran**.

Kebenaran implementasi diuji dengan skrip `uji_algoritma.py`. Skrip ini membandingkan keluaran DA dan Boston dengan implementasi acuan sederhana pada 200 instans kecil, memeriksa hitungan *blocking pair* secara *brute force*, dan memastikan pada 100 instans sangat kecil bahwa hasil DA adalah penempatan stabil terbaik bagi setiap murid. Semua uji lulus. Simulasi dijalankan dengan Python 3.13.5, NumPy 2.4.5, dan Matplotlib 3.11.2 pada laptop Windows 11. Waktu eksekusi hanya mencakup algoritma penempatan, tanpa pembangkitan data.

## 4. Hasil dan Pembahasan

### 4.1 Perbandingan utama (E1)

**Tabel 3.** Hasil E1: rerata ± simpangan baku dari 30 ulangan (*n* = 10.000; *m* = 50; *L* = 3; murid jujur)

| Metrik | Deferred Acceptance | Boston |
| --- | --- | --- |
| *Blocking pair* per instans | 0,0 ± 0,0 | 2.162,5 ± 283,8 |
| Murid di pilihan pertama (%) | 43,0 ± 3,1 | 53,6 ± 3,7 |
| Murid di salah satu pilihan (%) | 72,0 ± 3,1 | 70,7 ± 3,0 |
| Murid tidak tertempat (%) | 28,0 ± 3,1 | 29,3 ± 3,0 |
| Rerata peringkat sekolah yang didapat | 1,56 ± 0,05 | 1,34 ± 0,06 |
| Rerata jarak ke sekolah (km) | 1,62 ± 0,10 | 1,81 ± 0,09 |
| Jumlah lamaran | 19.607,5 | 18.234,6 |
| Waktu eksekusi (detik) | 0,016 | 0,006 |

DA tidak menghasilkan satu pun *blocking pair* di 30 ulangan, sesuai teorema stabilitas Gale dan Shapley [3]. Boston menghasilkan rata-rata 2.162,5 *blocking pair* per instans. Artinya, ada ribuan kasus murid yang ditolak sekolah yang lebih ia inginkan, padahal sekolah itu menerima murid lain yang rumahnya lebih jauh.

Boston memang menempatkan lebih banyak murid di pilihan pertama (53,6% berbanding 43,0%). Keunggulan ini terjadi karena Boston mengutamakan siapa yang menaruh sekolah di pilihan pertama, bukan siapa yang paling dekat. Murid yang jauh tetapi menaruh sekolah di pilihan pertama dapat mengalahkan murid dekat yang menaruhnya di pilihan kedua. Hal ini juga terlihat dari rerata jarak yang lebih jauh pada Boston (1,81 km berbanding 1,62 km). Bagi jalur yang tujuannya mendekatkan murid dengan sekolah, hasil ini bertentangan dengan prinsip domisili [1].

Perlu dicatat bahwa angka pilihan pertama Boston di Tabel 3 mengasumsikan semua murid jujur. Bagian 4.2 dan 4.3 menunjukkan bahwa asumsi ini tidak bertahan, karena Boston justru memberi insentif untuk tidak jujur.

Sekitar 28% murid tidak tertempat di kedua algoritma. Angka ini muncul karena kursi hanya 95% dari jumlah murid dan setiap murid hanya boleh memilih tiga sekolah. Murid yang ketiga pilihannya penuh tidak mendapat sekolah dalam simulasi ini. Dalam praktik, murid tersebut biasanya diarahkan ke jalur lain atau ke sekolah swasta, yang berada di luar cakupan penelitian ini.

### 4.2 Dampak strategi "main aman" (E2)

![Gambar 1](../hasil/gambar2_dampak_strategi.png)

**Gambar 1.** Persentase murid jujur yang tidak tertempat menurut fraksi murid yang memakai strategi "main aman" (rerata ± simpangan baku, 30 ulangan per titik)

**Tabel 4.** Persentase murid tidak tertempat menurut kelompok dan fraksi murid strategis (rerata dari 30 ulangan)

| Fraksi strategis | DA: jujur | DA: strategis | Boston: jujur | Boston: strategis |
| --- | --- | --- | --- | --- |
| 0% | 28,4 | – | 29,6 | – |
| 25% | 28,9 | 21,3 | 34,7 | 6,9 |
| 50% | 29,5 | 22,2 | 39,4 | 13,2 |
| 75% | 29,8 | 23,1 | 43,0 | 19,0 |

Gambar 1 dan Tabel 4 menunjukkan perbedaan paling penting antara kedua algoritma. Pada Boston, makin banyak murid yang bermain strategi, makin banyak murid jujur yang tidak tertempat: dari 29,6% menjadi 43,0% ketika 75% murid bermain strategi. Murid strategis pada Boston jauh lebih beruntung, dengan hanya 6,9% sampai 19,0% yang tidak tertempat. Dengan kata lain, Boston memindahkan kursi dari murid yang jujur ke murid yang tahu cara bermain strategi. Jika murid yang jujur cenderung berasal dari keluarga yang kurang mendapat informasi tentang jarak batas, mekanisme ini berisiko memperlebar ketimpangan. Simulasi ini tidak menguji hubungan tersebut secara langsung.

Pada DA, murid jujur yang tidak tertempat hanya naik dari 28,4% menjadi 29,8%. Kenaikan kecil ini masih ada karena batas tiga pilihan, yang dibahas di Bagian 4.3. Jumlah *blocking pair* terhadap daftar jujur pada DA tetap hampir nol di semua fraksi (paling banyak rata-rata 0,03 per instans). Pada Boston angkanya turun dari 2.203,8 menjadi 869,8 seiring bertambahnya murid strategis, tetapi tetap jauh di atas DA.

### 4.3 Uji manipulasi individual (E3)

**Tabel 5.** Persentase murid yang memperoleh sekolah lebih baik dengan memanipulasi daftarnya (300 uji per sel)

| Strategi | DA, *L* = 3 | Boston, *L* = 3 | DA, *L* = 15 | Boston, *L* = 15 |
| --- | --- | --- | --- | --- |
| Main aman | 13,0% (39) | 52,7% (158) | 0,0% (0) | 48,3% (145) |
| Tukar pilihan 1–2 | 0,0% (0) | 9,3% (28) | 0,0% (0) | 9,3% (28) |

Angka dalam kurung adalah jumlah murid yang untung.

Pada Boston, strategi "main aman" menguntungkan sekitar separuh murid yang diuji (52,7% dengan tiga pilihan dan 48,3% dengan pilihan tanpa batas). Bahkan strategi sederhana menukar dua pilihan teratas menguntungkan 9,3% murid. Hasil ini sejalan dengan analisis Abdulkadiroğlu dan Sönmez [2] bahwa Boston tidak *strategy-proof*.

Pada DA tanpa batas pilihan (*L* = 15, semua sekolah), tidak ada satu pun dari 600 uji manipulasi yang menguntungkan. Hasil empiris ini konsisten dengan sifat *strategy-proof* DA [2]. Namun, ketika daftar dibatasi tiga pilihan, strategi "main aman" menguntungkan 13,0% murid yang diuji pada DA. Kemungkinan penjelasannya, murid yang tiga pilihan jujurnya terlalu ambisius berisiko tidak tertempat sama sekali. Mengganti salah satu pilihan dengan sekolah aman berfungsi sebagai jaring pengaman, yang tidak diperlukan jika murid boleh mencantumkan semua sekolah. Hasil ini menunjukkan bahwa **batas jumlah pilihan mengurangi ketahanan DA terhadap manipulasi**, sejalan dengan perhatian Haeringer dan Klijn [6] terhadap daftar pilihan yang dibatasi. Meski demikian, insentif manipulasi pada DA dengan tiga pilihan (13,0%) tetap jauh lebih kecil daripada Boston (52,7%), dan pada DA manipulasi tersebut tidak merugikan murid lain sebesar pada Boston (Tabel 4).

### 4.4 Kompleksitas dan skalabilitas (E4)

![Gambar 2](../hasil/gambar1_waktu_eksekusi.png)

**Gambar 2.** Waktu eksekusi rata-rata terhadap jumlah murid (*m* = *n*/200; *L* = 3; 5 ulangan per titik)

**Tabel 6.** Waktu eksekusi dan jumlah lamaran (rerata dari 5 ulangan)

| *n* | *m* | Waktu DA (detik) | Waktu Boston (detik) | Lamaran DA | Lamaran Boston |
| --- | --- | --- | --- | --- | --- |
| 1.000 | 5 | 0,0012 | 0,0005 | 1.508,6 | 1.467,8 |
| 2.000 | 10 | 0,0023 | 0,0011 | 3.141,8 | 3.040,0 |
| 5.000 | 25 | 0,0069 | 0,0030 | 9.206,8 | 8.727,8 |
| 10.000 | 50 | 0,0163 | 0,0062 | 19.897,0 | 18.617,0 |
| 20.000 | 100 | 0,0355 | 0,0132 | 42.556,2 | 39.393,4 |
| 50.000 | 250 | 0,0998 | 0,0346 | 113.129,4 | 103.599,2 |

Waktu eksekusi kedua algoritma tumbuh hampir linear terhadap *n*. Untuk *n* naik 50 kali (dari 1.000 ke 50.000), waktu DA naik sekitar 86 kali dan waktu Boston sekitar 63 kali. Kenaikan yang sedikit di atas linear ini sesuai dengan faktor logaritmik pada analisis Bagian 3.5. Jumlah lamaran DA tetap jauh di bawah batas atas *nL* = 150.000 untuk *n* = 50.000. Rata-rata setiap murid hanya melamar sekitar 2,3 kali.

Boston sekitar 2,9 kali lebih cepat pada *n* = 50.000 karena tidak ada lamaran yang dibatalkan. Namun, selisih ini hanya puluhan milidetik. Untuk ukuran satu kota atau provinsi, kedua algoritma selesai dalam waktu kurang dari satu detik, sehingga waktu komputasi bukan alasan untuk memilih Boston. Perlu dicatat juga bahwa waktu absolut bergantung pada bahasa pemrograman dan cara implementasi.

### 4.5 Analisis sensitivitas (E5)

**Tabel 7.** Hasil E5 menurut pengaturan parameter (nilai sebagai DA / Boston; rerata dari 10 ulangan, kecuali uji manipulasi yang berupa proporsi dari 120 uji). DA menghasilkan 0 *blocking pair* di semua pengaturan.

| Pengaturan | *Blocking pair* Boston | Murid di pilihan pertama, semua jujur (%) | Murid jujur tidak tertempat, 50% strategis (%) | Murid untung dengan "main aman" (%) |
| --- | --- | --- | --- | --- |
| Dasar (kapasitas 0,95; mutu 6; *noise* 1,5; *L* = 3) | 862,3 | 51,4 / 59,8 | 23,2 / 31,9 | 9,2 / 62,5 |
| Kapasitas 0,80 × *n* | 1.045,1 | 44,0 / 53,1 | 31,9 / 42,2 | 19,2 / 71,7 |
| Kapasitas 1,10 × *n* | 705,1 | 58,5 / 65,8 | 16,2 / 22,2 | 6,7 / 58,3 |
| Bobot mutu 0 | 487,3 | 75,6 / 82,0 | 13,4 / 17,6 | 37,5 / 73,3 |
| Bobot mutu 3 | 657,9 | 65,0 / 72,6 | 16,5 / 22,4 | 22,5 / 74,2 |
| Bobot mutu 12 | 1.359,8 | 35,6 / 43,9 | 38,4 / 49,8 | 11,7 / 64,2 |
| *Noise* 0,5 | 747,7 | 50,4 / 55,0 | 27,1 / 35,0 | 15,0 / 66,7 |
| *Noise* 3,0 | 895,3 | 54,7 / 66,8 | 18,0 / 26,3 | 17,5 / 65,0 |
| *L* = 1 | 0,0 | 59,8 / 59,8 | 44,0 / 44,0 | 100,0 / 100,0 |
| *L* = 5 | 1.486,4 | 50,5 / 59,8 | 16,2 / 23,6 | 4,2 / 59,2 |

Angka absolut E5 berbeda dari E1 karena ukuran instansnya lebih kecil (25 sekolah, bukan 50, di wilayah yang sama), sehingga perbandingan yang bermakna adalah antara DA dan Boston dalam satu baris.

Untuk setiap pengaturan dengan *L* ≥ 3, arah keempat temuan utama tidak berubah. DA tetap tanpa *blocking pair*, sedangkan Boston menghasilkan 487,3 sampai 1.486,4 *blocking pair*. Boston tetap unggul dalam pilihan pertama jika semua murid jujur. Namun, saat separuh murid bermain strategi, murid jujur yang tidak tertempat selalu lebih banyak pada Boston, dengan selisih 4,2 sampai 11,4 poin persentase. Strategi "main aman" juga selalu lebih sering menguntungkan pada Boston (58,3% sampai 74,2%) daripada DA (4,2% sampai 37,5%).

Besarnya insentif manipulasi pada DA dipengaruhi parameter. Insentif ini paling besar ketika mutu sekolah tidak berpengaruh (37,5%) dan turun ketika jumlah pilihan dinaikkan menjadi lima (4,2%). Temuan kedua ini memperkuat Bagian 4.3: makin banyak pilihan yang boleh diisi, makin kecil alasan murid untuk tidak jujur pada DA.

Pengaturan *L* = 1 berperan sebagai uji kewajaran. Jika setiap murid hanya boleh memilih satu sekolah, DA dan Boston menjadi identik, dan hasil simulasi memang sama persis untuk kedua algoritma. Pada pengaturan ini, semua murid yang diuji diuntungkan oleh strategi "main aman". Hal ini wajar karena murid yang diuji adalah murid yang pilihan tunggalnya tidak aman, sehingga pasti ditolak jika jujur.

### 4.6 Implikasi dan keterbatasan

Hasil simulasi mendukung tiga implikasi bagi perancang sistem penerimaan murid jalur domisili:

1. Memproses pilihan dengan DA menghilangkan kasus murid ditolak padahal murid yang lebih jauh diterima di sekolah yang sama.
2. DA melindungi murid yang mengisi pilihan dengan jujur, sehingga keluarga tidak perlu menebak jarak batas.
3. Jika jumlah pilihan dibatasi, sebagian insentif strategis kembali muncul. Menambah jumlah pilihan yang boleh diisi membuat DA lebih tahan manipulasi.

Penelitian ini punya beberapa keterbatasan:

- **Data sintetis.** Sebaran murid, sekolah, dan preferensi tidak berasal dari data penerimaan riil, sehingga angka persentase tidak boleh dibaca sebagai kondisi daerah tertentu. Analisis sensitivitas (Bagian 4.5) menunjukkan arah temuan bertahan pada rentang parameter yang diuji, tetapi rentang itu tidak mencakup semua kemungkinan, misalnya sebaran murid yang mengelompok di pusat kota.
- **Prioritas disederhanakan.** Prioritas hanya berdasarkan jarak. Aturan pemeringkatan lain, seperti usia atau kemampuan akademik, dan interaksi antarjalur tidak dimodelkan.
- **Jarak Euclidean.** Jarak dihitung sebagai garis lurus, bukan jarak tempuh di jaringan jalan.
- **Strategi terbatas.** Hanya dua strategi manipulasi yang diuji. Strategi lain mungkin lebih menguntungkan.
- **Mekanisme riil tidak diteliti.** Penelitian ini tidak meneliti algoritma yang benar-benar dipakai daerah mana pun. Boston dipakai sebagai pembanding teoretis.

## 5. Kesimpulan

Penelitian ini membandingkan Gale-Shapley *Deferred Acceptance* dan *Boston Mechanism* untuk penempatan murid jalur domisili melalui analisis kompleksitas dan simulasi sintetis hingga 50.000 murid. DA selalu menghasilkan penempatan stabil, tanpa *blocking pair*, sedangkan Boston menghasilkan rata-rata 2.162,5 *blocking pair* per instans 10.000 murid. Keunggulan Boston dalam jumlah murid yang mendapat pilihan pertama hanya berlaku jika semua murid jujur. Ketika 75% murid bermain strategi, murid jujur yang tidak tertempat pada Boston naik menjadi 43,0%, sedangkan pada DA tetap 29,8%. DA tanpa batas pilihan tidak dapat dimanipulasi dalam 600 uji, tetapi batas tiga pilihan membuat 13,0% murid dapat diuntungkan dengan strategi "main aman". Arah temuan tersebut bertahan pada semua variasi kapasitas, bobot mutu, *noise*, dan jumlah pilihan minimal tiga yang diuji. Secara komputasi, DA berjalan dalam O(*nL* log *c*) dan Boston dalam O(*Ln* log *n*), dan keduanya selesai dalam sekitar 0,1 detik atau kurang untuk 50.000 murid.

Penelitian selanjutnya dapat menguji kedua algoritma pada data penerimaan riil yang dianonimkan, memakai jarak tempuh jalan, memodelkan beberapa jalur sekaligus, dan mencari jumlah pilihan minimum yang membuat insentif manipulasi pada DA cukup kecil.

---

## Pernyataan Ketersediaan Data

Penelitian ini tidak memakai data pribadi. Seluruh data dibangkitkan oleh skrip `simulasi_ppdb.py` dengan *seed* tetap, sehingga hasil dapat direproduksi. Kode dan keluaran tersedia di [tautan repositori, diisi penulis].

## Pernyataan Etika

Penelitian ini tidak melibatkan subjek manusia, data pribadi, atau hewan, sehingga tidak memerlukan persetujuan komite etik.

## Kontribusi Penulis (CRediT)

[Nama Penulis 1]: *Conceptualization, Software, Writing – original draft.* [Nama Penulis 2]: *Methodology, Formal analysis.* [Nama Penulis 3]: *Investigation, Visualization.* [Nama Penulis 4]: *Writing – review & editing.* (Diisi sesuai pembagian tugas kelompok.)

## Konflik Kepentingan

Para penulis menyatakan tidak ada konflik kepentingan.

## Pendanaan

Penelitian ini tidak menerima pendanaan dari pihak mana pun.


---

## Daftar Pustaka

[1] Kementerian Pendidikan Dasar dan Menengah Republik Indonesia, *Peraturan Menteri Pendidikan Dasar dan Menengah Republik Indonesia Nomor 3 Tahun 2025 tentang Sistem Penerimaan Murid Baru*. Jakarta, 2025. [Daring]. Tersedia: https://id.wikisource.org/wiki/Peraturan_Menteri_Pendidikan_Dasar_dan_Menengah_Republik_Indonesia_Nomor_3_Tahun_2025

[2] A. Abdulkadiroğlu dan T. Sönmez, "School choice: A mechanism design approach," *American Economic Review*, vol. 93, no. 3, hlm. 729–747, 2003, doi: 10.1257/000282803322157061.

[3] D. Gale dan L. S. Shapley, "College admissions and the stability of marriage," *The American Mathematical Monthly*, vol. 69, no. 1, hlm. 9–15, 1962, doi: 10.2307/2312726.

[4] N. Salaputa, A. Y. Leiwakabessy, dan N. Titahelu, "Penerapan sistem zonasi berbasis web untuk pengambilan keputusan penerimaan peserta didik SMU sederajat Rayon Seram Utara Barat," *Jurnal ISOMETRI*, vol. 4, no. 1, hlm. 66–74, 2025, doi: 10.30598/isometri.2025.4.1.66-74.

[5] R. P. Sandra, A. Syamsi, A. Azmi, N. Febriani, R. Apriliyanti, dan P. Nerurkar, "The implementation of the Gale-Shapley algorithm in school admission preferences: An analysis of matching efficiency and allocation equity," *IJMURHICA*, vol. 8, no. 4, hlm. 703–715, 2025, doi: 10.24036/ijmurhica.v8i4.409.

[6] G. Haeringer dan F. Klijn, "Constrained school choice," *Journal of Economic Theory*, vol. 144, no. 5, hlm. 1921–1947, 2009, doi: 10.1016/j.jet.2009.05.002.

[7] T. H. Cormen, C. E. Leiserson, R. L. Rivest, dan C. Stein, *Introduction to Algorithms*, ed. ke-4. Cambridge, MA: MIT Press, 2022.
