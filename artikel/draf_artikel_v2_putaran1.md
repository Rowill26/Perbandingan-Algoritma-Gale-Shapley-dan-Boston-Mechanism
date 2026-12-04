# Perbandingan Algoritma Gale-Shapley (Deferred Acceptance) dan Boston Mechanism untuk Penempatan Murid Jalur Domisili: Stabilitas, Manipulasi, dan Kompleksitas

**Comparing the Gale-Shapley (Deferred Acceptance) Algorithm and the Boston Mechanism for Residence-Based Student Placement: Stability, Manipulation, and Complexity**

[Nama Penulis 1]¹, [Nama Penulis 2]¹, [Nama Penulis 3]¹, [Nama Penulis 4]¹

¹ Program Studi Informatika, [Nama Universitas], [Kota], Indonesia

Korespondensi: [email penulis korespondensi]

---

## Abstrak

Seleksi jalur domisili menempatkan murid ke sekolah berdasarkan pilihan murid dan prioritas jarak tempat tinggal. Penelitian ini membandingkan dua aturan pemrosesan pilihan, yaitu Gale-Shapley *Deferred Acceptance* (DA) dan *Boston Mechanism*, melalui analisis kompleksitas dan simulasi data sintetis. Model mengikuti urutan prioritas jalur domisili SMP. Algoritma yang benar-benar dipakai daerah tidak diteliti. Pada 10.000 murid, 50 sekolah, tiga pilihan, dan 30 ulangan, DA tidak menghasilkan *justified envy*: tidak ada murid yang ditolak sekolah pilihannya sementara murid yang lebih jauh diterima. Pada Boston, 18,4% murid mengalaminya. Sebagai gantinya, Boston menempatkan lebih banyak murid di pilihan pertama jika semua murid jujur (53,6% berbanding 43,0%). Keunggulan ini menyusut, tetapi tidak hilang, ketika murid menyusun pilihan secara strategis. Strategi "main aman" yang memakai jarak batas mekanisme yang berlaku menguntungkan 61,0% murid yang diuji pada Boston dan 43,3% pada DA dengan batas tiga pilihan. Tanpa batas pilihan, strategi ini tidak menguntungkan satu pun murid pada DA. Ketika 75% murid bermain strategi, murid jujur yang tidak diterima naik 13,2 poin persentase pada Boston dan 3,5 poin pada DA. Arah temuan ini bertahan pada tujuh variasi kapasitas, mutu, dan *noise*, serta pada batas dua sampai lima pilihan. Untuk 50.000 murid, kedua algoritma berjalan dalam sekitar 0,1 detik atau kurang. Hasil ini menunjukkan bahwa DA melindungi murid jujur lebih baik. Namun, insentif untuk bermain strategi baru hilang jika jumlah pilihan tidak dibatasi, dan prioritas jarak menguntungkan murid yang tinggal paling dekat dengan sekolah bermutu.

**Kata kunci:** *Deferred Acceptance*, Gale-Shapley, *Boston Mechanism*, *stable matching*, penerimaan murid baru

## Abstract

Residence-based school admission assigns students to schools using their stated choices and a distance-based priority. This study compares two rules for processing those choices, Gale-Shapley Deferred Acceptance (DA) and the Boston mechanism, through complexity analysis and simulation on synthetic data. The model follows the residence-pathway priority order for junior secondary schools; the algorithms actually used by local governments are not studied. With 10,000 students, 50 schools, three choices, and 30 replications, DA produced no justified envy: no student was rejected by a listed school that admitted a student living farther away. Under Boston, 18.4% of students experienced it. In exchange, Boston placed more students in their first choice when all students reported truthfully (53.6% versus 43.0%). This advantage shrinks but does not disappear when students report strategically. A "play-it-safe" strategy based on the cutoff distances of the mechanism in use benefited 61.0% of tested students under Boston and 43.3% under DA with a three-choice limit; with unlimited lists it benefited no student under DA. When 75% of students behave strategically, the share of truthful students left unassigned rises by 13.2 percentage points under Boston and by 3.5 points under DA. The direction of these findings holds across seven variations of capacity, quality weight, and noise, and across list limits of two to five choices. For 50,000 students, both algorithms run in about 0.1 seconds or less. DA protects truthful students better, but the incentive to strategize disappears only when the number of choices is unlimited, and distance priority favors students who live closest to high-quality schools.

**Keywords:** Deferred Acceptance, Gale-Shapley, Boston Mechanism, stable matching, school admission

---

## 1. Pendahuluan

Setiap tahun ajaran, pemerintah daerah di Indonesia menempatkan murid baru ke sekolah negeri melalui beberapa jalur penerimaan. Peraturan Menteri Pendidikan Dasar dan Menengah Nomor 3 Tahun 2025 menetapkan empat jalur, yaitu domisili, afirmasi, prestasi, dan mutasi (Pasal 6 ayat 2) [1]. Jalur domisili menggantikan jalur zonasi dan mendapat porsi paling sedikit 40% daya tampung SMP serta 30% daya tampung SMA (Pasal 30 ayat 2) [1]. Wilayah penerimaannya ditetapkan dengan prinsip mendekatkan domisili murid dengan sekolah (Pasal 25 ayat 1) [1]. Jika pendaftar melebihi kuota, prioritas jalur domisili SMP ditentukan terlebih dahulu oleh jarak tempat tinggal, lalu oleh usia (Pasal 43) [1].

Aturan tersebut menetapkan siapa yang diprioritaskan, tetapi tidak dengan sendirinya menentukan cara memproses pilihan murid. Cara pemrosesan ini penting. Pada mekanisme yang menerima murid secara final di setiap putaran pilihan, murid yang menaruh sekolah favorit di pilihan pertama lalu ditolak dapat kehilangan kursi di pilihan keduanya, karena kursi itu sudah diisi murid yang memilihnya sebagai pilihan pertama. Abdulkadiroğlu dan Sönmez [2] menganalisis rencana penempatan murid di Boston, Columbus, Minneapolis, dan Seattle. Mereka menunjukkan kelemahan ini pada mekanisme Boston dan mengusulkan *Deferred Acceptance* (DA) dari Gale dan Shapley [3] sebagai salah satu alternatif. Boston kemudian mengganti mekanismenya dengan DA [4], dan New York City memakai varian DA untuk penerimaan SMA [5].

Penelitian di Indonesia tentang penerimaan murid berbasis zonasi umumnya memakai pendekatan sistem pendukung keputusan. Salaputa dkk. [6], misalnya, memakai *Simple Additive Weighting* untuk menganalisis distribusi penerimaan murid di Maluku Tengah. Pendekatan ini memeringkat murid menurut kriteria, tetapi tidak membahas bagaimana pilihan murid dicocokkan dengan kursi sekolah. Sandra dkk. [7] sudah menerapkan Gale-Shapley pada preferensi penerimaan sekolah, tetapi pengujiannya terbatas pada kasus 4 murid dan 4 sekolah. Sejauh penelusuran kami, belum ada penelitian yang mengukur konsekuensi kedua aturan pemrosesan tersebut pada model prioritas jarak jalur domisili dengan skala ribuan murid.

Penelitian ini menjawab tiga pertanyaan:

1. Seberapa besar perbedaan stabilitas dan kepuasan murid antara DA dan Boston pada model jalur domisili?
2. Seberapa besar insentif untuk menyusun pilihan secara strategis pada masing-masing algoritma, dan siapa yang menanggung akibatnya?
3. Bagaimana kompleksitas waktu kedua algoritma, secara teoretis dan empiris?

Hasil teoretis utama tentang kedua mekanisme sudah dikenal dalam literatur desain mekanisme (Bagian 2). Kontribusi penelitian ini adalah (a) implementasi kedua algoritma beserta analisis kompleksitas yang diuji secara empiris, (b) kuantifikasi stabilitas, insentif manipulasi, dan dampak distributif pada model prioritas jarak jalur domisili, dengan simulasi hingga 10.000 murid dan uji skalabilitas hingga 50.000 murid, serta (c) pengukuran seberapa besar batas jumlah pilihan mengurangi ketahanan DA terhadap manipulasi. Kerentanan ini sudah diprediksi secara teoretis [8] dan diamati secara eksperimen [9].

## 2. Tinjauan Pustaka

### 2.1 Masalah *matching* dan stabilitas

Gale dan Shapley [3] merumuskan penerimaan perguruan tinggi sebagai masalah *matching* dua sisi. Setiap pelamar punya urutan preferensi atas institusi, dan setiap institusi punya urutan atas pelamar serta kuota. Sebuah penempatan disebut **stabil** jika tidak ada pasangan pelamar dan institusi yang sama-sama lebih memilih satu sama lain daripada penempatan yang mereka dapat. Penempatan stabil selalu ada dan dapat ditemukan dengan algoritma DA [3].

Dalam penerimaan murid, sekolah tidak punya preferensi yang kesejahteraannya dihitung. Urutan murid di sekolah adalah **prioritas** yang ditetapkan aturan, misalnya jarak domisili. Abdulkadiroğlu dan Sönmez [2] menunjukkan bahwa stabilitas dalam konteks ini setara dengan penghapusan *justified envy*: tidak ada murid *i* yang lebih menginginkan sekolah *s* daripada sekolah yang ia dapat, padahal prioritas *i* di *s* lebih tinggi daripada murid lain yang diterima di *s*. Stabilitas juga mensyaratkan *non-wastefulness*, yaitu tidak ada murid yang menginginkan sekolah yang masih punya kursi kosong [10]. Bagi orang tua, pelanggaran ini terlihat sebagai ketidakadilan yang nyata: anaknya ditolak padahal anak lain yang rumahnya lebih jauh diterima.

### 2.2 *Deferred Acceptance*, *Boston Mechanism*, dan *trade-off* keduanya

Pada **DA** sisi murid, setiap murid melamar sekolah pilihan teratasnya yang belum menolaknya. Sekolah menyimpan pelamar terbaik sesuai prioritas sebanyak kuota secara *sementara* dan menolak sisanya. Murid yang ditolak melamar pilihan berikutnya. Proses berhenti ketika tidak ada lagi murid yang ditolak dan masih punya pilihan [3]. Hasilnya paling disukai setiap murid di antara semua penempatan stabil [2]. Mekanisme ini juga *strategy-proof*: mengisi pilihan secara jujur adalah strategi dominan [11], [12]. Namun, sifat *strategy-proof* ini mensyaratkan murid boleh mencantumkan semua sekolah yang dapat ia terima. Jika jumlah pilihan dibatasi, DA tidak lagi *strategy-proof* [8]. Eksperimen laboratorium menunjukkan bahwa dengan daftar terbatas, peserta cenderung memasukkan sekolah "aman" ke daftarnya [9].

Pada **Boston Mechanism** (*Immediate Acceptance*), putaran pertama hanya memproses pilihan pertama setiap murid. Sekolah menerima pelamar menurut prioritas sampai kuota penuh, dan penerimaan itu **final**. Putaran berikutnya memproses pilihan berikutnya murid yang belum diterima, hanya untuk kursi yang tersisa [2]. Menurut Abdulkadiroğlu dan Sönmez [2], kelemahan utama Boston adalah tidak *strategy-proof*. Murid yang prioritasnya tinggi di suatu sekolah kehilangan prioritas itu jika tidak menaruh sekolah tersebut di pilihan pertama. Jika semua murid bermain optimal dengan informasi lengkap, hasil kesetimbangan Boston adalah penempatan stabil [13], dan sifat ini tetap berlaku pada daftar terbatas [8]. Masalahnya, murid tidak semuanya canggih. Pathak dan Sönmez [14] menunjukkan bahwa pada Boston, murid yang mengisi pilihan dengan jujur dirugikan oleh murid yang bermain strategi. Eksperimen Chen dan Sönmez [15] juga menemukan manipulasi yang jauh lebih sering pada Boston daripada DA.

Perbandingan ini mengandung *trade-off*. Hasil DA dapat didominasi Pareto oleh penempatan lain yang tidak stabil, sehingga stabilitas dibayar dengan efisiensi [2], [16]. Abdulkadiroğlu dkk. [17] juga berargumen bahwa Boston dapat memberi kesejahteraan *ex ante* lebih tinggi karena murid dapat menyatakan seberapa kuat mereka menginginkan suatu sekolah. Dalam jalur domisili, prioritas ditetapkan oleh regulasi. Karena itu, penelitian ini memakai penghapusan *justified envy* sebagai kriteria utama, sesuai alasan yang dikemukakan Abdulkadiroğlu dan Sönmez [2] untuk prioritas yang ditetapkan aturan, sambil tetap melaporkan ukuran efisiensi dan distribusi. Prioritas lingkungan sendiri juga punya konsekuensi distributif, karena menentukan siapa yang mendapat akses ke sekolah yang diminati [18].

### 2.3 Posisi penelitian ini

**Tabel 1.** Posisi penelitian ini terhadap penelitian terdahulu

| Penelitian | Pendekatan | Skala atau data | Membandingkan DA dan Boston | Menguji manipulasi | Prioritas jarak / konteks Indonesia |
| --- | --- | --- | --- | --- | --- |
| Chen dan Sönmez [15] | Eksperimen laboratorium | Sesi eksperimen | Ya | Ya | Tidak |
| Pathak dan Sönmez [14] | Teori kesetimbangan | Analitis | Ya | Ya | Tidak |
| Calsamiglia dkk. [9] | Eksperimen laboratorium, daftar terbatas | Sesi eksperimen | Ya | Ya | Tidak |
| Salaputa dkk. [6] | SAW (sistem pendukung keputusan) | Data 5 tahun, 3 sekolah | Tidak | Tidak | Ya |
| Sandra dkk. [7] | Gale-Shapley, simulasi Python | 4 murid × 4 sekolah | Tidak | Tidak | Ya (penerimaan sekolah) |
| Penelitian ini | DA dan Boston, simulasi Python | Hingga 10.000 murid; uji waktu hingga 50.000 | Ya | Ya | Ya |

Perbandingan DA dan Boston dengan perilaku strategis sudah mapan secara internasional. Celah yang diisi penelitian ini adalah kuantifikasi dalam model prioritas jarak jalur domisili, termasuk dampak batas jumlah pilihan dan distribusi menurut lokasi tempat tinggal.

## 3. Metode Penelitian

### 3.1 Tahapan penelitian

Penelitian dilakukan dalam lima tahap: (1) memodelkan jalur domisili sebagai masalah *matching* dengan kuota, (2) mengimplementasikan DA dan Boston dalam Python, (3) membangkitkan instans sintetis, (4) menjalankan enam eksperimen, dan (5) menganalisis hasil serta kompleksitas. Kode sumber, pembangkit data, dan seluruh keluaran tersedia di repositori penelitian (lihat Pernyataan Ketersediaan Data).

### 3.2 Model masalah

Terdapat himpunan murid *I* dengan |*I*| = *n* dan himpunan sekolah *S* dengan |*S*| = *m*. Setiap sekolah *s* punya kuota *c*ₛ, yaitu **kursi jalur domisili**, bukan seluruh daya tampung sekolah. Setiap murid *i* menyerahkan daftar paling banyak *L* sekolah yang diurutkan menurut preferensinya. Prioritas sekolah *s* atas murid *i* ditentukan oleh jarak *d*ᵢₛ: makin dekat, makin diutamakan. Model ini mengikuti jalur domisili SMP, yang memprioritaskan jarak lalu usia (Pasal 43) [1]. Usia tidak dimodelkan, sehingga seri dipecah dengan bilangan acak. Untuk SMA, prioritas utamanya adalah kemampuan akademik [1], jadi hasil penelitian ini tidak berlaku langsung untuk jenjang tersebut.

Regulasi tidak menetapkan jumlah pilihan sekolah. Kami memeriksa Pasal 1 sampai 67 dan tidak menemukan ketentuan tersebut, sehingga jumlahnya ditentukan pada tingkat daerah. Penelitian ini memakai *L* = 3 sebagai asumsi dasar dan menguji *L* = 1 sampai 5 pada analisis sensitivitas. Murid yang tidak diterima di jalur domisili tidak berarti tidak bersekolah. Pemerintah daerah wajib menyalurkan mereka ke sekolah negeri terdekat yang masih punya daya tampung, ke sekolah swasta, atau ke sekolah di bawah kementerian lain (Pasal 50 ayat 1) [1]. Penyaluran ini dan jalur lain berada di luar model.

### 3.3 Pembangkitan data sintetis

Data SPMB tingkat individu tidak tersedia untuk umum, sehingga penelitian ini memakai data sintetis yang dibangkitkan secara acak dengan *seed* tetap.

- Murid dan sekolah ditempatkan acak seragam di wilayah 20 km × 20 km, kira-kira seukuran wilayah kota menengah. Jarak dihitung sebagai jarak Euclidean.
- Total kuota adalah 95% dari jumlah murid dan dibagi rata ke semua sekolah. Kursi dibuat sedikit lebih sedikit dari pelamar untuk mewakili sekolah negeri yang kelebihan peminat. Nilai 80% dan 110% diuji pada analisis sensitivitas.
- Setiap sekolah punya mutu *q*ₛ ~ U(0, 1), sehingga sebagian sekolah menjadi "favorit".
- Utilitas sebenarnya murid *i* atas sekolah *s* adalah *u*ᵢₛ = −*d*ᵢₛ + 6*q*ₛ + ε, dengan ε ~ N(0; 1,5). Dengan bobot 6, perbedaan mutu dari sekolah terburuk ke terbaik setara dengan selisih jarak 6 km. Nilai ini dipilih agar murid bersedia menempuh jarak lebih jauh untuk sekolah bermutu, tetapi jarak tetap berpengaruh. *Noise* mewakili selera yang berbeda-beda. Bobot 0, 3, dan 12 serta *noise* 0,5 dan 3,0 diuji pada analisis sensitivitas.
- Daftar jujur murid berisi *L* sekolah dengan utilitas tertinggi, diurutkan menurun.

### 3.4 Strategi murid

Dua strategi manipulasi diuji:

1. **Main aman.** Murid melihat "jarak batas" setiap sekolah, yaitu jarak murid terakhir yang diterima ketika semua murid jujur pada **mekanisme yang sedang berlaku**. Murid lalu menaruh sekolah aman dengan utilitas tertinggi di pilihan pertama, diikuti sisa daftar jujurnya. Jarak batas dihitung sekali dari kondisi semua murid jujur dan tidak diperbarui ketika murid lain ikut bermain strategi. Jadi ini skenario informasi statis, analog dengan memakai jarak batas tahun sebelumnya, bukan kesetimbangan.
2. **Tukar pilihan 1–2.** Murid menukar urutan pilihan pertama dan kedua.

Sebagai pembanding, versi awal penelitian ini memakai jarak batas Boston untuk kedua mekanisme. Hasil skenario tersebut dilaporkan singkat di Bagian 4.2.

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

Pada DA, setiap murid melamar paling banyak *L* kali, sehingga jumlah lamaran paling banyak *nL*. Setiap lamaran memerlukan paling banyak satu operasi *heap* berukuran paling besar *c*, dengan biaya O(log *c*) [19]. Kompleksitas waktu DA adalah **O(*nL* log *c*)**, dengan memori O(*n* + Σ*c*ₛ). Pada Boston, ada paling banyak *L* putaran, dan setiap putaran mengurutkan paling banyak *n* pelamar dengan biaya O(*n* log *n*) [19]. Kompleksitas waktu Boston adalah **O(*Ln* log *n*)**. Kedua batas ini tidak menghitung pembangkitan data dan matriks prioritas *n* × *m*, yang dianggap sebagai masukan. Pemeriksaan stabilitas berjalan dalam O(*nL* + *n*), karena untuk setiap murid hanya sekolah di atas penempatannya yang diperiksa terhadap prioritas terendah yang diterima sekolah itu.

### 3.6 Rancangan eksperimen dan metrik

**Tabel 2.** Rancangan eksperimen

| Eksperimen | Tujuan | Parameter | Ulangan |
| --- | --- | --- | --- |
| E1 | Perbandingan utama, murid jujur | *n* = 10.000; *m* = 50; *L* = 3 | 30 instans |
| E2 | Dampak strategi "main aman" | Instans yang sama dengan E1; fraksi murid strategis 0%, 25%, 50%, 75% | 30 instans per fraksi |
| E3 | Uji manipulasi individual | *n* = 3.000; *m* = 15; *L* = 3 dan *L* = 15 (semua sekolah) | 30 instans × 20 murid (600 uji per sel) |
| E4 | Skalabilitas waktu | (a) *n* = 1.000–50.000 dengan *m* = *n*/200 (*c* ≈ 190); (b) *n* = 20.000 dengan *c* = 25–800 | 5 instans per titik; median 3 pengukuran |
| E5 | Analisis sensitivitas | *n* = 5.000; *m* = 25; satu parameter diubah: kapasitas (0,80; 0,95; 1,10 × *n*), bobot mutu (0; 3; 6; 12), *noise* (0,5; 1,5; 3,0), *L* (1–5). Uji manipulasi: *n* = 3.000, *m* = 15 | 10 instans; uji manipulasi 30 instans × 10 murid |
| E6 | Distribusi menurut lokasi | Instans E2, fraksi strategis 0% dan 50% | 30 instans |

Metrik yang diukur:

- **Persentase murid dengan *justified envy*** dan jumlah ***blocking pair*** (pasangan murid–sekolah yang melanggar stabilitas). Pelanggaran *non-wastefulness* dihitung terpisah. Semua diukur terhadap daftar yang diajukan (E1) atau terhadap daftar jujur (E2).
- **Persentase murid di pilihan pertama** dan **di salah satu pilihan** menurut daftar jujurnya, serta **rerata peringkat** sekolah yang didapat.
- **Persentase murid tidak diterima di jalur domisili** dan **persentase kursi kosong**.
- **Rerata utilitas sebenarnya** murid yang diterima, sebagai ukuran efisiensi kardinal.
- **Rerata jarak** ke sekolah, dihitung hanya pada murid yang diterima di kedua mekanisme agar komposisinya sama.
- Pada E3, persentase murid yang **untung, rugi, dan sama** setelah mengganti daftarnya sendiri sementara murid lain tetap jujur. Sampel diambil dari murid yang daftar strategisnya berbeda dari daftar jujurnya ("kandidat"). Persentase kandidat dan perkiraan persentase murid yang untung terhadap seluruh murid juga dilaporkan.
- Pada E6, murid dikelompokkan ke dalam kuintil menurut jarak ke sekolah bermutu tinggi terdekat (20% sekolah dengan mutu tertinggi). K1 adalah 20% murid yang tinggal paling dekat.
- **Waktu eksekusi**, **lamaran per murid**, dan **waktu per lamaran**.

**Ketidakpastian.** Nilai E1, E2, E5, dan E6 dilaporkan sebagai rerata ± simpangan baku antarinstans. Selisih DA dan Boston pada E2 dilaporkan sebagai rerata selisih berpasangan dengan interval kepercayaan (IK) 95% berbasis distribusi *t*, karena kedua mekanisme dijalankan pada instans yang sama. Proporsi E3 dan E5 diberi IK 95% *bootstrap* persentil (2.000 replikasi) dengan *resampling* per instans, karena murid dalam satu instans tidak independen.

**Kebenaran implementasi.** Kebenaran implementasi diuji dengan skrip `uji_algoritma.py`. Skrip ini membandingkan keluaran DA dan Boston dengan implementasi acuan sederhana pada 200 instans kecil, memeriksa hitungan *blocking pair* secara *brute force*, dan memastikan pada 100 instans sangat kecil bahwa hasil DA adalah penempatan stabil terbaik bagi setiap murid. Semua uji lulus.

**Lingkungan.** Simulasi dijalankan dengan Python 3.13.5 dan NumPy 2.4.5 pada laptop Windows 11 dengan prosesor Intel Core i7-13650HX dan RAM 27,7 GB yang terbaca sistem. DA diimplementasikan dengan modul `heapq` Python murni, sedangkan Boston memakai pengurutan NumPy. Karena itu, perbedaan konstanta waktu antara keduanya sebagian berasal dari gaya implementasi. Waktu eksekusi hanya mencakup algoritma penempatan dan diambil sebagai median dari tiga pengukuran per instans.

## 4. Hasil dan Pembahasan

### 4.1 Perbandingan utama (E1)

**Tabel 3.** Hasil E1: rerata ± simpangan baku dari 30 instans (*n* = 10.000; *m* = 50; *L* = 3; semua murid jujur)

| Metrik | Deferred Acceptance | Boston |
| --- | --- | --- |
| *Blocking pair* per instans | 0,0 ± 0,0 | 2.162,5 ± 283,8 |
| Murid dengan *justified envy* (%) | 0,0 ± 0,0 | 18,4 ± 2,2 |
| Murid di pilihan pertama (%) | 43,0 ± 3,1 | 53,6 ± 3,7 |
| Murid di salah satu pilihan (%) | 72,0 ± 3,1 | 70,7 ± 3,0 |
| Murid tidak diterima di jalur domisili (%) | 28,0 ± 3,1 | 29,3 ± 3,0 |
| Kursi kosong (%) | 24,3 ± 3,3 | 25,6 ± 3,2 |
| Rerata peringkat sekolah yang didapat | 1,56 ± 0,05 | 1,34 ± 0,06 |
| Rerata utilitas murid yang diterima | 2,94 ± 0,28 | 3,08 ± 0,29 |
| Rerata jarak ke sekolah, murid yang diterima di kedua mekanisme (km) | 1,62 ± 0,09 | 1,70 ± 0,09 |
| Jumlah lamaran | 19.607,5 ± 649,7 | 18.234,6 ± 703,2 |

Di semua 30 instans, DA tidak menghasilkan pelanggaran stabilitas, sesuai teorema Gale dan Shapley [3]. Nol ini dijamin teori terhadap daftar yang diajukan, sehingga yang informatif adalah angka pembandingnya. Pada Boston, 18,4% murid mengalami *justified envy*, yaitu ditolak sekolah yang lebih ia inginkan padahal sekolah itu menerima murid lain yang rumahnya lebih jauh. Pelanggaran *non-wastefulness* tidak ditemukan pada kedua mekanisme. Kursi yang kosong berada di sekolah yang tidak dicantumkan oleh murid yang tidak diterima.

Boston unggul pada ukuran efisiensi ketika semua murid jujur: lebih banyak murid di pilihan pertama (53,6% berbanding 43,0%), rerata peringkat lebih baik, dan rerata utilitas lebih tinggi (3,08 berbanding 2,94). Keunggulan ini muncul karena Boston mengutamakan urutan pilihan di atas prioritas jarak, sehingga murid yang jauh tetapi menaruh sekolah di pilihan pertama dapat mengalahkan murid dekat yang menaruhnya di pilihan kedua. Akibatnya, rerata jarak pada murid yang sama sedikit lebih jauh pada Boston (1,70 km berbanding 1,62 km). Hal ini sesuai dengan *trade-off* stabilitas–efisiensi di Bagian 2.2 [17]. Angka Boston di Tabel 3 adalah tolok ukur ketika semua murid jujur, bukan hasil kesetimbangan. Jika semua murid bermain optimal dengan informasi lengkap, Boston juga akan stabil [13].

Sekitar 28% murid tidak diterima di jalur domisili pada kedua mekanisme, sementara sekitar seperempat kursi tetap kosong. Jadi angka ini terutama disebabkan oleh pemotongan daftar menjadi tiga pilihan: murid yang ketiga pilihannya penuh tidak diterima, meskipun ada kursi kosong di sekolah lain. Kekurangan kursi hanya menjelaskan 5 poin persentase. Dalam praktik, murid ini disalurkan pemerintah daerah ke sekolah lain (Pasal 50 ayat 1) [1].

### 4.2 Dampak strategi "main aman" (E2)

![Gambar 1](../hasil/revisi/gambar1_dampak_strategi.png)

**Gambar 1.** Persentase murid jujur yang tidak diterima di jalur domisili menurut fraksi murid yang memakai strategi "main aman", dengan jarak batas dari mekanisme yang berlaku (rerata ± simpangan baku, 30 instans per titik)

**Tabel 4.** Persentase murid tidak diterima di jalur domisili menurut kelompok dan fraksi murid strategis (rerata ± simpangan baku, 30 instans). Kolom terakhir adalah selisih berpasangan murid jujur (Boston − DA) dengan IK 95%.

| Fraksi strategis | DA: jujur | DA: strategis | Boston: jujur | Boston: strategis | Selisih murid jujur, Boston − DA [IK 95%] |
| --- | --- | --- | --- | --- | --- |
| 0% | 28,0 ± 3,1 | – | 29,3 ± 3,0 | – | 1,3 [1,1; 1,4] |
| 25% | 29,4 ± 3,2 | 4,4 ± 1,5 | 34,3 ± 3,4 | 6,7 ± 2,1 | 5,0 [4,7; 5,2] |
| 50% | 30,6 ± 3,2 | 8,4 ± 2,0 | 38,9 ± 3,6 | 12,9 ± 2,5 | 8,3 [7,9; 8,8] |
| 75% | 31,6 ± 3,3 | 12,1 ± 2,0 | 42,5 ± 3,6 | 18,7 ± 2,6 | 10,9 [10,5; 11,4] |

**Tabel 5.** Ukuran tambahan E2 (DA / Boston, rerata dari 30 instans)

| Fraksi strategis | Murid jujur di pilihan pertama (%) | Semua murid tidak diterima (%) | Kursi kosong (%) | *Blocking pair* terhadap daftar jujur |
| --- | --- | --- | --- | --- |
| 0% | 43,0 / 53,6 | 28,0 / 29,3 | 24,3 / 25,6 | 0,0 / 2.162,5 |
| 25% | 42,6 / 50,8 | 23,1 / 27,4 | 19,0 / 23,6 | 2,4 / 1.743,7 |
| 50% | 42,2 / 48,4 | 19,5 / 25,9 | 15,3 / 22,0 | 5,0 / 1.315,8 |
| 75% | 41,9 / 46,5 | 17,0 / 24,7 | 12,6 / 20,7 | 9,8 / 872,2 |

Pada kedua mekanisme, murid yang bermain strategi jauh lebih jarang tidak diterima daripada murid jujur. Jadi insentif untuk bermain strategi ada pada keduanya selama daftar dibatasi tiga pilihan. Perbedaannya terletak pada siapa yang menanggung akibatnya. Pada Boston, murid jujur yang tidak diterima naik 13,2 poin persentase, dari 29,3% menjadi 42,5%, ketika 75% murid bermain strategi. Pada DA, kenaikannya 3,5 poin, dari 28,0% menjadi 31,6%. Selisih berpasangan antara kedua mekanisme naik dari 1,3 poin menjadi 10,9 poin [IK 95%: 10,5; 11,4]. Pola ini sesuai dengan prediksi Pathak dan Sönmez [14] bahwa pada Boston, murid jujur kehilangan kursi kepada murid yang bermain strategi.

Strategi "main aman" juga punya efek agregat. Pada DA, total murid yang tidak diterima turun dari 28,0% menjadi 17,0% dan kursi kosong turun dari 24,3% menjadi 12,6%, karena murid strategis mencantumkan sekolah yang masih punya kursi. Ini menegaskan bahwa sebagian besar masalah pada *L* = 3 berasal dari daftar yang terpotong (Bagian 4.1).

Keunggulan Boston pada pilihan pertama menyusut, tetapi tidak hilang. Untuk murid jujur, selisihnya turun dari 10,5 poin (53,6% berbanding 43,0%) menjadi 4,5 poin (46,5% berbanding 41,9%) pada fraksi 75%. *Blocking pair* Boston terhadap daftar jujur juga turun dari 2.162,5 menjadi 872,2, sejalan dengan hasil bahwa Boston mendekati stabil ketika makin banyak murid bermain strategi [13]. Pada DA, *blocking pair* terhadap daftar jujur tidak lagi nol (paling banyak 9,8 per instans), karena murid strategis tidak lagi mengajukan daftar jujurnya.

Dalam skenario lama, ketika murid DA memakai jarak batas Boston, murid strategis DA lebih sering tidak diterima (20,8%–22,6%) dan murid jujur DA lebih jarang dirugikan (28,6%–29,4%). Artinya, versi awal naskah ini meremehkan insentif strategis pada DA, karena strateginya tidak disesuaikan dengan mekanisme.

### 4.3 Uji manipulasi individual (E3)

**Tabel 6.** Akibat manipulasi individual ketika murid lain jujur (600 uji per baris; IK 95% *bootstrap* per instans)

| Strategi | *L* | Mekanisme | Untung (%) [IK 95%] | Rugi (%) | Sama (%) | Kandidat (% murid) | Perkiraan untung (% seluruh murid) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Main aman | 3 | DA | 43,3 [37,7; 49,0] | 1,2 | 55,5 | 42,4 | 18,4 |
| Main aman | 3 | Boston | 61,0 [56,5; 65,5] | 0,5 | 38,5 | 35,8 | 21,8 |
| Main aman | 15 | DA | 0,0 [0,0; 0,0] | 1,0 | 99,0 | 37,9 | 0,0 |
| Main aman | 15 | Boston | 54,0 [49,2; 58,5] | 0,5 | 45,5 | 35,7 | 19,3 |
| Tukar pilihan 1–2 | 3 | DA | 0,0 [0,0; 0,0] | 31,2 | 68,8 | 100,0 | 0,0 |
| Tukar pilihan 1–2 | 3 | Boston | 7,5 [5,8; 9,2] | 57,3 | 35,2 | 100,0 | 7,5 |
| Tukar pilihan 1–2 | 15 | DA | 0,0 [0,0; 0,0] | 30,0 | 70,0 | 100,0 | 0,0 |
| Tukar pilihan 1–2 | 15 | Boston | 7,5 [5,8; 9,2] | 57,3 | 35,2 | 100,0 | 7,5 |

Pada DA dengan pilihan tanpa batas (*L* = 15), tidak ada satu pun dari 1.200 uji manipulasi yang menguntungkan. Hasil empiris ini konsisten dengan sifat *strategy-proof* DA [11], [12]. Dengan batas tiga pilihan, strategi "main aman" menguntungkan 43,3% kandidat pada DA [IK 95%: 37,7; 49,0], hampir tanpa risiko rugi (1,2%). Kandidatnya adalah murid yang tiga pilihan jujurnya tidak memuat sekolah aman. Bagi mereka, memasukkan sekolah aman berfungsi sebagai jaring pengaman. Temuan ini sesuai dengan analisis daftar terbatas [8] dan dengan perilaku memasukkan sekolah aman yang diamati Calsamiglia dkk. [9].

Pada Boston, strategi yang sama menguntungkan 61,0% kandidat [IK 95%: 56,5; 65,5] dengan tiga pilihan, dan tetap 54,0% tanpa batas pilihan. Pada Boston, batas daftar bukan sumber utama insentifnya. Strategi menukar dua pilihan teratas menguntungkan 7,5% murid pada Boston, tetapi merugikan 57,3%. Pada DA, strategi ini tidak pernah menguntungkan. Hasil Boston identik untuk *L* = 3 dan *L* = 15 karena putaran pertama dan kedua Boston tidak bergantung pada pilihan ketiga dan seterusnya.

Pada *L* = 3, IK kedua mekanisme tidak tumpang tindih, sehingga insentif manipulasi pada Boston lebih besar. Namun, selisihnya (43,3% berbanding 61,0%) jauh lebih kecil daripada yang dilaporkan versi awal naskah ini. Kesimpulan yang dapat dipertahankan adalah bahwa DA dengan daftar terbatas tetap memberi insentif strategis yang besar, dan insentif itu hilang hanya jika jumlah pilihan tidak dibatasi.

### 4.4 Kompleksitas dan skalabilitas (E4)

![Gambar 2](../hasil/revisi/gambar2_waktu_eksekusi.png)

**Gambar 2.** Waktu eksekusi (kiri) dan waktu per lamaran (kanan) terhadap jumlah murid, dengan *m* = *n*/200 sehingga *c* ≈ 190 tetap (rerata ± simpangan baku, 5 instans)

![Gambar 3](../hasil/revisi/gambar3_sapuan_kuota.png)

**Gambar 3.** Waktu eksekusi (kiri) dan waktu per lamaran (kanan) terhadap kuota per sekolah *c*, dengan *n* = 20.000 tetap (rerata ± simpangan baku, 5 instans; sumbu *x* logaritmik)

**Tabel 7.** Waktu eksekusi, lamaran per murid, dan waktu per lamaran (rerata dari 5 instans; median 3 pengukuran per instans)

| *n* | *m* | *c* | Waktu DA (detik) | Waktu Boston (detik) | Lamaran per murid, DA / Boston | Mikrodetik per lamaran, DA / Boston |
| --- | --- | --- | --- | --- | --- | --- |
| 1.000 | 5 | 190 | 0,0012 ± 0,0002 | 0,0006 ± 0,0001 | 1,51 / 1,47 | 0,82 / 0,40 |
| 2.000 | 10 | 190 | 0,0026 ± 0,0002 | 0,0012 ± 0,0001 | 1,57 / 1,52 | 0,84 / 0,40 |
| 5.000 | 25 | 190 | 0,0079 ± 0,0004 | 0,0033 ± 0,0001 | 1,84 / 1,75 | 0,86 / 0,37 |
| 10.000 | 50 | 190 | 0,0176 ± 0,0004 | 0,0069 ± 0,0002 | 1,99 / 1,86 | 0,88 / 0,37 |
| 20.000 | 100 | 190 | 0,0412 ± 0,0037 | 0,0140 ± 0,0006 | 2,13 / 1,97 | 0,97 / 0,36 |
| 50.000 | 250 | 190 | 0,1087 ± 0,0024 | 0,0372 ± 0,0012 | 2,26 / 2,07 | 0,96 / 0,36 |
| 20.000 | 760 | 25 | 0,0437 ± 0,0007 | 0,0154 ± 0,0003 | 2,39 / 2,18 | 0,91 / 0,35 |
| 20.000 | 380 | 50 | 0,0423 ± 0,0007 | 0,0148 ± 0,0007 | 2,31 / 2,11 | 0,92 / 0,35 |
| 20.000 | 190 | 100 | 0,0408 ± 0,0005 | 0,0143 ± 0,0004 | 2,22 / 2,03 | 0,92 / 0,35 |
| 20.000 | 95 | 200 | 0,0388 ± 0,0012 | 0,0136 ± 0,0004 | 2,11 / 1,95 | 0,92 / 0,35 |
| 20.000 | 48 | 395 | 0,0390 ± 0,0027 | 0,0135 ± 0,0004 | 2,02 / 1,88 | 0,97 / 0,36 |
| 20.000 | 24 | 791 | 0,0330 ± 0,0009 | 0,0128 ± 0,0004 | 1,80 / 1,70 | 0,92 / 0,38 |

Pada sapuan *n* (enam baris pertama), *c* tetap sekitar 190, sehingga faktor log *c* pada O(*nL* log *c*) konstan. Waktu DA naik sekitar 88 kali ketika *n* naik 50 kali. Kenaikan ini terutama dijelaskan oleh jumlah lamaran, bukan oleh faktor logaritmik. Lamaran per murid naik dari 1,51 menjadi 2,26, sehingga total lamaran naik sekitar 75 kali. Waktu per lamaran DA juga naik dari 0,82 menjadi sekitar 0,96 mikrodetik, kemungkinan karena efek memori pada matriks prioritas yang membesar. Hasil ini tetap berada dalam batas O(*nL* log *c*), karena lamaran per murid tidak pernah melebihi *L* = 3.

Sapuan *c* dengan *n* tetap (enam baris terakhir) menguji faktor log *c* secara langsung. Waktu per lamaran DA hampir konstan (0,91–0,97 mikrodetik) ketika *c* naik dari 25 menjadi 791. Pada rentang ini, biaya log *c* operasi *heap* tidak terlihat, karena tertutup oleh *overhead* interpreter Python per lamaran. Waktu total justru turun ketika *c* naik, karena lamaran per murid turun dari 2,39 menjadi 1,80.

Boston sekitar 2,9 kali lebih cepat pada *n* = 50.000. Jumlah lamarannya hanya sekitar 8% lebih sedikit, jadi sebagian besar selisih berasal dari biaya per operasi: pengurutan NumPy pada Boston dibanding operasi *heap* Python murni pada DA. Waktu Boston naik sekitar 63 kali untuk kenaikan *n* 50 kali, dengan waktu per lamaran yang hampir tetap (0,36–0,40 mikrodetik). Untuk ukuran satu kota atau provinsi, kedua algoritma selesai dalam waktu sekitar 0,1 detik atau kurang, sehingga waktu komputasi bukan alasan untuk memilih salah satunya.

### 4.5 Distribusi menurut lokasi tempat tinggal (E6)

**Tabel 8.** Hasil menurut kuintil jarak murid ke sekolah bermutu tinggi terdekat (DA / Boston, rerata dari 30 instans). K1 adalah 20% murid yang tinggal paling dekat ke sekolah bermutu tinggi.

| Fraksi strategis | Kuintil | Diterima di jalur domisili (%) | Diterima di sekolah bermutu tinggi (%) | Rerata mutu sekolah yang didapat |
| --- | --- | --- | --- | --- |
| 0% | K1 | 97,0 / 91,2 | 82,0 / 74,8 | 0,84 / 0,83 |
| 0% | K2 | 65,4 / 63,9 | 12,4 / 18,1 | 0,58 / 0,61 |
| 0% | K3 | 63,3 / 60,0 | 0,5 / 1,7 | 0,51 / 0,52 |
| 0% | K4 | 64,5 / 65,1 | 0,1 / 0,3 | 0,49 / 0,51 |
| 0% | K5 | 69,5 / 73,2 | 0,0 / 0,0 | 0,45 / 0,47 |
| 50% | K1 | 98,0 / 92,9 | 82,2 / 77,6 | 0,83 / 0,83 |
| 50% | K2 | 77,3 / 68,1 | 12,2 / 16,2 | 0,53 / 0,58 |
| 50% | K3 | 75,6 / 66,9 | 0,5 / 1,0 | 0,47 / 0,50 |
| 50% | K4 | 74,9 / 69,2 | 0,1 / 0,1 | 0,45 / 0,49 |
| 50% | K5 | 76,7 / 73,4 | 0,0 / 0,0 | 0,42 / 0,45 |

Prioritas jarak punya konsekuensi distributif. Ketika semua murid jujur, DA memberi kursi sekolah bermutu tinggi kepada murid yang tinggal paling dekat: 82,0% murid K1 diterima di sekolah bermutu tinggi pada DA, dibanding 74,8% pada Boston. Sebaliknya, murid K2 lebih sering mendapat sekolah bermutu tinggi pada Boston (18,1% berbanding 12,4%), karena Boston memberi bobot pada siapa yang menaruh sekolah itu di pilihan pertama. Murid yang tinggal paling jauh (K4–K5) hampir tidak pernah mendapat sekolah bermutu tinggi pada kedua mekanisme. Rerata mutu sekolah yang mereka dapat sedikit lebih tinggi pada Boston.

Ketika separuh murid bermain strategi, DA menerima lebih banyak murid di setiap kuintil, dengan selisih 3,3 sampai 9,2 poin persentase. Jadi, keunggulan DA dalam melindungi murid jujur (Bagian 4.2) berlaku di semua lokasi. Namun, DA tidak mengurangi keuntungan murid yang tinggal dekat sekolah bermutu, karena keuntungan itu berasal dari aturan prioritas jarak, bukan dari algoritmanya. Temuan ini sejalan dengan catatan Calsamiglia dan Güell [18] bahwa prioritas lingkungan sangat menentukan siapa yang mendapat akses ke sekolah yang diminati.

### 4.6 Analisis sensitivitas (E5)

**Tabel 9.** Hasil E5 menurut pengaturan parameter (DA / Boston; rerata dari 10 instans, kecuali uji manipulasi yang berupa proporsi dari 300 uji dengan IK 95% *bootstrap*). Jarak batas strategi diambil dari mekanisme yang berlaku.

| Pengaturan | Murid dengan *justified envy* (%) | Murid di pilihan pertama, semua jujur (%) | Murid jujur tidak diterima, 50% strategis (%) | Untung dengan "main aman", DA (%) | Untung dengan "main aman", Boston (%) |
| --- | --- | --- | --- | --- | --- |
| Dasar (kapasitas 0,95; mutu 6; *noise* 1,5; *L* = 3) | 0,0 / 14,9 | 51,4 / 59,8 | 24,1 / 31,9 | 38,3 [33,3; 43,7] | 53,7 [47,0; 60,7] |
| Kapasitas 0,80 × *n* | 0,0 / 17,9 | 44,0 / 53,1 | 33,2 / 42,2 | 49,3 [43,7; 55,3] | 65,3 [58,7; 72,0] |
| Kapasitas 1,10 × *n* | 0,0 / 12,3 | 58,5 / 65,8 | 16,8 / 22,2 | 34,0 [28,0; 40,0] | 48,7 [42,0; 55,3] |
| Bobot mutu 0 | 0,0 / 7,6 | 75,6 / 82,0 | 13,9 / 17,6 | 55,0 [48,0; 61,7] | 72,0 [66,3; 77,7] |
| Bobot mutu 3 | 0,0 / 10,9 | 65,0 / 72,6 | 17,1 / 22,4 | 44,7 [37,7; 51,3] | 60,7 [55,0; 66,3] |
| Bobot mutu 12 | 0,0 / 23,2 | 35,6 / 43,9 | 39,8 / 49,8 | 51,7 [44,7; 58,0] | 65,3 [59,3; 71,3] |
| *Noise* 0,5 | 0,0 / 13,4 | 50,4 / 55,0 | 27,4 / 35,0 | 46,7 [39,3; 54,7] | 58,3 [51,7; 65,0] |
| *Noise* 3,0 | 0,0 / 14,4 | 54,7 / 66,8 | 19,7 / 26,3 | 35,3 [30,0; 40,7] | 53,0 [47,0; 59,0] |
| *L* = 1 | 0,0 / 0,0 | 59,8 / 59,8 | 44,0 / 44,0 | 99,0 [97,7; 100,0] | 99,0 [97,7; 100,0] |
| *L* = 2 | 0,0 / 9,2 | 53,4 / 59,8 | 31,0 / 37,6 | 51,0 [45,0; 57,3] | 65,7 [59,7; 72,0] |
| *L* = 4 | 0,0 / 18,1 | 50,7 / 59,8 | 19,9 / 27,4 | 33,0 [26,7; 39,7] | 51,0 [44,7; 57,7] |
| *L* = 5 | 0,0 / 19,7 | 50,5 / 59,8 | 16,9 / 23,6 | 25,0 [19,0; 31,3] | 49,3 [43,0; 55,7] |

Angka absolut E5 berbeda dari E1 karena ukuran instansnya lebih kecil (25 sekolah di wilayah yang sama), sehingga yang bermakna adalah perbandingan DA dan Boston dalam satu baris. Pada semua pengaturan dengan *L* ≥ 2, arah temuan sama dengan E1–E3:

- DA tidak menghasilkan *justified envy*, sedangkan Boston menghasilkan 7,6% sampai 23,2% murid dengan *justified envy*.
- Boston unggul pada pilihan pertama jika semua murid jujur.
- Saat separuh murid bermain strategi, murid jujur yang tidak diterima selalu lebih banyak pada Boston, dengan selisih 3,7 sampai 10,0 poin.
- Strategi "main aman" lebih sering menguntungkan pada Boston. IK kedua mekanisme tidak tumpang tindih di semua pengaturan, kecuali pada *noise* 0,5.

Insentif manipulasi pada DA turun ketika jumlah pilihan dinaikkan: 51,0% pada *L* = 2, 38,3% pada *L* = 3, 33,0% pada *L* = 4, dan 25,0% pada *L* = 5. IK untuk *L* = 2 dan *L* = 5 tidak tumpang tindih. Pada Boston, penurunannya lebih kecil (65,7% menjadi 49,3%). Pengaturan *L* = 1 berperan sebagai uji kewajaran. Dengan satu pilihan, DA dan Boston identik, dan hasil simulasinya memang sama persis. Hampir semua kandidat diuntungkan karena pilihan tunggal mereka tidak aman, sehingga mereka pasti ditolak jika jujur.

### 4.7 Implikasi dan keterbatasan

Hasil simulasi mendukung empat implikasi bagi perancangan aturan pemrosesan pilihan jalur domisili SMP. Implikasi ini bersifat bersyarat pada model:

1. Memproses pilihan dengan DA menghilangkan kasus murid ditolak padahal murid yang tinggal lebih jauh diterima di sekolah yang sama. Implikasi ini berlaku untuk jenjang yang prioritasnya jarak, bukan untuk SMA.
2. DA membatasi kerugian murid jujur akibat strategi murid lain. Namun, dengan daftar terbatas, keluarga masih diuntungkan jika memperhitungkan jarak batas. Insentif itu hilang hanya jika jumlah pilihan tidak dibatasi.
3. Menambah jumlah pilihan yang boleh diisi mengurangi insentif strategis dan jumlah murid yang tidak diterima. Pengaruh ini sama pentingnya dengan pilihan algoritma.
4. Algoritma tidak mengubah keuntungan murid yang tinggal dekat sekolah bermutu. Keuntungan itu berasal dari aturan prioritas jarak, sehingga isu pemerataan perlu ditangani lewat jalur lain, misalnya afirmasi.

Penerapan DA juga punya prasyarat administratif. Algoritma ini dijalankan sekali setelah pendaftaran ditutup, sehingga peringkat yang ditampilkan selama pendaftaran hanya bersifat sementara. Hasil dan alasan penolakan perlu dapat dijelaskan kepada orang tua untuk menangani sanggahan. Aturan pemrosesan juga perlu dimuat dalam petunjuk teknis daerah.

Penelitian ini punya beberapa keterbatasan:

- **Data sintetis.** Sebaran murid, sekolah, dan preferensi tidak berasal dari data penerimaan riil, sehingga angka persentase tidak boleh dibaca sebagai kondisi daerah tertentu. Analisis sensitivitas menunjukkan arah temuan bertahan pada rentang parameter yang diuji, tetapi rentang itu tidak mencakup sebaran murid yang mengelompok di pusat kota atau kuota sekolah yang berbeda-beda.
- **Prioritas disederhanakan.** Prioritas hanya berdasarkan jarak, dengan pemecah seri acak menggantikan usia. Interaksi dengan jalur afirmasi, prestasi, dan mutasi serta penyaluran pascaseleksi tidak dimodelkan.
- **Jarak Euclidean.** Jarak dihitung sebagai garis lurus, bukan jarak tempuh di jaringan jalan.
- **Strategi terbatas.** Hanya dua strategi yang diuji, dengan informasi statis dari kondisi semua murid jujur. Strategi lain atau perilaku kesetimbangan dapat memberi angka berbeda.
- **Mekanisme riil tidak diteliti.** Penelitian ini tidak meneliti algoritma yang dipakai daerah mana pun. DA dan Boston dipakai sebagai dua aturan pemrosesan yang mungkin. Petunjuk teknis daerah perlu dikaji untuk menempatkan sistem riil di antara keduanya.
- **Pengukuran waktu.** Waktu bergantung pada bahasa pemrograman dan gaya implementasi. Konstanta yang dilaporkan berlaku untuk implementasi Python ini.

## 5. Kesimpulan

Penelitian ini membandingkan Gale-Shapley *Deferred Acceptance* dan *Boston Mechanism* untuk penempatan murid jalur domisili SMP melalui analisis kompleksitas dan simulasi sintetis hingga 10.000 murid, serta uji skalabilitas hingga 50.000 murid. DA selalu menghasilkan penempatan stabil, sedangkan pada Boston 18,4% murid mengalami *justified envy*. Boston menempatkan lebih banyak murid di pilihan pertama jika semua murid jujur. Keunggulan ini menyusut, tetapi tidak hilang, ketika murid bermain strategi. Kedua mekanisme memberi insentif strategis selama daftar dibatasi tiga pilihan: strategi "main aman" menguntungkan 43,3% kandidat pada DA dan 61,0% pada Boston. Pada DA tanpa batas pilihan, tidak ada yang diuntungkan. Perbedaan terbesar terletak pada siapa yang menanggung akibatnya. Ketika 75% murid bermain strategi, murid jujur yang tidak diterima pada Boston 10,9 poin persentase lebih banyak daripada pada DA. Arah temuan ini bertahan pada semua variasi kapasitas, bobot mutu, *noise*, dan jumlah pilihan dua sampai lima yang diuji. Secara komputasi, DA berjalan dalam O(*nL* log *c*) dan Boston dalam O(*Ln* log *n*). Pada pengukuran, waktu DA terutama mengikuti jumlah lamaran, dan kedua algoritma selesai dalam sekitar 0,1 detik atau kurang untuk 50.000 murid.

Penelitian selanjutnya dapat menguji kedua algoritma pada data penerimaan riil yang dianonimkan, mengkaji petunjuk teknis daerah untuk memetakan mekanisme yang benar-benar dipakai, memakai jarak tempuh jalan, dan memodelkan beberapa jalur sekaligus beserta penyaluran pascaseleksi.

---

## Pernyataan Ketersediaan Data

Penelitian ini tidak memakai data pribadi. Seluruh data dibangkitkan oleh skrip `simulasi_ppdb.py`, `simulasi_revisi.py`, dan `sensitivitas.py` dengan *seed* tetap, sehingga hasil dapat direproduksi. Tabel naskah dibangkitkan langsung dari keluaran oleh `tabel_revisi.py`, dan gambar oleh `gambar_revisi.py`. Kode dan keluaran tersedia di [tautan repositori, diisi penulis].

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

[1] Kementerian Pendidikan Dasar dan Menengah Republik Indonesia, *Peraturan Menteri Pendidikan Dasar dan Menengah Nomor 3 Tahun 2025 tentang Sistem Penerimaan Murid Baru*. Berita Negara Republik Indonesia Tahun 2025 Nomor 134. [Daring]. Tersedia: https://peraturan.bpk.go.id/Details/315671

[2] A. Abdulkadiroğlu dan T. Sönmez, "School choice: A mechanism design approach," *American Economic Review*, vol. 93, no. 3, hlm. 729–747, 2003, doi: 10.1257/000282803322157061.

[3] D. Gale dan L. S. Shapley, "College admissions and the stability of marriage," *The American Mathematical Monthly*, vol. 69, no. 1, hlm. 9–15, 1962, doi: 10.2307/2312726.

[4] A. Abdulkadiroğlu, P. A. Pathak, A. E. Roth, dan T. Sönmez, "The Boston public school match," *American Economic Review*, vol. 95, no. 2, hlm. 368–371, 2005, doi: 10.1257/000282805774669637.

[5] A. Abdulkadiroğlu, P. A. Pathak, dan A. E. Roth, "The New York City high school match," *American Economic Review*, vol. 95, no. 2, hlm. 364–367, 2005, doi: 10.1257/000282805774670167.

[6] N. Salaputa, A. Y. Leiwakabessy, dan N. Titahelu, "Penerapan sistem zonasi berbasis web untuk pengambilan keputusan penerimaan peserta didik SMU sederajat Rayon Seram Utara Barat," *Jurnal ISOMETRI*, vol. 4, no. 1, hlm. 66–74, 2025, doi: 10.30598/isometri.2025.4.1.66-74.

[7] R. P. Sandra, A. Syamsi, A. Azmi, N. Febriani, R. Apriliyanti, dan P. Nerurkar, "The implementation of the Gale-Shapley algorithm in school admission preferences: An analysis of matching efficiency and allocation equity," *IJMURHICA*, vol. 8, no. 4, hlm. 703–715, 2025, doi: 10.24036/ijmurhica.v8i4.409.

[8] G. Haeringer dan F. Klijn, "Constrained school choice," *Journal of Economic Theory*, vol. 144, no. 5, hlm. 1921–1947, 2009, doi: 10.1016/j.jet.2009.05.002.

[9] C. Calsamiglia, G. Haeringer, dan F. Klijn, "Constrained school choice: An experimental study," *American Economic Review*, vol. 100, no. 4, hlm. 1860–1874, 2010, doi: 10.1257/aer.100.4.1860.

[10] M. Balinski dan T. Sönmez, "A tale of two mechanisms: Student placement," *Journal of Economic Theory*, vol. 84, no. 1, hlm. 73–94, 1999, doi: 10.1006/jeth.1998.2469.

[11] L. E. Dubins dan D. A. Freedman, "Machiavelli and the Gale-Shapley algorithm," *The American Mathematical Monthly*, vol. 88, no. 7, hlm. 485–494, 1981, doi: 10.1080/00029890.1981.11995301.

[12] A. E. Roth, "The economics of matching: Stability and incentives," *Mathematics of Operations Research*, vol. 7, no. 4, hlm. 617–628, 1982, doi: 10.1287/moor.7.4.617.

[13] H. Ergin dan T. Sönmez, "Games of school choice under the Boston mechanism," *Journal of Public Economics*, vol. 90, no. 1–2, hlm. 215–237, 2006, doi: 10.1016/j.jpubeco.2005.02.002.

[14] P. A. Pathak dan T. Sönmez, "Leveling the playing field: Sincere and sophisticated players in the Boston mechanism," *American Economic Review*, vol. 98, no. 4, hlm. 1636–1652, 2008, doi: 10.1257/aer.98.4.1636.

[15] Y. Chen dan T. Sönmez, "School choice: An experimental study," *Journal of Economic Theory*, vol. 127, no. 1, hlm. 202–231, 2006, doi: 10.1016/j.jet.2004.10.006.

[16] O. Kesten, "School choice with consent," *Quarterly Journal of Economics*, vol. 125, no. 3, hlm. 1297–1348, 2010, doi: 10.1162/qjec.2010.125.3.1297.

[17] A. Abdulkadiroğlu, Y.-K. Che, dan Y. Yasuda, "Resolving conflicting preferences in school choice: The 'Boston mechanism' reconsidered," *American Economic Review*, vol. 101, no. 1, hlm. 399–410, 2011, doi: 10.1257/aer.101.1.399.

[18] C. Calsamiglia dan M. Güell, "Priorities in school choice: The case of the Boston mechanism in Barcelona," *Journal of Public Economics*, vol. 163, hlm. 20–36, 2018, doi: 10.1016/j.jpubeco.2018.04.011.

[19] T. H. Cormen, C. E. Leiserson, R. L. Rivest, dan C. Stein, *Introduction to Algorithms*, ed. ke-4. Cambridge, MA: MIT Press, 2022.
