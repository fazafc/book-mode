# Menyunting

Urutannya tetap. Jangan digabung.

**Jeda.** Setelah seluruh draf selesai, sarankan penulis menjauh dari naskah beberapa minggu (King: enam minggu), lalu membacanya sekali duduk sebelum ada yang diubah. Naskah per bab yang dibaca di tengah jalan tidak butuh jeda ini.

1. **Struktur.** `cek.py <folder>`, lalu baca semua ringkasan berurutan. Cari bab tanpa tugas, urutan yang membingungkan, pengulangan, dan setoran yang belum dibayar. Usulkan potong, pindah, atau gabung. Pengguna memutuskan. Patokan awal: draf kedua sekitar 10% lebih pendek. Itu patokan, bukan kuota; bab yang sudah padat tidak dipotong.
2. **Uji pembaca AI.** Kirim satu bab ke agen baru yang hanya menerima `pembaca` dan teks bab. Jangan kirim niat atau alasanmu. Minta, dengan kutipan persis:
   - Satu kalimat: apa yang ia bawa pulang, atau apa yang ia khawatirkan akan terjadi pada tokoh?
   - Di mana ia ingin berhenti membaca?
   - Bagian mana yang bisa dihapus tanpa kehilangan apa pun?
   - Apa yang tidak ia percaya?
   - Nilai 1 sampai 10: mudah dibaca, potensi viral (emosi kuat, sudut baru, bisa dijelaskan dalam satu kalimat), dan layak dibagikan (kalimat, tabel, atau alat yang ingin ia kirim ke teman, dan ke siapa). Ini tebakan satu pembaca, bukan ramalan penjualan.
   - Pertanyaan apa untuk penulis yang jawabannya paling menaikkan buku ini?
   Temuan tanpa kutipan dibuang. Temuan adalah masukan, bukan perintah. Tanpa agen, nilai sendiri dan katakan penilaiannya tidak buta.
3. **Pembaca sungguhan.** Uji AI tidak menggantikannya. Sarankan 3 sampai 5 orang yang cocok dengan `pembaca`, minimal dua putaran, di dokumen yang bisa dikomentari. Yang dicari: di mana mereka berhenti, dan apa yang mereka coba lakukan setelah membaca.
4. **Orang di dalam buku.** Untuk memoar, tiap orang nyata masuk `orang` di `buku.json`. Penulis menunjukkan bagian itu kepada orangnya sebelum bab final, untuk mengecek ingatan dan izin. Isi `dibaca` hanya setelah penulis mengabarkannya.
5. **Bahasa.** Bacakan bab utuh setelah disunting; suntingan sering memutus kata tunjuk ("itu", "yang begitu") dari yang ditunjuknya. Tutup dengan `draf.py selesai --bahasa`. Pakai humanizer-id untuk nonfiksi. Untuk novel, jangan meratakan dialek, dialog, atau kalimat pendek yang disengaja. `~/.claude/skills/deck-mode/scripts/prose_lint.py <bab.md>` boleh dipakai sebagai masukan; aturannya dibuat untuk dokumen kerja, jadi abaikan yang mematikan suara penulis.

Setiap koreksi pengguna: catat sebelum, sesudah, dan alasannya di `cerita-mentah.md` bagian `## Koreksi`. Yang kedua kali menjadi `aturan`, contoh `{"pola": "\\banda\\b", "ganti": "Pakai kamu."}`.
