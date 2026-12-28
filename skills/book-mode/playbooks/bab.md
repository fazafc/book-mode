# Menulis satu bab

1. **Baca** `buku.py konteks <folder> N`, bagian terkait di `cerita-mentah.md`, dan satu bab yang suaranya sudah disetujui. Ringkasan BASI diperbarui dulu.
2. **Pembuka dulu.** Tulis 2 atau 3 pembuka dari kartu cerita yang berbeda, pilih satu. Pembuka menentukan urutan bab; kalau belum ketemu, bahannya biasanya kurang.
3. **Rencana bab, 5 sampai 8 baris:** urutkan kartu bab ini, lalu tulis tugas bab, pembuka, urutan bagian atau adegan, bahan asli yang dipakai, setoran yang dibuka atau dibayar, penutup. Kalau bahan asli pengguna kosong, tanya dulu.
4. **Tulis** ke `bab/NN.md`. Satu judul `#`, bagian memakai `##`. Sebelum bab contoh disetujui, satu bab per giliran. Sesudahnya, lanjutkan ke semua bab yang bahannya cukup.
5. **Periksa** `cek.py <folder> N`.
6. **Cek kalimat pendek** dengan `python3 scripts/gaya.py <folder>`. Yang hanya menunjuk "ini" atau "itu" disebut bendanya, rentetannya disambung. Aturannya di `references/gaya.md`, bagian "Kalimat pendek harus tetap menyebut isinya". Baca juga semua judul tanpa isinya, dan ganti yang masih seperti teka-teki.
7. **Baca ulang sekali, berurutan,** sebagai pembaca yang dituju. Tanyakan juga: paragraf ini masuk ke `inti`? Kalau tidak, keluarkan. Tandai tempat ia akan berhenti membaca, lalu perbaiki tempat itu. Untuk iramanya, pakai `references/gaya.md`.
8. **Perbarui ingatan** di `buku.json`: istilah baru, tokoh, linimasa, setoran. `status` menjadi `draf`.
9. **Ringkasan** di `ringkasan/NN.md`, 80 sampai 200 kata: apa yang sudah diketahui pembaca, contoh dan analogi yang sudah dipakai, janji yang terbuka, keadaan akhir. Lalu `buku.py segel <folder> N`.

**Penulis yang sibuk:** minta setoran kecil, satu pertanyaan yang bisa dijawab 5 menit lewat voice note. Setoran teratur lebih penting daripada harus setiap hari.

`final` hanya setelah pengguna menyetujui bab itu. Bab final yang diedit harus diringkas dan disegel ulang.

Kalau dua draf ditolak dengan alasan yang sama, jangan menulis draf ketiga. Uji asumsinya: tugas babnya salah, bahannya kurang, atau pembacanya berbeda.
