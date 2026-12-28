# Gaya bahasa Indonesia untuk buku

Suara penulis di `suara.txt` selalu menang. Halaman ini membantu kalau kalimatnya sudah benar tapi masih kaku. Angka di bawah hasil ukur dua buku: novel Tere Liye, *Bulan*, dan terjemahan Indonesia *The Almanack of Naval Ravikant* (Eric Jorgenson). Yang dipelajari caranya. Jangan menyalin kalimatnya, jangan menulis "gaya si anu".

| Ukuran | Bulan (novel) | Almanack (terjemahan) | Titik awal nonfiksi hangat |
|---|---|---|---|
| Kata per kalimat, median | 7 | 11 | 7 sampai 11 |
| Kalimat lebih dari 20 kata | 2% | 14% | di bawah 10% |
| "yang" per 1.000 kata | 21 | 33 | di bawah 35 |
| "adalah" per 1.000 kata | 1 | 11 | di bawah 3 |
| Tanda tanya per 100 kalimat | 8 | 6 | 3 sampai 8 |

Ukur naskah: `python3 scripts/gaya.py <folder>`. Angkanya petunjuk, bukan target. Jangan menambah pertanyaan demi angka.

## Yang diambil dari novelnya

- **Kejadian dulu, penjelasan belakangan.** Orang melakukan sesuatu, baru artinya muncul.
- **Kata kerja sehari-hari, bukan kata benda.** "Aku menimbang ulang", bukan "aku melakukan penimbangan ulang".
- **Percakapan memecah penjelasan.** Di nonfiksi, pakai keberatan pembaca: "Tapi aku tidak punya waktu." Ucapan orang nyata hanya dari `cerita-mentah.md`.
- **Akhir bab menarik ke bab berikutnya.** Satu atau dua kalimat, membuka pertanyaan yang memang dijawab setelahnya.
- **Baku tapi ringan.** "tapi" dan "tidak" bisa hidup bersama. Tidak perlu "nggak" atau "sih" di tiap kalimat supaya terasa akrab.

## Yang diambil dari kumpulan gagasannya

- **Satu kalimat pegangan per bab.** Ditulis sebagai kutipan (`>`), bisa berdiri sendiri, dan merangkum isi bab. Satu saja. Kalau semua kalimat dibuat seperti slogan, tidak ada yang diingat.
- **Satu gagasan per bagian.** Pembaca boleh membuka buku di tengah dan tetap mengerti.
- **Akui batasnya.** "Ini yang jalan untukku" lebih dipercaya daripada "ini caranya".

## Jejak terjemahan yang dihindari

| Kaku | Lebih enak |
|---|---|
| Hal ini adalah sesuatu yang penting | Ini penting |
| Orang yang memiliki kebiasaan yang baik | Orang dengan kebiasaan baik |
| Kesalahan yang paling sering dilakukan adalah... | Orang paling sering salah di sini |
| Melakukan perubahan terhadap jadwal | Mengubah jadwal |
| Ketika Anda menemukan bahwa... | Begitu tahu... |

Dua "yang" dalam satu kalimat adalah tanda untuk membaca ulang. Sering kali kalimatnya perlu dibelah dua. Sesudah itu, baca keras-keras. Kalau tersandung, tulis lagi seperti sedang bercerita ke satu orang.

## Alur

- Tiap kalimat menyambung ke kalimat sebelumnya, tiap paragraf mengantar ke paragraf berikutnya. Uji: hapus satu kalimat. Kalau tidak ada yang terasa putus, kalimat itu memang tidak tersambung.
- Leluconnya ditampilkan, bukan dijelaskan. Kalimat setelah lelucon yang menerangkan maksudnya dibuang.
- Kalimat pendek beruntun yang memotong satu pikiran disambung. Sisakan yang memang pukulan.
- Dari penulis acuan ambil bahasanya. Cerita, urutan kejadian, dan sikapnya tetap milik penulis.
- Jangan menambah penghubung yang membawa fakta baru, seperti "sebelum itu" atau "gara-gara itu", kalau urutan atau sebabnya tidak ada di `cerita-mentah.md`.

## Judul dan subjudul harus jelas dari daftar isi

Pembaca melihat judul sebelum isinya. Judul yang baru lucu setelah paragrafnya dibaca membuat orang bertanya "ini judul apa?". Contoh koreksi penulis: "Badan yang tidak kirim undangan rapat" menjadi "Kerjaan bisa menunggu, badan tidak".

1. **Uji tanpa isi.** Baca semua judul berurutan: `grep -n '^#' bab/*.md`. Dari judul saja, orang luar harus bisa menebak bagian itu tentang apa.
2. **Tulis maksudnya, bukan perumpamaannya.** Perumpamaan boleh dipakai kalau maksudnya ikut disebut.
3. **Cocokkan dengan isinya.** Pesan judul dan paragraf harus sama, dan tidak menjanjikan lebih dari buktinya. Kalau judul dibetulkan, paragrafnya ikut dicek.
4. **Jangan mengulang kalimat pertama** bagian itu, dan jangan membocorkan kejutannya.
5. **Yang sudah jelas dibiarkan.** Sesudah mengganti judul, cari judul lamanya di lampiran, ringkasan, dan bahan lain.

## Konsep dijelaskan sebelum dipakai

Kerangka yang mengatur buku (tahap, model, singkatan) dijelaskan di tempat pertama muncul, baru dipakai untuk membagi bab. Lampiran hanya untuk rincian. Urutannya: nama, artinya dalam bahasa sehari-hari, lalu letaknya di buku. Cek juga label di bawah judul bab, karena pembaca melihatnya sebelum penjelasannya.

## Kalimat pendek harus tetap menyebut isinya

Kalimat pendek yang hanya menunjuk ("ini", "itu", "begitu", "isinya") membuat pembaca menebak. Sebut bendanya, walau kalimatnya jadi lebih panjang. Contoh koreksi penulis:

| Terlalu singkat | Setelah dikoreksi |
|---|---|
| Yang ini isinya badanku. | Yang ini isinya laporan tentang hasil general check up badanku. |

Cara memperbaiki, urut dari yang paling sering:

1. **Sebut bendanya.** "Ini yang repot" menjadi "Mencari keluarga di tengah keramaian ternyata yang paling repot".
2. **Sambung dengan alasan atau akibatnya** yang sudah ada di kalimat sebelah: karena, jadi, terus, padahal, supaya.
3. **Gabungkan rentetan.** Tiga kalimat pendek berturut-turut biasanya satu pikiran yang dipotong.
4. **Biarkan** kalau itu pukulan cerita, ucapan orang, pertanyaan ke pembaca, atau peringatan keselamatan. Satu pukulan per bagian, bukan tiap paragraf.

Sesudah selesai, baca ulang khusus sambungannya. "Karena" dan "sejak itu" yang baru ditulis paling sering membawa alasan atau urutan karangan. Skrip hanya melihat kalimat sampai lima kata, jadi kalimat kabur yang lebih panjang tetap dicari dengan mata.

Memanjangkan bukan menambah isi. Fakta, perasaan, dan sebab yang tidak ada di `cerita-mentah.md` tetap tidak boleh muncul. Kata pengisi juga tidak dihitung: kalimat yang panjang karena "pada dasarnya" sama kosongnya.

`gaya.py` menampilkan persen kalimat pendek, yang menunjuk tanpa benda, dan paragraf dengan rentetan. Baca satu per satu; jangan mengejar nol.

## Istilah penulis

Kata yang memang dipakai penulis dipertahankan, termasuk istilah asing dan istilah kantornya. Pembaca umum dibantu lewat `glosarium`, bukan dengan mengganti katanya atau menjelaskan di tengah kalimat.

## Rujukan di dalam cerita

Buka dengan asalnya, lalu hasilnya, dalam bahasa cerita: "Umumnya tidak, menurut 23 studi yang dirangkum tim Stutz." Ganti-ganti bentuknya. Mengganti satu rumus dengan rumus lain ("Tim X menggabungkan N studi, dan ...") sama kakunya; `gaya.py` menghitung rumus yang berulang. Judul lengkapnya cukup di catatan kecil, yang dibuat otomatis oleh `rakit`.
