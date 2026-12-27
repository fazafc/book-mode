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

## Istilah penulis

Kata yang memang dipakai penulis dipertahankan, termasuk istilah asing dan istilah kantornya. Pembaca umum dibantu lewat `glosarium`, bukan dengan mengganti katanya atau menjelaskan di tengah kalimat.

## Rujukan di dalam cerita

Buka dengan asalnya, lalu hasilnya, dalam bahasa cerita: "Umumnya tidak, menurut 23 studi yang dirangkum tim Stutz." Ganti-ganti bentuknya. Mengganti satu rumus dengan rumus lain ("Tim X menggabungkan N studi, dan ...") sama kakunya; `gaya.py` menghitung rumus yang berulang. Judul lengkapnya cukup di catatan kecil, yang dibuat otomatis oleh `rakit`.
