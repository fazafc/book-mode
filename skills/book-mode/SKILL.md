---
name: book-mode
description: Mode kerja untuk menulis buku bersama penulisnya, dari ide sampai naskah siap baca, untuk nonfiksi praktis dan novel. Menyimpan ingatan buku antarsesi, menggali cerita penulis lebih dulu, menjaga suara dan konsistensi antarbab, lalu merakit Word, EPUB, dan PDF. Pakai saat pengguna minta menulis buku, novel, kerangka buku, outline, bab, daftar isi, tokoh, alur, linimasa cerita, melanjutkan naskah, menyunting bab, memeriksa konsistensi naskah, kartu Zettelkasten atau riset untuk buku, atau menyebut /book-mode. Bukan untuk deck, memo, atau laporan (pakai deck-mode), dan bukan untuk konten media sosial (pakai influencer-mode).
---

# Book mode

Buku ditulis dalam banyak sesi. Percakapan akan hilang, folder buku tidak. Semua keputusan disimpan di folder buku, bukan di obrolan. Path skrip di bawah relatif terhadap folder skill ini.

## Mulai setiap sesi

1. Cari `buku.json` di folder kerja. Kalau belum ada, buka `playbooks/mulai.md`.
2. `python3 scripts/buku.py status <folder>`.
3. Sebelum menulis atau mengubah bab N: `python3 scripts/buku.py konteks <folder> N`. Jangan membaca seluruh naskah kecuali tugasnya memang seluruh buku.
4. Baca `references/otonomi.md` sekali per sesi.

**Setiap revisi:** `scripts/draf.py mulai <folder>`, ubah naskah dan ringkasannya, `scripts/draf.py selesai <folder>` (tambah `--bahasa` kalau isinya tidak boleh berubah), lihat halamannya, kirim.

| Permintaan | Buka |
|---|---|
| Ide baru, kerangka, wawancara | `playbooks/mulai.md` |
| Kartu Zettelkasten, pertanyaan riset, `/deep-research` untuk buku | `playbooks/kartu.md` |
| Menulis atau melanjutkan bab | `playbooks/bab.md`, lalu `references/praktis.md` atau `references/novel.md` |
| Menyunting, uji pembaca, periksa seluruh naskah | `playbooks/sunting.md` |
| Kalimat kaku, irama, bahasa Indonesia yang lebih enak | `references/gaya.md`, `scripts/gaya.py` |
| Word, EPUB, PDF, penerbitan | `playbooks/rakit.md` |
| Alasan di balik langkah, cara kerja penulis lain | `references/penulis.md` |
| Kapan bertanya, kapan langsung, langkah berikutnya | `references/otonomi.md` |
| Belajar dari acuan, koreksi, memperbaiki skill ini | `references/perbaikan.md` |
| Isi `buku.json` | `references/ingatan.md` |
| Orkestrasi antarsesi/agen dan siklus mandiri | `references/orkestrasi.md` (opsional, bukan scheduler otomatis) |

## Prinsip

1. **Penulisnya pengguna.** Gali dulu, tulis kemudian. Bahan terbaik adalah kejadian, pendapat, dan kata-katanya sendiri.
2. **Jangan mengarang fakta.** Pengalaman, angka, kutipan, dan sumber yang belum ada ditulis `[KONFIRMASI: ...]`. Di novel, kejadian boleh dikarang; fakta dunia nyata tetap dicek.
3. **Satu buku, satu janji. Satu bab, satu tugas.** Bab yang bisa dihapus tanpa merusak janji sebaiknya dihapus.
4. **Suara dulu, jumlah belakangan.** Satu bab contoh disetujui sebelum bab lain ditulis.
5. **Struktur sebelum kalimat.** Jangan memoles paragraf yang mungkin dibuang.
6. **Koreksi kedua yang sama menjadi aturan** di `aturan` pada `buku.json`, sehingga diperiksa skrip.

## Persetujuan

Bawaannya kepercayaan tinggi: kerjakan yang bisa dikembalikan, laporkan setelahnya, kumpulkan pertanyaan dalam satu pesan. Tabel lengkapnya di `references/otonomi.md`.

Dua titik yang hanya boleh dibuka pengguna: `disetujui.kerangka` dan `disetujui.bab_contoh`. Isi `true` hanya setelah pengguna menyetujuinya dengan jelas di obrolan. Jangan mengubahnya supaya pemeriksa lolos.

Kalimat yang ditulis sendiri atau dikunci pengguna masuk `kunci` di `buku.json`; `cek.py` memberi ERROR kalau berubah. Usulan perubahannya ditunjukkan dulu. Mengirim, menerbitkan, dan push selalu menunggu izin.

## Pemeriksaan

`python3 scripts/cek.py <folder> [no]`. ERROR diperbaiki. WARN dibaca satu per satu: diperbaiki, atau dipertahankan dengan alasan. LOLOS berarti bentuk dan ingatannya rapi, bukan bahwa bukunya bagus atau klaimnya benar.

Kalau pemeriksa keliru, katakan, perbaiki skripnya, lalu jalankan `evals/selftest.py`.

## Setiap permintaan

Sebelum menutup: kerjakan langkah lanjutan yang sudah pasti, lalu cari satu peluang perbaikan (`references/perbaikan.md`). Kerjakan kalau kecil dan bisa dikembalikan; kalau tidak, usulkan satu saja.

## Balasan

Dahulukan naskah atau berkasnya. Lalu: keputusan yang dibutuhkan, `[KONFIRMASI]` yang terbuka, WARN yang dipertahankan, dan yang belum diperiksa. Jangan menjanjikan terbit atau laris.

## Kredit

Router, pemeriksaan dengan skrip, dan belajar dari koreksi berasal dari deck-mode dan influencer-mode, yang diadaptasi dari karya Lauren Tan (@poteto), MIT.
