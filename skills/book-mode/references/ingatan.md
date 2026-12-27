# Ingatan buku

```
<folder>/
  buku.json          keputusan
  cerita-mentah.md   kata asli penulis dan koreksinya
  kartu/K01.md       satu gagasan per kartu, lihat playbooks/kartu.md
  suara.txt          tulisan asli penulis, dipisah ---
  sumber.json        praktis saja
  bab/01.md          naskah
  ringkasan/01.md    ringkasan yang disegel ke naskah
  cadangan/          teks sebelum tiap draf, buatan draf.py
  riwayat.jsonl      ukuran tiap draf
  peluang.md         usulan perbaikan yang belum dikerjakan
  hasil/             buatan skrip, jangan diedit
```

```json
{
  "judul": "", "penulis": "", "jenis": "praktis", "pembaca": "", "janji": "", "inti": "", "bukan": "",
  "kata_per_bab": [1500, 4000],
  "disetujui": {"kerangka": false, "bab_contoh": false},
  "bab": [{"no": 1, "judul": "", "tugas": "", "status": "rencana", "latihan": true}],
  "istilah": [{"baku": "dana darurat", "hindari": ["uang jaga-jaga"]}],
  "aturan": [{"pola": "\\banda\\b", "ganti": "Pakai kamu."}],
  "glosarium": [{"istilah": "pace", "arti": "waktu untuk menempuh satu kilometer"}],
  "kunci": [{"bab": 1, "teks": "kalimat persis yang tidak boleh berubah"}],
  "abaikan": [{"pola": "sapaan", "alasan": "sudah dibaca, memang disengaja"}],
  "mandat": [{"kata": "ucapan penulis", "tanggal": "2026-01-31", "cakupan": "bahasa semua bab"}],
  "setoran": [{"isi": "siapa pengirim surat", "dibuka": 1, "dibayar": null}],
  "orang": [{"siapa": "atasan", "bab": [7], "dibaca": null}],
  "subjudul": "", "sampul": "sampul.png", "depan": ["peringatan.md"], "belakang": ["rubrik.md"],
  "pov": "dia",
  "tokoh": [{"nama": "Ratna", "alias": ["Bu Ratna"], "ingin": "", "keluar_di_bab": null}],
  "linimasa": [{"bab": 1, "waktu": "1998-05-02", "kejadian": ""}]
}
```

`sampul`, `depan`, dan `belakang`: berkas di folder buku yang ikut dirakit; boleh dikosongkan. `label` di tiap bab (opsional): keterangan kecil di bawah judul, misalnya nama bagian. `status`: `rencana`, `draf`, `final`. `arahan`: permintaan penulis yang tidak bisa diperiksa dengan pola, ikut tampil di `konteks`. `wajib_sumber: true`: tiap bab praktis harus punya rujukan `[S1]`. `glosarium`: arti istilah, muncul sebagai catatan kecil di kemunculan pertama saat dirakit; naskahnya tidak disisipi penjelasan. `kunci`: ERROR kalau hilang. `abaikan`: menyembunyikan WARN yang cocok, wajib beralasan, jumlahnya tetap dilaporkan; ERROR tidak bisa diabaikan. `mandat`: persetujuan yang benar-benar diucapkan penulis di obrolan. `inti`: seluruh buku dalam satu paragraf. `orang`: orang nyata yang bisa dikenali; `dibaca` berisi tanggal ia melihat bagiannya, atau alasan kalau tidak bisa. `pov`, `tokoh`, dan `linimasa` hanya untuk novel. `sumber.json`: `{"S1": {"penulis": "", "judul": "", "tahun": 2025, "lokasi": "URL atau halaman"}}`.
