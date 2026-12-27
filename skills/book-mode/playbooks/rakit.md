# Merakit

1. Versi baca bernomor: `draf.py selesai <folder>`; ia memeriksa, menyegel, merakit Word, EPUB, dan PDF tanpa menimpa draf lama. Rakit saja: `buku.py rakit <folder> --draf`. Versi akhir: tanpa `--draf`; ditolak kalau masih ada ERROR atau bab yang belum final.
2. Hasilnya `.docx` dan `.epub` di `hasil/`. `[S1]` diganti nomor yang bisa diklik, dan daftar Sumber dibuat dari `sumber.json`. Tiap sumber juga muncul sebagai catatan kecil di bawah paragraf (EPUB) atau di kaki halaman (Word), sekali per bab. Judul bab diberi "Bab N." otomatis, jadi jangan menulis nomornya di naskah. Penanda `[PENGALAMAN]` dan `[CONTOH]` dihapus. Edit naskah di `bab/`, bukan di `hasil/`.
3. Lihat hasilnya: `~/.claude/skills/deck-mode/scripts/render.sh hasil/<nama>.docx <folder render>`. Periksa judul bab, daftar isi, dan pergantian halaman. Daftar isi Word kosong sampai diperbarui: buka di Word, klik daftar isi, pilih Update Field.
4. PDF untuk dibagikan: `scripts/pdf.py hasil/<buku>.epub hasil/<buku>.pdf` (A5, perlu Google Chrome). Lihat halamannya sebelum dikirim. Sampul, subjudul, halaman depan, dan halaman belakang diisi di `buku.json`. Tampilan EPUB diatur di `aset/buku.css`. Word belum memakai gambar sampul. Ukuran buku cetak dan halaman hak cipta dikerjakan terpisah setelah naskah final.
5. EPUB belum divalidasi. Sebelum dijual, periksa dengan `epubcheck` (perlu dipasang, minta izin dulu).
6. Gambar: `![keterangan](gambar/x.png){alt="..."}`. Keterangan memuat sumber data dan batasnya.
7. ISBN, izin kutipan, dan aturan penerbit soal bantuan AI berubah. Baca aturan resmi yang berlaku saat itu, mulai dari Perpusnas, dan sebutkan tanggal pengecekannya. Jangan menjawab dari ingatan.
