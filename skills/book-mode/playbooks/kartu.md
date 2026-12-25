# Kartu dan riset

Satu kartu, satu gagasan, ditulis dengan kalimat sendiri. Berkas `kartu/K01.md`, bisa dibuka di Obsidian:

```
---
jenis: cerita
bab: 2
kutipan: "kata asli penulis, persis"
---
Isi kartu. Alasannya terhubung ke [[K07]] karena ...
```

| Jenis | Isi | Wajib |
|---|---|---|
| `cerita` | Satu kejadian dari penulis | `kutipan` yang ada di `cerita-mentah.md` (praktis) |
| `tanya` | Satu pertanyaan yang muncul dari cerita | Bisa dijawab oleh sumber |
| `sumber` | Satu temuan, termasuk yang membantah | `sumber: S1`, terdaftar di `sumber.json` |
| `gagasan` | Satu kesimpulan penulis | Terhubung ke cerita atau sumber |

- Nomor tidak pernah diganti atau dipakai ulang. `bab` boleh kosong, boleh lebih dari satu.
- Tulis alasan hubungannya, bukan hanya `[[K07]]`.
- Gagasan usulan Claude ditandai "(usulan)" sampai penulis menyetujuinya.
- Kartu tidak dibuat demi jumlah. Kartu yang tidak dipakai tetap disimpan.

## Alur

1. Pecah `cerita-mentah.md` menjadi kartu `cerita`.
2. Di tempat pembaca akan bertanya "kok bisa?", buat kartu `tanya`.
3. `buku.py papan <folder>`: lihat lubang dan pertanyaan terbuka di `hasil/papan.md`.
4. **Riset.** Pilih paling banyak 3 pertanyaan, dahulukan klaim yang berbahaya kalau salah. Pakai `/deep-research` hanya dengan izin pengguna, karena memakai banyak agen; satu pertanyaan sempit cukup dengan pencarian biasa. Minta sumber primer, tahun, ukuran bukti, dan bukti yang membantah. Kirim pertanyaannya saja, jangan data pribadi penulis.
5. Buka sendiri sumbernya sebelum membuat kartu `sumber`. Ringkasan agen atau hasil pencarian belum cukup.
6. Hubungkan cerita, sumber, dan gagasan. Riset menjelaskan cerita penulis, tidak menggantikannya. Hasil penulis juga bukan bukti sebab akibat.
