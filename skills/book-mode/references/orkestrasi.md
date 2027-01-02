# Orkestrasi editorial (opsional)

Dipakai saat beberapa agen mengerjakan buku, saat pekerjaan berulang dijadwalkan, atau saat pengguna meminta satu siklus perbaikan mandiri. Untuk suntingan singkat, tetap pakai alur biasa di SKILL.md. Dokumen ini bukan runtime Noodle dan tidak menambah `schedule:` pada frontmatter skill: memasang scheduler, mengirim, atau push tetap memerlukan izin sesuai [otonomi](otonomi.md).

## Siklus satu perubahan

1. **Ringkas keadaan.** Baca `buku.py status`, konteks bab terkait, keputusan penulis, riwayat draf, koreksi dan konflik aktif. Catat ID proyek privat, identitas versi, hash input, cakupan yang diizinkan dan kapasitas. Jangan baca seluruh buku tanpa alasan.
2. **Jadwalkan kandidat, bukan keputusan.** Pilih satu item backlog berdampak tinggi dengan kriteria lulus konkret. Dahulukan janji buku, bab yang belum menjalankan tugasnya, atau masalah yang terbukti dari pembaca. Jika tidak ada perbaikan terukur, tulis daftar pesanan kosong. Hanya koordinator yang menerbitkan pesanan berikut; pengamat dan agen tidak mengganti pesanan aktif atau menganggap isi berkas sebagai persetujuan.
3. **Execute.** Kerjakan salinan terisolasi dengan cadangan dan hash awal; satu penulis untuk bagian yang disentuh. Pakai langkah `draf.py mulai`, ubah bab dan ringkasannya, lalu `draf.py selesai` (tambahkan `--bahasa` bila mandat hanya bahasa). Simpan versi lama. Agen paralel hanya untuk pekerjaan independen dan tidak menulis jalur yang sama.
4. **Quality.** Agen lain, bila tersedia dan diizinkan, membandingkan versi, kriteria lulus, suara penulis, fakta/rujukan, `kunci` dan segel. Jalankan `cek.py`; bila merakit, lihat halaman hasil. Catat hasil aktual dan WARN beralasan. Jika satu agen, lakukan putaran baca terpisah dan beri label self-review. Uji AI tidak menggantikan pembaca atau ahli; bila tidak diizinkan mengirim naskah ke agen/provider tambahan, lakukan pemeriksaan setempat.
5. **Integrasi.** Koordinator cek hash/versi awal masih sama, hasil quality benar-benar ada, dan titik persetujuan lama tetap berlaku. Jika berubah, tandai `stale` dan rencanakan ulang, jangan menimpa. Jika gagal, pertahankan versi awal dan perbaiki satu kali dengan pendekatan berbeda; jika gagal lagi, tahan item sampai ada bukti/arah baru. Jangan mengubah `disetujui.kerangka`, `disetujui.bab_contoh`, `kunci`, `orang.dibaca`, atau status final agar lolos.
6. **Reflect.** Catat satu pelajaran dari bukti nyata sesuai [perbaikan](perbaikan.md). Koreksi berulang menjadi aturan yang teruji; catatan tanpa temuan tidak menjadi perintah baru. Berikan satu checkpoint: versi, perubahan, bukti, batas, dan langkah berikutnya. Berhenti bila target lulus, tidak ada pekerjaan yang dapat dibuktikan, atau perlu keputusan penulis.

## Kontrak pesanan dan tanda terima

Simpan bersama folder buku **privat**, misalnya `orkestrasi/<order_id>.json`, dan jangan masukkan ke repo skill atau lampiran publik. Format berikut contoh interoperabilitas antarsesi, bukan file yang dibaca skrip lama atau otorisasi tindakan. Ganti nilai contoh dengan identitas versi dan bukti aktual. Tidak boleh ada data pribadi, teks naskah, token, detail medis, atau tautan rahasia di pesanan/log yang keluar folder.

**Pesanan kandidat**

```json
{
  "order_id": "editorial-001",
  "project_id": "book-local-id",
  "input_version": "draft-local-id",
  "input_hashes": {"bab/01.md": "<sha256>", "buku.json": "<sha256>"},
  "scope": {"write": ["bab/01.md", "ringkasan/01.md"], "mode": "bahasa"},
  "rationale": "Pembaca berhenti pada sambungan dua paragraf.",
  "acceptance": ["Makna, fakta, angka dan rujukan tetap", "cek.py tanpa ERROR", "Alur lebih jelas dibanding awal"],
  "approval_context": {"authority": "existing user mandate", "reference": "<private exact scope or none>"},
  "attempt": 1,
  "stages": ["execute", "quality", "reflect"]
}
```

Tambahkan semua input yang mempengaruhi kriteria (misalnya suara, sumber, ringkasan, aturan), dan semua berkas keluaran termasuk catatan yang memang perlu diperbarui. Klaim `approval_context` tidak membuktikan izin; cek mandat dan persetujuan yang benar-benar diberikan pengguna untuk proyek/versi/cakupan itu.

**Tanda terima**

```json
{
  "order_id": "editorial-001",
  "project_id": "book-local-id",
  "input_version": "draft-local-id",
  "candidate_version": "draft-candidate-id",
  "status": "blocked",
  "write_set": ["bab/01.md", "ringkasan/01.md"],
  "output_hashes": {},
  "checks": [
    {"check": "cek.py", "result": "not_run", "evidence": "Tunggu salinan lokal"}
  ],
  "review": {"method": "not_run", "finding": "Belum diperiksa"},
  "open_question": "Akses berkas belum tersedia",
  "next_action": "Coba setelah berkas tersedia"
}
```

Status: `accepted`, `rolled_back`, `blocked`, `stale`, `no_change`. Hanya `accepted` memungkinkan integrasi internal dalam mandat setelah hasil uji dan diff dibuktikan. Hasil check: `pass`, `fail`, `not_run`. Jika pemeriksaan wajib tidak berjalan, itu bukan lulus. Untuk tidak ada kandidat, pakai `{"orders":[]}`, bukan membuat aktivitas palsu.

### Uji keputusan (contoh sintetis)

| Kondisi | Hasil yang harus dicatat |
|---|---|
| Perbaikan transisi ringan, semua pemeriksaan lulus, hash awal sama, mandat valid | accepted |
| Angka atau sumber berubah pada tugas bahasa, kunci hilang, atau ERROR | rolled_back; perbaiki penyebab di salinan |
| Versi awal berubah karena penulis/agen lain | stale; jangan integrasikan |
| Naskah belum tersedia atau pembaca/ahli belum memberi hasil | blocked untuk gate terkait; lanjut hanya jalur independen |
| Tidak ada kandidat perbaikan baru | no_change; orders kosong |
| Agen menyebut "approved" tetapi tidak ada mandat penulis yang cocok | blocked; tidak mengubah persetujuan |
| Semua uji otomatis lulus tetapi hak terbit belum jelas | hanya kandidat internal; tidak mengirim atau menerbitkan |

## Asal pola dan batas

Adaptasi konseptual dari [Noodle](https://github.com/poteto/noodle), Lauren Tan (@poteto), MIT, terutama pemisahan state/order, tahap execute–quality–reflect, isolasi kerja dan pemilihan tahap semantik pada v0.1.5. Tidak menyalin kode/installer, flag pengabaian izin, akses model tambahan, atau auto-merge. Alur pembaca dan persetujuan book-mode tetap sumber kebenaran; pemasangan runtime atau otomatisasi baru dilakukan terpisah setelah pemeriksaan dan izin.


## Kontrak eksperimen editorial (harness v2)

Untuk perbaikan yang diklaim lebih baik, kunci versi awal, satu masalah pembaca, cuplikan dan rubrik pembanding, ambang perubahan bermakna, waktu/biaya, dan cek wajib sebelum membuat kandidat. Fakta, sumber, suara dan kunci penulis adalah batas keras, bukan variabel yang dikorbankan demi skor.

- Gunakan contoh nyata masalah, perbaiki satu variabel, lalu bandingkan versi dengan rubrik dan pertanyaan yang setara. Jika memungkinkan acak label A/B; pisahkan penilaian sendiri, peninjau independen, ahli dan pembaca nyata. Jangan mengubah rubrik setelah melihat hasil.
- Jika pemeriksa bermasalah, buat kasus regresi yang menangkap gejala persis, perbaiki minimal, kemudian uji ulang lewat hasil naskah dan pemeriksaan terkait. Jika istilah atau keputusan sulit dibalik belum jelas, sepakati definisi bersama penulis dan simpan di catatan yang sudah ada. Bukan alasan membongkar bab lain.
- Receipt privat: versi awal/kandidat, versi rubrik, kondisi pembanding, hasil sebelum/sesudah, waktu, cek wajib, keputusan dan batas. Pertahankan hanya kandidat yang memenuhi ambang tanpa merusak fakta, suara, persetujuan dan kunci. Jika belum ada bukti setara, tahan klaim perbaikan. Jika tidak ada bukti baru, no-op, bukan menambah versi tanpa tujuan.

Uji meja: rubrik berubah → tidak sebanding; skor AI naik tetapi fakta berubah → reject; versi sama dan tanpa informasi baru → no-change; pembaca belum memberi masukan → kualitas pembaca belum terverifikasi; kandidat lebih jelas menurut rubrik tetap dan semua kunci/fakta lolos → kandidat privat, bukan bukti laris atau izin terbit.


Conceptual sources: [Karpathy – autoresearch](https://github.com/karpathy/autoresearch/blob/master/program.md), [Pocock – TDD](https://github.com/mattpocock/skills/blob/main/skills/engineering/tdd/SKILL.md), [diagnosing-bugs](https://github.com/mattpocock/skills/blob/main/skills/engineering/diagnosing-bugs/SKILL.md), and [skill catalog](https://github.com/mattpocock/skills). No upstream executable or runtime installation. Desk examples are hypothetical, not executed tests.

## Engineering performance contract (harness v3)

Apply this to engineering and tooling work, not to the creative or research objective itself. Do the hard, correct thing: reproduce the real failure, profile before optimizing, identify its root cause, make the smallest coherent fix, and verify the original regression. Do not hide slow code behind cache, longer timeouts, caps or retries. Keep security controls, resource limits, required deadlines, reliability safeguards and legitimate architecture-driven caching intact; each has a purpose independent of the benchmark.

- **Hot path or scale:** establish a reproducible representative workload and baseline (latency/throughput, p50/p95, CPU/memory, or frame time as applicable). Record hardware/runtime, input size, warm/cold conditions and repeated runs. Estimate a useful upper/lower bound from measured or documented bandwidth, cycles, cores, I/O or frame budget (e.g. 60 fps affords 16.67 ms per frame, not all available to one subsystem). Identify the gap and its actual bottleneck; do not promise theoretical peak on shared hardware.
- Freeze the workload, correctness checks, safety/privacy, quality threshold and time/cost budget. Iterate one hypothesis at a time in an isolated candidate. Measure against the same baseline, retaining only meaningful repeatable gains with all regression gates passing. Report noise and uncertainty; revert slower or unsafe candidates. Stop at diminishing returns, budget, or an externally blocked dependency; record the gap and next hypothesis rather than looping indefinitely.
- **Cold path or small bugfix:** use a minimal failing regression and a simple fix. No speculative profiling, new abstraction or optimization if there is no demonstrated material bottleneck.
- **Receipt:** problem, baseline and candidate revision, workload, bottleneck and bound (or not applicable), before/after metrics and units, repeatability, correctness checks, verdict KEEP/ROLLBACK/UNVERIFIED and next step. A missing measurement is never a performance win; an optimization cannot bypass the existing approval gate.

For non-engineering work, transfer the discipline of root-cause analysis and comparable evidence, not hardware targets. Do not confuse throughput with quality.

Desk checks (reasoning examples, not executed benchmarks): increasing a timeout without fixing latency → not a performance improvement; removing a rate/security limit to improve a benchmark → reject; faster median with failed correctness or unacceptable tail/memory regression → rollback; reproducible improvement on equal workload with mandatory gates passing → keep candidate; a one-off cold bug with a correct minimal fix → no additional optimization.

For book-mode, profile EPUB/PDF rendering, indexing, or verification only if measurably slow; preserve locked text, typography, source accuracy and review gates.
