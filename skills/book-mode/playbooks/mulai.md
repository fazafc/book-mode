# Dari ide ke kerangka

1. **Buat folder.** `python3 scripts/buku.py mulai <folder> praktis|novel`, di tempat yang dipilih pengguna. Jangan di folder skill.
2. **Wawancara.** Maksimal 3 pertanyaan per balasan. Simpan jawaban dengan kata aslinya di `cerita-mentah.md`, bertanggal. Mulai dari kejadian, bukan teori.
   - Praktis: siapa satu orang yang ingin kamu bantu? Apa yang sudah ia coba dan gagal? Kapan kamu sendiri mengalaminya? Apa pendapatmu yang tidak disetujui kebanyakan orang?
   - Novel: siapa tokoh utamanya, apa yang ia inginkan, apa yang menghalanginya? Apa harga yang harus ia bayar? Adegan apa yang sudah terbayang jelas?
   - Setelah wawancara, pecah jawabannya menjadi kartu per `kartu.md`.
   - Praktis: sarankan penulis mengobrol dengan 2 atau 3 calon pembaca tentang pengalaman mereka, bukan meminta pendapat soal ide bukunya. Catat hasilnya di `cerita-mentah.md`.
3. **Suara.** Minta 3 sampai 5 tulisan asli pengguna, simpan di `suara.txt`, dipisah baris `---`. Kalau tidak ada, katakan bahwa suaranya masih tebakan.
4. **Janji buku.** Isi `pembaca`, `janji`, dan `bukan` (yang sengaja tidak dibahas). Tawarkan 3 rumusan janji yang sudutnya berbeda. Pengguna memilih.
   - Praktis: "Setelah membaca, [pembaca] bisa [tindakan] tanpa [hambatan]."
   - Novel: "[Tokoh] harus [tujuan], tapi [halangan], dan taruhannya [akibat]."
5. **Inti.** Peras seluruh buku menjadi satu paragraf di `inti`: dari mana, lewat apa, sampai di mana. Tulis ulang sampai penulis bilang "ya, itu bukunya". Bab yang tidak masuk ke inti dibuang, atau intinya diubah.
6. **Kerangka.** Susun kartu dulu (`buku.py papan`), baru beri nama bab. Tiap bab punya `judul` dan `tugas` satu kalimat. Baca semua `tugas` berurutan: harus membentuk satu argumen atau satu cerita. Catat `setoran`: pertanyaan atau petunjuk yang dibuka, dan bab tempat ia dibayar.
7. **Lubang bahan.** `buku.py papan` menandai bab tanpa kartu cerita. Sebutkan bab yang belum punya cerita, sumber, atau adegan dari pengguna. Tanyakan itu, jangan menambalnya dengan kalimat umum.
8. **Berhenti.** Jalankan `buku.py kerangka <folder>`, tunjukkan `hasil/kerangka.md`, dan minta persetujuan. Setelah disetujui, isi `disetujui.kerangka`.
9. **Bab contoh.** Pilih bab yang bahannya paling kuat, tidak harus Bab 1. Tulis per `bab.md`, minta koreksi suara, catat di `aturan`, lalu isi `disetujui.bab_contoh` setelah disetujui.

Naskah lama yang sudah ada: salin ke `bab/01.md` dan seterusnya, susun `buku.json` dari isinya, buat ringkasan tiap bab, lalu konfirmasi ke pengguna.
