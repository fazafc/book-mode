# book-mode

Skill Claude Code untuk menulis buku bersama penulisnya, dari ide sampai naskah siap baca. Untuk nonfiksi praktis dan novel, dalam bahasa Indonesia.

- **Penulisnya tetap kamu.** Skill ini mewawancarai dulu, menyimpan kata aslimu, dan menandai yang belum pasti. Kejadian tidak dikarang.
- **Buku diingat antarsesi.** Keputusan, kartu Zettelkasten, sumber, dan ringkasan bab disimpan di folder buku.
- **Diperiksa skrip.** Istilah, janji antarbab, klaim tanpa sumber, dan ringkasan yang basi.
- **Gaya bahasa yang luwes.** Panduan di `references/gaya.md` dan pengukur irama kalimat di `scripts/gaya.py`.
- **Langsung jadi Word dan EPUB.** Lengkap dengan nomor bab, sampul (EPUB), dan catatan sumber kecil di dekat paragrafnya.

## Pasang

```bash
git clone https://github.com/fazafc/book-mode.git
```

```bash
cp -R book-mode/skills/book-mode ~/.claude/skills/
```

Butuh Python 3, `pandoc`, dan `python-docx`. Setelah itu, di Claude Code ketik `/book-mode` atau bilang "aku mau menulis buku".

## Uji

```bash
python3 skills/book-mode/evals/selftest.py
```

Hasil LOLOS berarti bentuk dan ingatan bukunya rapi, bukan bahwa bukunya bagus atau klaimnya benar. EPUB belum divalidasi dengan `epubcheck`.

## Kredit

Pola router, pemeriksaan dengan skrip, dan belajar dari koreksi diadaptasi dari karya Lauren Tan (@poteto), MIT. Lisensi: MIT.
