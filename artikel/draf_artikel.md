# Perbandingan Algoritma Gale-Shapley (Deferred Acceptance) dan Boston Mechanism untuk Penempatan Murid Jalur Domisili: Stabilitas, Manipulasi, dan Kompleksitas

**Comparing the Gale-Shapley (Deferred Acceptance) Algorithm and the Boston Mechanism for Residence-Based Student Placement: Stability, Manipulation, and Complexity**

[Nama Penulis 1]¹, [Nama Penulis 2]¹, [Nama Penulis 3]¹, [Nama Penulis 4]¹

¹ Program Studi Informatika, [Nama Universitas], [Kota], Indonesia

Korespondensi: [email penulis korespondensi]

---

## Abstrak

Seleksi jalur domisili menempatkan murid ke sekolah berdasarkan pilihan murid dan prioritas jarak tempat tinggal. Penelitian ini membandingkan dua aturan pemrosesan pilihan, yaitu Gale-Shapley *Deferred Acceptance* (DA) dan *Boston Mechanism*, melalui analisis kompleksitas dan simulasi data sintetis. Model mengikuti urutan prioritas jalur domisili SMP. Algoritma yang benar-benar dipakai daerah tidak diteliti. Pada 10.000 murid, 50 sekolah, tiga pilihan, dan 30 ulangan, DA tidak menghasilkan *justified envy*: tidak ada murid yang ditolak sekolah pilihannya sementara murid yang lebih jauh diterima. Pada Boston, 18,4% murid mengalaminya. Sebagai gantinya, Boston menempatkan lebih banyak murid di pilihan pertama jika semua murid jujur (53,6% berbanding 43,0%). Keunggulan ini menyusut, tetapi tidak hilang, ketika murid menyusun pilihan secara strategis. Dengan batas tiga pilihan, strategi "main aman" dalam bentuk terbaik untuk tiap mekanisme menguntungkan sekitar 18% seluruh murid pada DA dan 22% pada Boston. Pada DA tanpa batas pilihan, strategi ini tidak menguntungkan siapa pun. Perbedaan yang paling kokoh adalah siapa yang menanggung akibatnya. Ketika 75% murid bermain strategi, murid jujur yang tidak diterima naik 13,2 poin persentase pada Boston dan 3,6 poin pada DA. Arah temuan ini bertahan pada tujuh variasi kapasitas, mutu, dan *noise*, serta pada batas dua sampai lima pilihan. Untuk 50.000 murid, DA berjalan dalam sekitar 0,1 detik dan Boston sekitar 0,04 detik. Hasil ini menunjukkan bahwa DA melindungi murid jujur lebih baik. Namun, insentif untuk bermain strategi baru hilang jika jumlah pilihan tidak dibatasi, dan ketika semua murid jujur, DA memperkuat keunggulan murid yang tinggal paling dekat dengan sekolah bermutu dibanding Boston.

**Kata kunci:** *Deferred Acceptance*, Gale-Shapley, *Boston Mechanism*, *stable matching*, penerimaan murid baru

## Abstract

Residence-based school admission assigns students to schools using their stated choices and a distance-based priority. This study compares two rules for processing those choices, Gale-Shapley Deferred Acceptance (DA) and the Boston mechanism, through complexity analysis and simulation on synthetic data. The model follows the residence-pathway priority order for junior secondary schools; the algorithms actually used by local governments are not studied. With 10,000 students, 50 schools, three choices, and 30 replications, DA produced no justified envy: no student was rejected by a listed school that admitted a student living farther away. Under Boston, 18.4% of students experienced it. In exchange, Boston placed more students in their first choice when all students reported truthfully (53.6% versus 43.0%). This advantage shrinks but does not disappear when students report strategically. With a three-choice limit, a "play-it-safe" strategy in the form best suited to each mechanism benefits about 18% of all students under DA and 22% under Boston; with unlimited lists it benefits no one under DA. The most robust difference is who bears the consequences: when 75% of students behave strategically, the share of truthful students left unassigned rises by 13.2 percentage points under Boston and by 3.6 points under DA. The direction of these findings holds across seven variations of capacity, quality weight, and noise, and across list limits of two to five choices. For 50,000 students, DA runs in about 0.1 seconds and Boston in about 0.04 seconds. DA protects truthful students better, but the incentive to strategize disappears only when the number of choices is unlimited, and when all students report truthfully, DA strengthens the advantage of students who live closest to high-quality schools compared with Boston.

**Keywords:** Deferred Acceptance, Gale-Shapley, Boston Mechanism, stable matching, school admission

---

## 1. Pendahuluan

Setiap tahun ajaran, pemerintah daerah di Indonesia menempatkan murid baru ke sekolah negeri melalui beberapa jalur penerimaan. Peraturan Menteri Pendidikan Dasar dan Menengah Nomor 3 Tahun 2025 menetapkan empat jalur, yaitu domisili, afirmasi, prestasi, dan mutasi (Kementerian Pendidikan Dasar dan Menengah Republik Indonesia [Kemendikdasmen], 2025, Pasal 6 ayat 2). Jalur domisili mendapat porsi paling sedikit 40% daya tampung SMP serta 30% daya tampung SMA (Kemendikdasmen, 2025, Pasal 30 ayat 2). Wilayah penerimaannya ditetapkan dengan prinsip mendekatkan domisili murid dengan sekolah (Kemendikdasmen, 2025, Pasal 25 ayat 1). Jika pendaftar melebihi kuota, prioritas jalur domisili SMP ditentukan terlebih dahulu oleh jarak tempat tinggal, lalu oleh usia (Kemendikdasmen, 2025, Pasal 43).

Aturan tersebut menetapkan siapa yang diprioritaskan, tetapi tidak dengan sendirinya menentukan cara memproses pilihan murid. Cara pemrosesan ini penting. Pada mekanisme yang menerima murid secara final di setiap putaran pilihan, murid yang menaruh sekolah favorit di pilihan pertama lalu ditolak dapat kehilangan kursi di pilihan keduanya, karena kursi itu sudah diisi murid yang memilihnya sebagai pilihan pertama. Abdulkadiroğlu dan Sönmez (2003) menganalisis rencana penempatan murid di Boston, Columbus, Minneapolis, dan Seattle. Mereka menunjukkan kelemahan ini pada mekanisme Boston dan mengusulkan *Deferred Acceptance* (DA) dari Gale dan Shapley (1962) sebagai salah satu alternatif. Abdulkadiroğlu, Pathak, Roth, dan Sönmez (2005) kemudian melaporkan proses desain ulang penempatan murid di Boston, yang akhirnya beralih ke DA (Pathak & Sönmez, 2008). New York City juga memakai varian DA untuk penerimaan SMA (Abdulkadiroğlu, Pathak, & Roth, 2005).

Penelitian di Indonesia tentang penerimaan murid berbasis zonasi umumnya memakai pendekatan sistem pendukung keputusan. Salaputa dkk. (2025), misalnya, memakai *Simple Additive Weighting* untuk menganalisis distribusi penerimaan murid di Maluku Tengah. Pendekatan ini memeringkat murid menurut kriteria, tetapi tidak membahas bagaimana pilihan murid dicocokkan dengan kursi sekolah. Sandra dkk. (2025) sudah menerapkan Gale-Shapley pada preferensi penerimaan sekolah, dengan kasus validasi 4 murid × 4 sekolah dan uji kinerja hingga 10.000 murid. Namun, penelitian tersebut tidak membandingkan Gale-Shapley dengan mekanisme lain dan tidak memakai prioritas jarak. Sejauh penelusuran kami, belum ada penelitian yang membandingkan kedua aturan pemrosesan tersebut pada model prioritas jarak jalur domisili.

Penelitian ini menjawab tiga pertanyaan:

1. Seberapa besar perbedaan stabilitas dan kepuasan murid antara DA dan Boston pada model jalur domisili?
2. Seberapa besar insentif untuk menyusun pilihan secara strategis pada masing-masing algoritma, dan siapa yang menanggung akibatnya?
3. Bagaimana kompleksitas waktu kedua algoritma, secara teoretis dan empiris?

Hasil teoretis utama tentang kedua mekanisme sudah dikenal dalam literatur desain mekanisme (Bagian 2). Kontribusi penelitian ini adalah (a) implementasi kedua algoritma beserta analisis kompleksitas yang diuji secara empiris, (b) kuantifikasi stabilitas, insentif manipulasi, dan dampak distributif pada model prioritas jarak jalur domisili, dengan simulasi hingga 10.000 murid dan uji skalabilitas hingga 50.000 murid, serta (c) pengukuran seberapa besar batas jumlah pilihan mengurangi ketahanan DA terhadap manipulasi. Kerentanan ini sudah diprediksi secara teoretis (Haeringer & Klijn, 2009) dan diamati secara eksperimen (Calsamiglia dkk., 2010).

## 2. Tinjauan Pustaka

### 2.1 Masalah *matching* dan stabilitas

Gale dan Shapley (1962) merumuskan penerimaan perguruan tinggi sebagai masalah *matching* dua sisi. Setiap pelamar punya urutan preferensi atas institusi, dan setiap institusi punya urutan atas pelamar serta kuota. Sebuah penempatan disebut **stabil** jika tidak ada pasangan pelamar dan institusi yang sama-sama lebih memilih satu sama lain daripada penempatan yang mereka dapat. Penempatan stabil selalu ada dan dapat ditemukan dengan algoritma DA (Gale & Shapley, 1962).

Dalam penerimaan murid, sekolah tidak punya preferensi yang kesejahteraannya dihitung. Urutan murid di sekolah adalah **prioritas** yang ditetapkan aturan, misalnya jarak domisili. Abdulkadiroğlu dan Sönmez (2003) menunjukkan bahwa stabilitas dalam konteks ini setara dengan penghapusan *justified envy*: tidak ada murid *i* yang lebih menginginkan sekolah *s* daripada sekolah yang ia dapat, padahal prioritas *i* di *s* lebih tinggi daripada murid lain yang diterima di *s*. Stabilitas juga mensyaratkan *non-wastefulness*, yaitu tidak ada murid yang menginginkan sekolah yang masih punya kursi kosong (Balinski & Sönmez, 1999). Bagi orang tua, pelanggaran ini terlihat sebagai ketidakadilan yang nyata: anaknya ditolak padahal anak lain yang rumahnya lebih jauh diterima.

### 2.2 *Deferred Acceptance*, *Boston Mechanism*, dan *trade-off* keduanya

Pada **DA** sisi murid, setiap murid melamar sekolah pilihan teratasnya yang belum menolaknya. Sekolah menyimpan pelamar terbaik sesuai prioritas sebanyak kuota secara *sementara* dan menolak sisanya. Murid yang ditolak melamar pilihan berikutnya. Proses berhenti ketika tidak ada lagi murid yang ditolak dan masih punya pilihan (Gale & Shapley, 1962). Hasilnya paling disukai setiap murid di antara semua penempatan stabil (Abdulkadiroğlu & Sönmez, 2003). Mekanisme ini juga *strategy-proof*: mengisi pilihan secara jujur adalah strategi dominan (Dubins & Freedman, 1981; Roth, 1982). Namun, sifat *strategy-proof* ini mensyaratkan murid boleh mencantumkan semua sekolah yang dapat ia terima. Jika jumlah pilihan dibatasi, DA tidak lagi *strategy-proof* (Haeringer & Klijn, 2009). Eksperimen laboratorium menunjukkan bahwa dengan daftar terbatas, peserta cenderung memasukkan sekolah "aman" ke daftarnya (Calsamiglia dkk., 2010).

Pada **Boston Mechanism** (*Immediate Acceptance*), putaran pertama hanya memproses pilihan pertama setiap murid. Sekolah menerima pelamar menurut prioritas sampai kuota penuh, dan penerimaan itu **final**. Putaran berikutnya memproses pilihan berikutnya murid yang belum diterima, hanya untuk kursi yang tersisa (Abdulkadiroğlu & Sönmez, 2003). Menurut Abdulkadiroğlu dan Sönmez (2003), kelemahan utama Boston adalah tidak *strategy-proof*. Murid yang prioritasnya tinggi di suatu sekolah kehilangan prioritas itu jika tidak menaruh sekolah tersebut di pilihan pertama. Jika semua murid bermain optimal dengan informasi lengkap, hasil kesetimbangan Boston adalah penempatan stabil (Ergin & Sönmez, 2006), dan sifat ini tetap berlaku pada daftar terbatas (Haeringer & Klijn, 2009). Masalahnya, murid tidak semuanya canggih. Pathak dan Sönmez (2008) menunjukkan bahwa pada Boston, murid yang mengisi pilihan dengan jujur dirugikan oleh murid yang bermain strategi. Eksperimen Chen dan Sönmez (2006) juga menemukan manipulasi yang jauh lebih sering pada Boston daripada DA.

Perbandingan ini mengandung *trade-off*. Hasil DA dapat didominasi Pareto oleh penempatan lain yang tidak stabil, sehingga stabilitas dibayar dengan efisiensi (Abdulkadiroğlu & Sönmez, 2003; Kesten, 2010). Karena itu, Abdulkadiroğlu dan Sönmez (2003) juga mengusulkan *Top Trading Cycles*, yang efisien Pareto tetapi tidak menjamin penghapusan *justified envy*. Mereka juga mencatat bahwa hasil Boston efisien Pareto jika semua murid jujur (Abdulkadiroğlu & Sönmez, 2003). Abdulkadiroğlu dkk. (2011) juga berargumen bahwa Boston dapat memberi kesejahteraan *ex ante* lebih tinggi karena murid dapat menyatakan seberapa kuat mereka menginginkan suatu sekolah. Dalam jalur domisili, prioritas ditetapkan oleh regulasi. Karena itu, penelitian ini memakai penghapusan *justified envy* sebagai kriteria utama, sesuai alasan yang dikemukakan Abdulkadiroğlu dan Sönmez (2003) untuk prioritas yang ditetapkan aturan, sambil tetap melaporkan ukuran efisiensi dan distribusi. Prioritas lingkungan sendiri juga punya konsekuensi distributif, karena menentukan siapa yang mendapat akses ke sekolah yang diminati (Calsamiglia & Güell, 2018).

### 2.3 Posisi penelitian ini

**Tabel 1.** Posisi penelitian ini terhadap penelitian terdahulu

| Penelitian | Pendekatan | Skala atau data | Membandingkan DA dan Boston | Menguji manipulasi | Prioritas jarak / konteks Indonesia |
| --- | --- | --- | --- | --- | --- |
| Chen dan Sönmez (2006) | Eksperimen laboratorium | Sesi eksperimen | Ya | Ya | Tidak |
| Pathak dan Sönmez (2008) | Teori kesetimbangan | Analitis | Ya | Ya | Tidak |
| Calsamiglia dkk. (2010) | Eksperimen laboratorium, daftar terbatas | Sesi eksperimen | Ya | Ya | Tidak |
| Salaputa dkk. (2025) | SAW (sistem pendukung keputusan) | Data 5 tahun, 3 sekolah | Tidak | Tidak | Ya |
| Sandra dkk. (2025) | Gale-Shapley, simulasi Python | 4 × 4; uji kinerja hingga 10.000 murid | Tidak | Tidak | Ya (penerimaan sekolah) |
| Penelitian ini | DA dan Boston, simulasi Python | Hingga 10.000 murid; uji waktu hingga 50.000 | Ya | Ya | Ya |

Perbandingan DA dan Boston dengan perilaku strategis sudah mapan secara internasional. Celah yang diisi penelitian ini adalah kuantifikasi dalam model prioritas jarak jalur domisili, termasuk dampak batas jumlah pilihan dan distribusi menurut lokasi tempat tinggal.

## 3. Metode Penelitian

### 3.1 Tahapan penelitian

Penelitian dilakukan dalam lima tahap: (1) memodelkan jalur domisili sebagai masalah *matching* dengan kuota, (2) mengimplementasikan DA dan Boston dalam Python, (3) membangkitkan instans sintetis, (4) menjalankan enam eksperimen, dan (5) menganalisis hasil serta kompleksitas. Kode sumber, pembangkit data, dan seluruh keluaran tersedia di repositori penelitian (lihat Pernyataan Ketersediaan Data).

### 3.2 Model masalah

Terdapat himpunan murid *I* dengan |*I*| = *n* dan himpunan sekolah *S* dengan |*S*| = *m*. Setiap sekolah *s* punya kuota *c*ₛ, yaitu **kursi jalur domisili**, bukan seluruh daya tampung sekolah. Setiap murid *i* menyerahkan daftar paling banyak *L* sekolah yang diurutkan menurut preferensinya. Prioritas sekolah *s* atas murid *i* ditentukan oleh jarak *d*ᵢₛ: makin dekat, makin diutamakan. Model ini mengikuti jalur domisili SMP, yang memprioritaskan jarak lalu usia (Kemendikdasmen, 2025, Pasal 43). Usia tidak dimodelkan, sehingga seri dipecah dengan bilangan acak. Untuk SMA, prioritas utamanya adalah kemampuan akademik (Kemendikdasmen, 2025), jadi hasil penelitian ini tidak berlaku langsung untuk jenjang tersebut.

Regulasi tidak menetapkan jumlah pilihan sekolah. Kami memeriksa Pasal 1 sampai 67 dan tidak menemukan ketentuan tersebut, sehingga jumlahnya ditentukan pada tingkat daerah. Penelitian ini memakai *L* = 3 sebagai asumsi dasar dan menguji *L* = 1 sampai 5 pada analisis sensitivitas. Murid yang tidak diterima di jalur domisili tidak berarti tidak bersekolah. Untuk calon murid yang tidak lolos seleksi, pemerintah daerah melakukan penyaluran ke sekolah negeri pada wilayah penerimaan terdekat yang masih memiliki daya tampung, ke sekolah swasta, atau ke sekolah di bawah kementerian lain (Kemendikdasmen, 2025, Pasal 50 ayat 1). Penyaluran ini dan jalur lain berada di luar model.

### 3.3 Pembangkitan data sintetis

Data SPMB tingkat individu tidak tersedia untuk umum, sehingga penelitian ini memakai data sintetis yang dibangkitkan secara acak dengan *seed* tetap.

- Murid dan sekolah ditempatkan acak seragam di wilayah 20 km × 20 km, kira-kira seukuran wilayah kota menengah. Sebaran seragam dipilih sebagai kasus dasar yang paling sederhana, tanpa mengasumsikan pola permukiman tertentu. Jarak dihitung sebagai jarak Euclidean.
- Total kuota adalah 95% dari jumlah murid dan dibagi rata ke semua sekolah. Kursi dibuat sedikit lebih sedikit dari pelamar untuk mewakili sekolah negeri yang kelebihan peminat. Nilai 80% dan 110% diuji pada analisis sensitivitas.
- Setiap sekolah punya mutu *q*ₛ ~ U(0, 1), sehingga sebagian sekolah menjadi "favorit".
- Utilitas sebenarnya murid *i* atas sekolah *s* adalah *u*ᵢₛ = −*d*ᵢₛ + 6*q*ₛ + ε, dengan ε ~ N(0; 1,5). Dengan bobot 6, perbedaan mutu dari sekolah terburuk ke terbaik setara dengan selisih jarak 6 km. Nilai ini dipilih agar murid bersedia menempuh jarak lebih jauh untuk sekolah bermutu, tetapi jarak tetap berpengaruh. *Noise* mewakili selera yang berbeda-beda. Simpangan baku 1,5 setara dengan selisih jarak sekitar 1,5 km, cukup besar untuk membuat dua murid bertetangga punya urutan pilihan berbeda, tetapi lebih kecil dari pengaruh mutu. Bobot 0, 3, dan 12 serta *noise* 0,5 dan 3,0 diuji pada analisis sensitivitas.
- Daftar jujur murid berisi *L* sekolah dengan utilitas tertinggi, diurutkan menurun.

### 3.4 Strategi murid

Murid strategis memakai "jarak batas" setiap sekolah, yaitu jarak murid terakhir yang diterima ketika semua murid jujur pada **mekanisme yang sedang berlaku**. Sekolah disebut aman bagi seorang murid jika jaraknya ke sekolah itu lebih kecil dari jarak batasnya. Sekolah yang tidak penuh dianggap aman bagi semua murid. Jarak batas dihitung sekali dari kondisi semua murid jujur dan tidak diperbarui ketika murid lain ikut bermain strategi. Jadi ini skenario informasi statis, analog dengan memakai jarak batas tahun sebelumnya, bukan kesetimbangan. Tiga strategi diuji:

1. **Aman di pilihan pertama.** Sekolah aman dengan utilitas tertinggi diletakkan di pilihan pertama, diikuti sisa daftar jujur. Ini bentuk yang sesuai untuk Boston, karena di Boston prioritas hanya berlaku penuh pada pilihan pertama.
2. **Aman di pilihan terakhir.** Sekolah aman dengan utilitas tertinggi menggantikan pilihan terakhir, jika belum ada di daftar. Ini bentuk yang sesuai untuk DA, karena di DA pilihan yang lebih atas tidak pernah dikorbankan.
3. **Tukar pilihan 1–2.** Murid menukar urutan pilihan pertama dan kedua.

Pada E2 dan E5, murid strategis memakai **strategi terbaik untuk mekanismenya**: aman di pilihan terakhir pada DA dan aman di pilihan pertama pada Boston. Sebagai uji sensitivitas, E2 juga dijalankan dengan skenario **lintas**, yaitu kedua mekanisme memakai jarak batas Boston dan sekolah aman di pilihan pertama.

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

Pada DA, setiap murid melamar paling banyak *L* kali, sehingga jumlah lamaran paling banyak *nL*. Setiap lamaran memerlukan paling banyak satu operasi *heap* berukuran paling besar *c*, dengan biaya O(log *c*) (Cormen dkk., 2022). Kompleksitas waktu DA adalah **O(*nL* log *c*)**, dengan memori O(*n* + Σ*c*ₛ). Pada Boston, ada paling banyak *L* putaran, dan setiap putaran mengurutkan paling banyak *n* pelamar dengan biaya O(*n* log *n*) (Cormen dkk., 2022). Kompleksitas waktu Boston adalah **O(*Ln* log *n*)**. Kedua batas ini tidak menghitung pembangkitan data dan matriks prioritas *n* × *m*, yang dianggap sebagai masukan. Pemeriksaan stabilitas berjalan dalam O(*nL* + *n*), karena untuk setiap murid hanya sekolah di atas penempatannya yang diperiksa terhadap prioritas terendah yang diterima sekolah itu.

### 3.6 Rancangan eksperimen dan metrik

**Tabel 2.** Rancangan eksperimen

| Eksperimen | Tujuan | Parameter | Ulangan |
| --- | --- | --- | --- |
| E1 | Perbandingan utama, murid jujur | *n* = 10.000; *m* = 50; *L* = 3 | 30 instans |
| E2 | Dampak strategi "main aman" | Instans yang sama dengan E1; fraksi murid strategis 0%, 25%, 50%, 75% | 30 instans per fraksi |
| E3 | Uji manipulasi individual, tiga bentuk strategi | *n* = 3.000; *m* = 15; *L* = 3 dan *L* = 15 (semua sekolah) | 30 instans × 20 murid (600 uji per sel) |
| E4 | Skalabilitas waktu | (a) *n* = 1.000–50.000 dengan *m* = *n*/200 (*c* ≈ 190); (b) *n* = 20.000 dengan *c* = 25–800 | 5 instans per titik; median 3 pengukuran |
| E5 | Analisis sensitivitas | *n* = 5.000; *m* = 25; satu parameter diubah: kapasitas (0,80; 0,95; 1,10 × *n*), bobot mutu (0; 3; 6; 12), *noise* (0,5; 1,5; 3,0), *L* (1–5). Uji manipulasi: *n* = 3.000, *m* = 15 | 10 instans; uji manipulasi 30 instans × 10 murid |
| E6 | Distribusi menurut lokasi | Instans E2, fraksi strategis 0% dan 50% | 30 instans |

Metrik yang diukur:

- **Persentase murid dengan *justified envy*** dan jumlah ***blocking pair*** (pasangan murid–sekolah yang melanggar stabilitas). Pelanggaran *non-wastefulness* dihitung terpisah. Semua diukur terhadap daftar yang diajukan (E1) atau terhadap daftar jujur (E2).
- **Persentase murid di pilihan pertama** dan **di salah satu pilihan** menurut daftar jujurnya, serta **rerata peringkat** sekolah yang didapat.
- **Persentase murid tidak diterima di jalur domisili** dan **persentase kursi kosong**.
- **Rerata utilitas sebenarnya** murid yang diterima, sebagai ukuran efisiensi kardinal.
- **Rerata jarak** ke sekolah, dihitung hanya pada murid yang diterima di kedua mekanisme agar komposisinya sama.
- Pada E3 dan E5, persentase murid yang **untung, rugi, dan sama** setelah mengganti daftarnya sendiri sementara murid lain tetap jujur. Sampel diambil dari murid yang daftar strategisnya berbeda dari daftar jujurnya ("kandidat"). Kumpulan kandidat berbeda antarmekanisme dan antarbentuk strategi, sehingga perbandingan utama memakai **persentase murid yang untung terhadap seluruh murid** (persentase kandidat × persentase kandidat yang untung, dirata-ratakan per instans).
- Pada E6, murid dikelompokkan ke dalam kuintil menurut jarak ke sekolah bermutu tinggi terdekat (20% sekolah dengan mutu tertinggi). K1 adalah 20% murid yang tinggal paling dekat.
- **Waktu eksekusi**, **lamaran per murid**, dan **waktu per lamaran**.

**Ketidakpastian.** Tabel 3, 4, dan 7 melaporkan rerata ± simpangan baku antarinstans. Tabel 5, 8, dan 9 hanya memuat rerata agar ringkas, dan simpangan bakunya tersedia di berkas keluaran. Selisih DA dan Boston pada E2 dilaporkan sebagai rerata selisih berpasangan dengan interval kepercayaan (IK) 95% berbasis distribusi *t*, karena kedua mekanisme dijalankan pada instans yang sama. Proporsi E3 dan E5 diberi IK 95% *bootstrap* persentil (2.000 replikasi) dengan *resampling* per instans, karena murid dalam satu instans tidak independen.

**Kebenaran implementasi.** Kebenaran implementasi diuji dengan skrip `uji_algoritma.py`. Skrip ini membandingkan keluaran DA dan Boston dengan implementasi acuan sederhana pada 200 instans kecil, memeriksa hitungan *blocking pair* secara *brute force*, dan memastikan pada 100 instans sangat kecil bahwa hasil DA adalah penempatan stabil terbaik bagi setiap murid. Skrip yang sama menguji penghitung *justified envy* terhadap versi *brute force* dan memastikan strategi "aman di pilihan terakhir" hanya mengubah pilihan terakhir dengan sekolah aman. Semua uji lulus.

**Lingkungan.** Simulasi dijalankan dengan Python 3.13.5 dan NumPy 2.4.5 pada laptop Windows 11 dengan prosesor Intel Core i7-13650HX dan RAM 27,7 GB yang terbaca sistem (tercatat di `hasil/revisi/lingkungan.txt`). DA diimplementasikan dengan modul `heapq` Python murni, sedangkan Boston memakai pengurutan NumPy. Karena itu, perbedaan konstanta waktu antara keduanya sebagian berasal dari gaya implementasi. Waktu eksekusi hanya mencakup algoritma penempatan dan diambil sebagai median dari tiga pengukuran per instans.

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

Di semua 30 instans, DA tidak menghasilkan pelanggaran stabilitas, sesuai teorema Gale dan Shapley (1962). Nol ini dijamin teori terhadap daftar yang diajukan, sehingga yang informatif adalah angka pembandingnya. Pada Boston, 18,4% murid mengalami *justified envy*, yaitu ditolak sekolah yang lebih ia inginkan padahal sekolah itu menerima murid lain yang rumahnya lebih jauh. Pelanggaran *non-wastefulness* tidak ditemukan pada kedua mekanisme. Kursi yang kosong berada di sekolah yang tidak dicantumkan oleh murid yang tidak diterima.

Boston unggul pada ukuran efisiensi ketika semua murid jujur: lebih banyak murid di pilihan pertama (53,6% berbanding 43,0%), rerata peringkat lebih baik, dan rerata utilitas lebih tinggi (3,08 berbanding 2,94). Keunggulan ini muncul karena Boston mengutamakan urutan pilihan di atas prioritas jarak, sehingga murid yang jauh tetapi menaruh sekolah di pilihan pertama dapat mengalahkan murid dekat yang menaruhnya di pilihan kedua. Akibatnya, rerata jarak pada murid yang sama sedikit lebih jauh pada Boston (1,70 km berbanding 1,62 km). Hal ini sesuai dengan catatan Abdulkadiroğlu dan Sönmez (2003) bahwa Boston efisien jika semua murid jujur, dan dengan *trade-off* stabilitas–efisiensi di Bagian 2.2. Angka Boston di Tabel 3 adalah tolok ukur ketika semua murid jujur, bukan hasil kesetimbangan. Jika semua murid bermain optimal dengan informasi lengkap, Boston juga akan stabil (Ergin & Sönmez, 2006).

Sekitar 28% murid tidak diterima di jalur domisili pada kedua mekanisme, sementara sekitar seperempat kursi tetap kosong. Jadi angka ini terutama disebabkan oleh pemotongan daftar menjadi tiga pilihan: murid yang ketiga pilihannya penuh tidak diterima, meskipun ada kursi kosong di sekolah lain. Kekurangan kursi hanya menjelaskan 5 poin persentase. Dalam praktik, calon murid yang tidak lolos seleksi disalurkan oleh pemerintah daerah ke sekolah lain (Kemendikdasmen, 2025, Pasal 50 ayat 1).

### 4.2 Dampak strategi "main aman" (E2)

![Gambar 1](../hasil/revisi/gambar1_dampak_strategi.png)

**Gambar 1.** Persentase murid jujur yang tidak diterima di jalur domisili menurut fraksi murid yang bermain strategi. Murid strategis memakai strategi terbaik untuk mekanismenya (rerata ± simpangan baku, 30 instans per titik).

**Tabel 4.** Persentase murid tidak diterima di jalur domisili menurut kelompok dan fraksi murid strategis (rerata ± simpangan baku, 30 instans). Kolom terakhir adalah selisih berpasangan murid jujur (Boston − DA) dengan IK 95%.

| Fraksi strategis | DA: jujur | DA: strategis | Boston: jujur | Boston: strategis | Selisih murid jujur, Boston − DA [IK 95%] |
| --- | --- | --- | --- | --- | --- |
| 0% | 28,0 ± 3,1 | – | 29,3 ± 3,0 | – | 1,3 [1,1; 1,4] |
| 25% | 29,4 ± 3,2 | 4,4 ± 1,5 | 34,3 ± 3,4 | 6,7 ± 2,1 | 5,0 [4,7; 5,2] |
| 50% | 30,6 ± 3,2 | 8,4 ± 2,0 | 38,9 ± 3,6 | 12,9 ± 2,5 | 8,3 [7,9; 8,7] |
| 75% | 31,6 ± 3,3 | 12,1 ± 2,0 | 42,5 ± 3,6 | 18,7 ± 2,6 | 10,9 [10,4; 11,4] |

**Tabel 5.** Ukuran tambahan E2 (DA / Boston, rerata dari 30 instans)

| Fraksi strategis | Murid jujur di pilihan pertama (%) | Murid strategis di pilihan pertama (%) | Semua murid tidak diterima (%) | Kursi kosong (%) | *Blocking pair* terhadap daftar jujur |
| --- | --- | --- | --- | --- | --- |
| 0% | 43,0 / 53,6 | – / – | 28,0 / 29,3 | 24,3 / 25,6 | 0,0 / 2.162,5 |
| 25% | 42,6 / 50,8 | 42,4 / 50,7 | 23,1 / 27,4 | 19,0 / 23,6 | 0,2 / 1.743,7 |
| 50% | 42,2 / 48,4 | 42,0 / 48,4 | 19,5 / 25,9 | 15,3 / 22,0 | 0,1 / 1.315,8 |
| 75% | 41,9 / 46,5 | 41,6 / 46,2 | 17,0 / 24,7 | 12,6 / 20,7 | 0,1 / 872,2 |

Pada kedua mekanisme, murid yang bermain strategi jauh lebih jarang tidak diterima daripada murid jujur. Jadi insentif untuk bermain strategi ada pada keduanya selama daftar dibatasi tiga pilihan. Perbedaannya terletak pada siapa yang menanggung akibatnya. Pada Boston, murid jujur yang tidak diterima naik 13,2 poin persentase, dari 29,3% menjadi 42,5%, ketika 75% murid bermain strategi. Pada DA, kenaikannya 3,6 poin, dari 28,0% menjadi 31,6%. Selisih berpasangan antara kedua mekanisme naik dari 1,3 poin menjadi 10,9 poin [IK 95%: 10,4; 11,4]. Pola ini sesuai dengan prediksi Pathak dan Sönmez (2008) bahwa pada Boston, murid jujur kehilangan kursi kepada murid yang bermain strategi.

Strategi "main aman" juga punya efek agregat. Pada DA, total murid yang tidak diterima turun dari 28,0% menjadi 17,0% dan kursi kosong turun dari 24,3% menjadi 12,6%, karena murid strategis mencantumkan sekolah yang masih punya kursi. Ini menegaskan bahwa sebagian besar masalah pada *L* = 3 berasal dari daftar yang terpotong (Bagian 4.1).

Keunggulan Boston pada pilihan pertama menyusut, tetapi tidak hilang. Untuk murid jujur, selisihnya turun dari 10,5 poin (53,6% berbanding 43,0%) menjadi 4,6 poin (46,5% berbanding 41,9%) pada fraksi 75%. Murid strategis menunjukkan pola yang sama (46,2% berbanding 41,6%). *Blocking pair* Boston terhadap daftar jujur juga turun dari 2.162,5 menjadi 872,2, sejalan dengan arah hasil Ergin dan Sönmez (2006) bahwa Boston stabil jika semua murid bermain optimal dengan informasi lengkap. Hasil tersebut berlaku untuk kesetimbangan penuh, bukan untuk fraksi strategis di antaranya. Pada DA, *blocking pair* terhadap daftar jujur hampir tetap nol (rerata paling tinggi 0,2 per instans).

**Skenario lintas.** Jika kedua mekanisme memakai jarak batas Boston dan sekolah aman di pilihan pertama, strategi tersebut kurang efektif pada DA. Murid strategis DA yang tidak diterima menjadi 20,8%–22,6%, dan murid jujur DA 28,6%–29,4%. Jadi, mengukur manipulasi DA dengan strategi yang dirancang untuk Boston akan meremehkan insentif strategis pada DA.

### 4.3 Uji manipulasi individual (E3)

**Tabel 6.** Akibat manipulasi individual ketika murid lain jujur (600 uji per baris, kecuali baris tanpa kandidat; IK 95% *bootstrap* per instans). Kolom terakhir adalah ukuran perbandingan utama.

| Strategi | *L* | Mekanisme | Untung, % kandidat [IK 95%] | Rugi (%) | Sama (%) | Kandidat (% murid) | Untung, % seluruh murid [IK 95%] |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Aman di pilihan pertama | 3 | DA | 43,3 [37,7; 49,0] | 1,2 | 55,5 | 42,4 | 18,5 [15,8; 21,3] |
| Aman di pilihan pertama | 3 | Boston | 61,0 [56,5; 65,5] | 0,5 | 38,5 | 35,8 | **21,8** [19,9; 23,8] |
| Aman di pilihan pertama | 15 | DA | 0,0 [0,0; 0,0] | 1,0 | 99,0 | 37,9 | 0,0 [0,0; 0,0] |
| Aman di pilihan pertama | 15 | Boston | 54,0 [49,2; 58,5] | 0,5 | 45,5 | 35,7 | 19,4 [17,4; 21,5] |
| Aman di pilihan terakhir | 3 | DA | 98,7 [97,7; 99,5] | 0,8 | 0,5 | 18,7 | **18,4** [16,8; 20,0] |
| Aman di pilihan terakhir | 3 | Boston | 58,2 [50,5; 65,3] | 0,0 | 41,8 | 8,0 | 4,8 [3,8; 5,9] |
| Aman di pilihan terakhir | 15 | DA dan Boston | tidak ada kandidat (sekolah aman sudah ada di daftar) | – | – | 0,0 | 0,0 |
| Tukar pilihan 1–2 | 3 | DA | 0,0 [0,0; 0,0] | 31,2 | 68,8 | 100,0 | 0,0 [0,0; 0,0] |
| Tukar pilihan 1–2 | 3 | Boston | 7,5 [5,8; 9,2] | 57,3 | 35,2 | 100,0 | 7,5 [5,8; 9,2] |
| Tukar pilihan 1–2 | 15 | DA | 0,0 [0,0; 0,0] | 30,0 | 70,0 | 100,0 | 0,0 [0,0; 0,0] |
| Tukar pilihan 1–2 | 15 | Boston | 7,5 [5,8; 9,2] | 57,3 | 35,2 | 100,0 | 7,5 [5,8; 9,2] |

Pada DA tanpa batas pilihan (*L* = 15), tidak ada satu pun uji manipulasi yang menguntungkan. Hasil empiris ini konsisten dengan sifat *strategy-proof* DA (Dubins & Freedman, 1981; Roth, 1982). Dengan batas tiga pilihan, situasinya berbeda. Bagi murid yang tiga pilihan jujurnya tidak memuat sekolah aman, menaruh sekolah aman di pilihan terakhir hampir selalu menguntungkan pada DA (98,7% kandidat) dan hampir tidak pernah merugikan. Strategi ini setara dengan jaring pengaman. Temuan ini sesuai dengan analisis daftar terbatas (Haeringer & Klijn, 2009) dan dengan perilaku memasukkan sekolah aman yang diamati Calsamiglia dkk. (2010). Pada DA, menaruh sekolah aman di pilihan pertama memberi persentase untung terhadap seluruh murid yang hampir sama (18,5%), karena pilihan di atas sekolah aman umumnya memang tidak terjangkau oleh murid tersebut.

Persentase per kandidat tidak dapat dibandingkan antarmekanisme, karena kumpulan kandidatnya berbeda. Jika diukur terhadap seluruh murid dan dengan strategi terbaik untuk masing-masing mekanisme, insentif manipulasi pada Boston (21,8% [19,9; 23,8]) sedikit lebih tinggi daripada DA (18,4% [16,8; 20,0]). Selisihnya 3,4 poin, dan IK keduanya hampir tidak beririsan. Jadi, dengan batas tiga pilihan, insentif pada Boston kemungkinan sedikit lebih besar, tetapi selisihnya jauh lebih kecil daripada perbedaan akibatnya bagi murid jujur (10,9 poin, Bagian 4.2). Penelitian ini **tidak** menunjukkan bahwa Boston jauh lebih mudah dimanipulasi daripada DA. Perbedaan yang kokoh adalah akibatnya bagi murid lain (Bagian 4.2), serta bentuk manipulasinya. Pada Boston, menukar dua pilihan teratas menguntungkan 7,5% murid tetapi merugikan 57,3%, sehingga strategi pada Boston lebih berisiko bagi keluarga yang salah menebak. Pada DA, strategi ini tidak pernah menguntungkan. Hasil Boston identik untuk *L* = 3 dan *L* = 15 pada strategi tukar karena putaran pertama dan kedua Boston tidak bergantung pada pilihan ketiga dan seterusnya.

### 4.4 Kompleksitas dan skalabilitas (E4)

![Gambar 2](../hasil/revisi/gambar2_waktu_eksekusi.png)

**Gambar 2.** Waktu eksekusi (kiri) dan waktu per lamaran (kanan) terhadap jumlah murid, dengan *m* = *n*/200 sehingga *c* ≈ 190 tetap (rerata ± simpangan baku, 5 instans)

![Gambar 3](../hasil/revisi/gambar3_sapuan_kuota.png)

**Gambar 3.** Waktu eksekusi (kiri) dan waktu per lamaran (kanan) terhadap kuota per sekolah *c*, dengan *n* = 20.000 tetap (rerata ± simpangan baku, 5 instans; sumbu *x* logaritmik)

**Tabel 7.** Waktu eksekusi, lamaran per murid, dan waktu per lamaran (rerata ± simpangan baku dari 5 instans; median 3 pengukuran per instans)

| *n* | *m* | *c* | Waktu DA (detik) | Waktu Boston (detik) | Lamaran per murid, DA / Boston | Mikrodetik per lamaran, DA / Boston |
| --- | --- | --- | --- | --- | --- | --- |
| 1.000 | 5 | 190 | 0,0012 ± 0,0003 | 0,0006 ± 0,0000 | 1,51 / 1,47 | 0,80 / 0,40 |
| 2.000 | 10 | 190 | 0,0023 ± 0,0002 | 0,0011 ± 0,0001 | 1,57 / 1,52 | 0,74 / 0,37 |
| 5.000 | 25 | 190 | 0,0073 ± 0,0004 | 0,0032 ± 0,0002 | 1,84 / 1,75 | 0,79 / 0,36 |
| 10.000 | 50 | 190 | 0,0166 ± 0,0011 | 0,0062 ± 0,0003 | 1,99 / 1,86 | 0,84 / 0,33 |
| 20.000 | 100 | 190 | 0,0361 ± 0,0013 | 0,0137 ± 0,0005 | 2,13 / 1,97 | 0,85 / 0,35 |
| 50.000 | 250 | 190 | 0,1038 ± 0,0071 | 0,0356 ± 0,0009 | 2,26 / 2,07 | 0,92 / 0,34 |
| 20.000 | 760 | 25 | 0,0398 ± 0,0018 | 0,0139 ± 0,0005 | 2,39 / 2,18 | 0,83 / 0,32 |
| 20.000 | 380 | 50 | 0,0390 ± 0,0015 | 0,0138 ± 0,0007 | 2,31 / 2,11 | 0,85 / 0,33 |
| 20.000 | 190 | 100 | 0,0366 ± 0,0015 | 0,0129 ± 0,0002 | 2,22 / 2,03 | 0,83 / 0,32 |
| 20.000 | 95 | 200 | 0,0349 ± 0,0010 | 0,0132 ± 0,0006 | 2,11 / 1,95 | 0,83 / 0,34 |
| 20.000 | 48 | 395 | 0,0352 ± 0,0019 | 0,0132 ± 0,0009 | 2,02 / 1,88 | 0,87 / 0,35 |
| 20.000 | 24 | 791 | 0,0315 ± 0,0018 | 0,0129 ± 0,0002 | 1,80 / 1,70 | 0,87 / 0,38 |

Pada sapuan *n* (enam baris pertama), *c* tetap sekitar 190, sehingga faktor log *c* pada O(*nL* log *c*) konstan. Waktu DA naik sekitar 86 kali ketika *n* naik 50 kali. Kenaikan ini terutama dijelaskan oleh jumlah lamaran, bukan oleh faktor logaritmik. Lamaran per murid naik dari 1,51 menjadi 2,26, sehingga total lamaran naik sekitar 75 kali. Sisanya berasal dari sedikit kenaikan waktu per lamaran pada *n* besar, kemungkinan karena efek memori pada matriks prioritas yang membesar. Dugaan ini belum diuji secara langsung. Hasil ini tetap berada dalam batas O(*nL* log *c*), karena lamaran per murid tidak pernah melebihi *L* = 3.

Sapuan *c* dengan *n* tetap (enam baris terakhir) menguji faktor log *c* secara langsung. Waktu per lamaran DA tidak menunjukkan tren naik (0,83–0,87 mikrodetik) ketika *c* naik dari 25 menjadi 791. Pada rentang ini, biaya log *c* operasi *heap* tidak terlihat, karena tertutup oleh *overhead* interpreter Python per lamaran. Waktu total justru turun ketika *c* naik, karena lamaran per murid turun dari 2,39 menjadi 1,80.

Boston sekitar 2,9 kali lebih cepat pada *n* = 50.000. Jumlah lamarannya hanya sekitar 8% lebih sedikit, jadi sebagian besar selisih kemungkinan berasal dari biaya per operasi. Boston mengelompokkan pelamar dengan pengurutan NumPy, sedangkan DA melakukan operasi *heap* Python untuk setiap lamaran. Keduanya tetap punya perulangan Python per pelamar, sehingga besar konstanta ini bergantung pada gaya implementasi. Waktu Boston naik sekitar 62 kali untuk kenaikan *n* 50 kali, dengan waktu per lamaran yang hampir tetap (0,32–0,40 mikrodetik). Untuk ukuran hingga 50.000 murid yang diuji, DA selesai dalam sekitar 0,1 detik dan Boston sekitar 0,04 detik, sehingga waktu komputasi bukan alasan untuk memilih salah satunya.

### 4.5 Distribusi menurut lokasi tempat tinggal (E6)

**Tabel 8.** Hasil murid jujur menurut kuintil jarak ke sekolah bermutu tinggi terdekat (DA / Boston, rerata dari 30 instans). K1 adalah 20% murid yang tinggal paling dekat ke sekolah bermutu tinggi. Pada fraksi 50%, murid strategis memakai strategi terbaik untuk mekanismenya.

| Fraksi strategis | Kuintil | Murid jujur diterima di jalur domisili (%) | Murid jujur diterima di sekolah bermutu tinggi (%) | Rerata mutu sekolah yang didapat |
| --- | --- | --- | --- | --- |
| 0% | K1 | 97,0 / 91,2 | 82,0 / 74,8 | 0,84 / 0,83 |
| 0% | K2 | 65,4 / 63,9 | 12,4 / 18,1 | 0,58 / 0,61 |
| 0% | K3 | 63,3 / 60,0 | 0,5 / 1,7 | 0,51 / 0,52 |
| 0% | K4 | 64,5 / 65,1 | 0,1 / 0,3 | 0,49 / 0,51 |
| 0% | K5 | 69,5 / 73,2 | 0,0 / 0,0 | 0,45 / 0,47 |
| 50% | K1 | 96,6 / 88,2 | 81,7 / 73,2 | 0,84 / 0,83 |
| 50% | K2 | 63,2 / 51,8 | 12,1 / 14,0 | 0,58 / 0,59 |
| 50% | K3 | 60,5 / 49,3 | 0,4 / 0,7 | 0,51 / 0,50 |
| 50% | K4 | 61,1 / 54,3 | 0,1 / 0,1 | 0,50 / 0,50 |
| 50% | K5 | 65,7 / 61,8 | 0,0 / 0,0 | 0,45 / 0,46 |

Prioritas jarak punya konsekuensi distributif, dan DA memperkuatnya dibanding Boston. Ketika semua murid jujur, 82,0% murid K1 diterima di sekolah bermutu tinggi pada DA, dibanding 74,8% pada Boston. Sebaliknya, murid K2 lebih sering mendapat sekolah bermutu tinggi pada Boston (18,1% berbanding 12,4%), karena Boston memberi bobot pada siapa yang menaruh sekolah itu di pilihan pertama. Boston juga menerima sedikit lebih banyak murid yang tinggal paling jauh (K4: 65,1% berbanding 64,5%; K5: 73,2% berbanding 69,5%), dan rerata mutu sekolah mereka sedikit lebih tinggi. Murid K3–K5 hampir tidak pernah mendapat sekolah bermutu tinggi pada kedua mekanisme.

Ketika separuh murid bermain strategi, murid **jujur** lebih sering diterima pada DA di setiap kuintil, dengan selisih 3,9 sampai 11,3 poin persentase. Jadi, perlindungan DA terhadap murid jujur (Bagian 4.2) berlaku di semua lokasi. Namun, ketika semua murid jujur, pilihan DA berarti kursi sekolah bermutu tinggi makin terkonsentrasi pada murid yang tinggal paling dekat. Temuan ini sejalan dengan perhatian Calsamiglia dan Güell (2018) terhadap peran prioritas lingkungan dalam mekanisme Boston di Barcelona.

### 4.6 Analisis sensitivitas (E5)

**Tabel 9.** Hasil E5 menurut pengaturan parameter (DA / Boston; rerata dari 10 instans). Uji manipulasi memakai strategi terbaik untuk tiap mekanisme (30 instans × 10 murid), dan dilaporkan sebagai persentase seluruh murid yang untung dengan IK 95% *bootstrap*. Kolom terakhir adalah persentase per kandidat, hanya sebagai informasi.

| Pengaturan | Murid dengan *justified envy* (%) | Murid di pilihan pertama, semua jujur (%) | Murid jujur tidak diterima, 50% strategis (%) | Untung, % seluruh murid, DA | Untung, % seluruh murid, Boston | Untung, % kandidat, DA / Boston |
| --- | --- | --- | --- | --- | --- | --- |
| Dasar (kapasitas 0,95; mutu 6; *noise* 1,5; *L* = 3) | 0,0 / 14,9 | 51,4 / 59,8 | 24,1 / 31,9 | 19,2 [17,8; 20,5] | 20,8 [18,1; 23,7] | 97,7 / 53,7 |
| Kapasitas 0,80 × *n* | 0,0 / 17,9 | 44,0 / 53,1 | 33,2 / 42,2 | 28,2 [27,0; 29,3] | 29,5 [26,7; 32,2] | 99,7 / 65,3 |
| Kapasitas 1,10 × *n* | 0,0 / 12,3 | 58,5 / 65,8 | 16,8 / 22,2 | 12,8 [11,3; 14,3] | 15,4 [13,4; 17,3] | 98,7 / 48,7 |
| Bobot mutu 0 | 0,0 / 7,6 | 75,6 / 82,0 | 13,9 / 17,6 | 13,5 [12,2; 14,8] | 14,9 [13,3; 16,5] | 98,7 / 72,0 |
| Bobot mutu 3 | 0,0 / 10,9 | 65,0 / 72,6 | 17,1 / 22,4 | 15,3 [14,1; 16,6] | 16,4 [14,7; 18,0] | 99,3 / 60,7 |
| Bobot mutu 12 | 0,0 / 23,2 | 35,6 / 43,9 | 39,9 / 49,8 | 32,2 [30,1; 34,4] | 36,0 [33,0; 38,9] | 99,3 / 65,3 |
| *Noise* 0,5 | 0,0 / 13,4 | 50,4 / 55,0 | 27,5 / 35,0 | 22,6 [20,8; 24,4] | 25,6 [22,6; 28,6] | 99,7 / 58,3 |
| *Noise* 3,0 | 0,0 / 14,4 | 54,7 / 66,8 | 19,7 / 26,3 | 14,8 [13,8; 15,9] | 16,3 [14,7; 17,9] | 98,7 / 53,0 |
| *L* = 1 | 0,0 / 0,0 | 59,8 / 59,8 | 44,0 / 44,0 | 38,7 [36,5; 40,7] | 38,7 [36,5; 40,7] | 99,0 / 99,0 |
| *L* = 2 | 0,0 / 9,2 | 53,4 / 59,8 | 31,0 / 37,6 | 25,6 [24,1; 27,2] | 25,6 [22,9; 28,5] | 99,3 / 65,7 |
| *L* = 4 | 0,0 / 18,1 | 50,7 / 59,8 | 19,9 / 27,4 | 15,7 [14,6; 16,9] | 19,7 [17,2; 22,5] | 99,0 / 51,0 |
| *L* = 5 | 0,0 / 19,7 | 50,5 / 59,8 | 17,0 / 23,6 | 13,3 [12,1; 14,5] | 19,2 [16,6; 21,9] | 99,0 / 49,3 |

Angka absolut E5 berbeda dari E1 karena ukuran instansnya lebih kecil (25 sekolah di wilayah yang sama), sehingga yang bermakna adalah perbandingan DA dan Boston dalam satu baris. Baris dasar E5 memakai konfigurasi yang sama dengan E3 pada *L* = 3, tetapi dengan instans dan jumlah sampel lain. Persentase untung terhadap seluruh murid pada kedua eksperimen berdekatan (DA 19,2% dan 18,4%; Boston 20,8% dan 21,8%), dan IK-nya tumpang tindih.

Pada semua pengaturan dengan *L* ≥ 2, tiga temuan bertahan:

- DA tidak menghasilkan *justified envy*, sedangkan Boston menghasilkan 7,6% sampai 23,2% murid dengan *justified envy*.
- Boston unggul pada pilihan pertama jika semua murid jujur.
- Saat separuh murid bermain strategi, murid jujur yang tidak diterima selalu lebih banyak pada Boston, dengan selisih 3,6 sampai 9,9 poin.

Untuk *L* = 2 dan *L* = 3, serta pada semua variasi kapasitas, mutu, dan *noise*, insentif manipulasi terhadap seluruh murid pada Boston sama atau sedikit lebih tinggi daripada DA, dengan IK yang tumpang tindih. Tumpang tindih ini tidak membuktikan bahwa keduanya setara, tetapi menunjukkan selisihnya kecil. Insentif ini turun pada DA ketika jumlah pilihan dinaikkan: dari 25,6% pada *L* = 2 menjadi 13,3% pada *L* = 5. Pada Boston, penurunannya lebih kecil (25,6% menjadi 19,2%). Baru pada *L* = 4 dan *L* = 5, IK DA berada di bawah IK Boston. Pengaturan *L* = 1 berperan sebagai uji kewajaran. Dengan satu pilihan, DA dan Boston identik, dan hasil simulasinya memang sama persis.

### 4.7 Implikasi dan keterbatasan

Hasil simulasi mendukung empat implikasi bagi perancangan aturan pemrosesan pilihan jalur domisili SMP. Implikasi ini bersifat bersyarat pada model:

1. Memproses pilihan dengan DA menghilangkan kasus murid ditolak padahal murid yang tinggal lebih jauh diterima di sekolah yang sama. Implikasi ini berlaku untuk jenjang yang prioritasnya jarak, bukan untuk SMA.
2. Dengan daftar terbatas, kedua mekanisme memberi insentif strategis yang besarnya berbeda tipis. Perbedaan yang lebih besar terletak pada akibatnya: pada DA, strategi murid lain jauh lebih sedikit merugikan murid jujur (kenaikan 3,6 poin berbanding 13,2 poin pada Boston). Pada DA, strategi yang menguntungkan cukup sederhana dan dapat disampaikan sebagai saran umum: cantumkan satu sekolah aman di pilihan terakhir.
3. Menambah jumlah pilihan yang boleh diisi mengurangi insentif strategis pada DA, dan juga mengurangi jumlah murid yang tidak diterima. Pada DA tanpa batas pilihan, insentif itu hilang sama sekali.
4. Ketika semua murid jujur, DA memusatkan kursi sekolah bermutu tinggi pada murid yang tinggal paling dekat, dibanding Boston. Perbandingan ini memakai Boston dengan pelaporan jujur. Jika murid Boston bermain strategi, hasilnya bergeser ke arah DA (Ergin & Sönmez, 2006). Sumbernya adalah aturan prioritas jarak, dan DA menerapkan aturan itu secara konsisten. Jika pemerataan akses menjadi tujuan, hal ini perlu diimbangi lewat jalur lain, misalnya afirmasi.

Penerapan DA juga punya prasyarat administratif. Algoritma ini dijalankan sekali setelah pendaftaran ditutup, sehingga peringkat yang ditampilkan selama pendaftaran hanya bersifat sementara. Hasil dan alasan penolakan perlu dapat dijelaskan kepada orang tua untuk menangani sanggahan. Aturan pemrosesan juga perlu dimuat dalam petunjuk teknis daerah.

Penelitian ini punya beberapa keterbatasan:

- **Data sintetis.** Sebaran murid, sekolah, dan preferensi tidak berasal dari data penerimaan riil, sehingga angka persentase tidak boleh dibaca sebagai kondisi daerah tertentu. Analisis sensitivitas menunjukkan arah temuan bertahan pada rentang parameter yang diuji, tetapi rentang itu tidak mencakup sebaran murid yang mengelompok di pusat kota atau kuota sekolah yang berbeda-beda.
- **Prioritas disederhanakan.** Prioritas hanya berdasarkan jarak, dengan pemecah seri acak menggantikan usia. Interaksi dengan jalur afirmasi, prestasi, dan mutasi serta penyaluran pascaseleksi tidak dimodelkan.
- **Jarak Euclidean.** Jarak dihitung sebagai garis lurus, bukan jarak tempuh di jaringan jalan.
- **Strategi terbatas.** Hanya tiga bentuk strategi yang diuji, dengan informasi statis dari kondisi semua murid jujur. Strategi lain atau perilaku kesetimbangan dapat memberi angka berbeda.
- **Mekanisme riil tidak diteliti.** Penelitian ini tidak meneliti algoritma yang dipakai daerah mana pun. DA dan Boston dipakai sebagai dua aturan pemrosesan yang mungkin. Petunjuk teknis daerah perlu dikaji untuk menempatkan sistem riil di antara keduanya.
- **Pengukuran waktu.** Waktu bergantung pada bahasa pemrograman dan gaya implementasi. Konstanta yang dilaporkan berlaku untuk implementasi Python ini.

## 5. Kesimpulan

Penelitian ini membandingkan Gale-Shapley *Deferred Acceptance* dan *Boston Mechanism* untuk penempatan murid jalur domisili SMP melalui analisis kompleksitas dan simulasi sintetis hingga 10.000 murid, serta uji skalabilitas hingga 50.000 murid. DA selalu menghasilkan penempatan stabil, sedangkan pada Boston 18,4% murid mengalami *justified envy*. Boston menempatkan lebih banyak murid di pilihan pertama jika semua murid jujur. Keunggulan ini menyusut, tetapi tidak hilang, ketika murid bermain strategi. Dengan batas tiga pilihan, kedua mekanisme memberi insentif strategis yang besarnya berbeda tipis: strategi "main aman" dalam bentuk terbaiknya menguntungkan sekitar 18% seluruh murid pada DA dan 22% pada Boston. Pada DA tanpa batas pilihan, tidak ada yang diuntungkan. Perbedaan terbesar terletak pada siapa yang menanggung akibatnya. Ketika 75% murid bermain strategi, murid jujur yang tidak diterima pada Boston 10,9 poin persentase lebih banyak daripada pada DA. Temuan tentang stabilitas, pilihan pertama, dan beban murid jujur bertahan pada semua variasi kapasitas, bobot mutu, *noise*, dan jumlah pilihan dua sampai lima yang diuji. Selisih insentif yang tipis juga bertahan, kecuali pada empat dan lima pilihan, ketika insentif DA lebih rendah. Di sisi lain, ketika semua murid jujur, DA memusatkan kursi sekolah bermutu tinggi pada murid yang tinggal paling dekat. Analisis distribusi ini tidak diuji pada variasi parameter. Secara komputasi, DA berjalan dalam O(*nL* log *c*) dan Boston dalam O(*Ln* log *n*). Pada pengukuran, waktu DA terutama mengikuti jumlah lamaran, dan untuk 50.000 murid DA selesai dalam sekitar 0,1 detik dan Boston sekitar 0,04 detik.

Penelitian selanjutnya dapat menguji kedua algoritma pada data penerimaan riil yang dianonimkan, mengkaji petunjuk teknis daerah untuk memetakan mekanisme yang benar-benar dipakai, memakai jarak tempuh jalan, dan memodelkan beberapa jalur sekaligus beserta penyaluran pascaseleksi.

---

## Pernyataan Ketersediaan Data

Penelitian ini tidak memakai data pribadi. Seluruh hasil dalam naskah dibangkitkan oleh `kode/simulasi_revisi.py` dengan *seed* tetap, yang memakai fungsi algoritma dari `kode/simulasi_ppdb.py`. Tabel 3–9 dibangkitkan langsung dari keluaran oleh `kode/tabel_revisi.py`, dan Gambar 1–3 oleh `kode/gambar_revisi.py`. Kebenaran implementasi diuji oleh `kode/uji_algoritma.py`. Perintah reproduksi: `python simulasi_revisi.py`, lalu `python tabel_revisi.py` dan `python gambar_revisi.py`, dijalankan di folder `kode/`. Keluaran tersimpan di `hasil/revisi/`. Kode dan keluaran tersedia di [tautan repositori, diisi penulis].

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

Abdulkadiroğlu, A., Che, Y.-K., & Yasuda, Y. (2011). Resolving conflicting preferences in school choice: The "Boston mechanism" reconsidered. *American Economic Review, 101*(1), 399–410. https://doi.org/10.1257/aer.101.1.399

Abdulkadiroğlu, A., Pathak, P. A., & Roth, A. E. (2005). The New York City high school match. *American Economic Review, 95*(2), 364–367. https://doi.org/10.1257/000282805774670167

Abdulkadiroğlu, A., Pathak, P. A., Roth, A. E., & Sönmez, T. (2005). The Boston public school match. *American Economic Review, 95*(2), 368–371. https://doi.org/10.1257/000282805774669637

Abdulkadiroğlu, A., & Sönmez, T. (2003). School choice: A mechanism design approach. *American Economic Review, 93*(3), 729–747. https://doi.org/10.1257/000282803322157061

Balinski, M., & Sönmez, T. (1999). A tale of two mechanisms: Student placement. *Journal of Economic Theory, 84*(1), 73–94. https://doi.org/10.1006/jeth.1998.2469

Calsamiglia, C., & Güell, M. (2018). Priorities in school choice: The case of the Boston mechanism in Barcelona. *Journal of Public Economics, 163*, 20–36. https://doi.org/10.1016/j.jpubeco.2018.04.011

Calsamiglia, C., Haeringer, G., & Klijn, F. (2010). Constrained school choice: An experimental study. *American Economic Review, 100*(4), 1860–1874. https://doi.org/10.1257/aer.100.4.1860

Chen, Y., & Sönmez, T. (2006). School choice: An experimental study. *Journal of Economic Theory, 127*(1), 202–231. https://doi.org/10.1016/j.jet.2004.10.006

Cormen, T. H., Leiserson, C. E., Rivest, R. L., & Stein, C. (2022). *Introduction to algorithms* (Edisi ke-4). MIT Press.

Dubins, L. E., & Freedman, D. A. (1981). Machiavelli and the Gale-Shapley algorithm. *The American Mathematical Monthly, 88*(7), 485–494. https://doi.org/10.1080/00029890.1981.11995301

Ergin, H., & Sönmez, T. (2006). Games of school choice under the Boston mechanism. *Journal of Public Economics, 90*(1–2), 215–237. https://doi.org/10.1016/j.jpubeco.2005.02.002

Gale, D., & Shapley, L. S. (1962). College admissions and the stability of marriage. *The American Mathematical Monthly, 69*(1), 9–15. https://doi.org/10.2307/2312726

Haeringer, G., & Klijn, F. (2009). Constrained school choice. *Journal of Economic Theory, 144*(5), 1921–1947. https://doi.org/10.1016/j.jet.2009.05.002

Kementerian Pendidikan Dasar dan Menengah Republik Indonesia. (2025). *Peraturan Menteri Pendidikan Dasar dan Menengah Nomor 3 Tahun 2025 tentang Sistem Penerimaan Murid Baru* (Berita Negara Republik Indonesia Tahun 2025 Nomor 134). https://peraturan.bpk.go.id/Details/315671

Kesten, O. (2010). School choice with consent. *The Quarterly Journal of Economics, 125*(3), 1297–1348. https://doi.org/10.1162/qjec.2010.125.3.1297

Pathak, P. A., & Sönmez, T. (2008). Leveling the playing field: Sincere and sophisticated players in the Boston mechanism. *American Economic Review, 98*(4), 1636–1652. https://doi.org/10.1257/aer.98.4.1636

Roth, A. E. (1982). The economics of matching: Stability and incentives. *Mathematics of Operations Research, 7*(4), 617–628. https://doi.org/10.1287/moor.7.4.617

Salaputa, N., Leiwakabessy, A. Y., & Titahelu, N. (2025). Penerapan sistem zonasi berbasis web untuk pengambilan keputusan penerimaan peserta didik SMU sederajat Rayon Seram Utara Barat. *Jurnal ISOMETRI, 4*(1), 66–74. https://ojs3.unpatti.ac.id/index.php/isometri/article/view/13131

Sandra, R. P., Syamsi, A., Azmi, A., Febriani, N., Apriliyanti, R., & Nerurkar, P. (2025). The implementation of the Gale-Shapley algorithm in school admission preferences: An analysis of matching efficiency and allocation equity. *IJMURHICA, 8*(4), 703–715. https://ijmurhica.ppj.unp.ac.id/index.php/ijmurhica/article/view/409
