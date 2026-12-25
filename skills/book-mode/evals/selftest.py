#!/usr/bin/env python3
"""Tanam kesalahan di buku contoh dan pastikan pemeriksa menangkapnya."""
import copy, json, subprocess, sys, tempfile
from pathlib import Path
R = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(R / "scripts"))
from cek import periksa
from buku import mulai, segel
P1 = "# Mulai\n\nCatat uang keluar tiap malam. Lihat Bab 2. Menurut survei, 40% orang lupa [S1].\n\n## Latihan\n\nTulis tiga pengeluaran.\n"
P2 = "# Lanjut\n\nSekarang pisahkan rekening.\n\n## Latihan\n\nBuka satu rekening.\n"
N1 = '# Hujan\n\nPagi itu Ratna menutup pintu. "Aku pergi," katanya. Di halaman, Bagas menunggu.\n'
N2 = "# Stasiun\n\nKereta datang terlambat. Di peron, Ratna duduk sendiri.\n"
def buat(jenis, ubah=None, b1=None, b2=None, final=False, setelah=None):
    f = Path(tempfile.mkdtemp()) / "buku"; mulai(f, jenis); b = json.loads((f / "buku.json").read_text())
    b.update(judul="Uji", pembaca="pekerja baru", janji="bisa menabung", inti="satu paragraf", kata_per_bab=[1, 999], disetujui={"kerangka": True, "bab_contoh": True})
    b["bab"] = [{"no": n, "judul": f"B{n}", "status": "final" if final else "draf"} for n in (1, 2)]
    if jenis == "praktis": (f / "sumber.json").write_text(json.dumps({"S1": {"judul": "Survei", "tahun": 2025, "lokasi": "hlm. 3"}}))
    else: b["tokoh"] = [{"nama": "Ratna"}, {"nama": "Bagas"}]
    if ubah: ubah(b)
    (f / "buku.json").write_text(json.dumps(b))
    for n, t in ((1, b1 or (P1 if jenis == "praktis" else N1)), (2, b2 or (P2 if jenis == "praktis" else N2))):
        (f / f"bab/{n:02d}.md").write_text(t); (f / f"ringkasan/{n:02d}.md").write_text("kata " * 25)
        if final: segel(f, n)
    if setelah: setelah(f)
    return f
def kartu(isi, nama="K01"):
    def tulis(f):
        (f / "cerita-mentah.md").write_text("Aku  lupa\nmencatat."); (f / f"kartu/{nama}.md").write_text(isi)
    return tulis
S = lambda **k: (lambda b: b.update(k))
sama = "\n\nIa selalu menyimpan kunci di bawah pot bunga merah itu.\n"
KC = '---\njenis: cerita\nbab: 1\nkutipan: "%s"\n---\nIa lupa. %s\n'
K = [("kartu bersih", "praktis", {"setelah": kartu(KC % ("aku lupa mencatat", ""))}, None),
 ("kutipan kartu dikarang", "praktis", {"setelah": kartu(KC % ("aku rajin", ""))}, "kutipan tidak ada"),
 ("hubungan kartu putus", "praktis", {"setelah": kartu(KC % ("aku lupa", "[[K77]]"))}, "[[K77]]"),
 ("jenis kartu salah", "praktis", {"setelah": kartu("tanpa kepala")}, "jenis harus"),
 ("kartu sumber tak terdaftar", "praktis", {"setelah": kartu("---\njenis: sumber\nsumber: S8\n---\nTemuan.")}, "S8"),
 ("gagasan sendirian", "praktis", {"setelah": kartu("---\njenis: gagasan\n---\nGagasan.")}, "belum terhubung"),
 ("bab kartu tidak ada", "praktis", {"setelah": kartu((KC % ("aku lupa", "")).replace("bab: 1", "bab: 9"))}, "Bab 9"),
 ("bab tanpa rujukan", "praktis", {"ubah": S(wajib_sumber=True)}, "wajib_sumber"),
 ("inti kosong", "praktis", {"ubah": S(inti="")}, "'inti' kosong"),
 ("orang belum membaca", "praktis", {"final": True, "ubah": S(orang=[{"siapa": "atasan", "bab": [2]}])}, "atasan"),
 ("orang sudah membaca", "praktis", {"final": True, "ubah": S(orang=[{"siapa": "atasan", "bab": [2], "dibaca": "2026-12-24"}])}, None),
 ("praktis bersih", "praktis", {}, None), ("praktis final bersih", "praktis", {"final": True}, None), ("novel bersih", "novel", {}, None),
 ("klaim tanpa sumber", "praktis", {"b2": P2 + "\nAda 70% orang gagal.\n"}, "klaim tanpa sumber"),
 ("sumber tidak terdaftar", "praktis", {"b2": P2 + "\nAda 70% gagal [S9].\n"}, "[S9]"),
 ("tanpa latihan", "praktis", {"b2": "# Lanjut\n\nIsi.\n"}, "Latihan"),
 ("istilah berubah", "praktis", {"ubah": S(istilah=[{"baku": "dana darurat", "hindari": ["uang jaga-jaga"]}]), "b2": P2 + "\nSimpan uang jaga-jaga.\n"}, "dana darurat"),
 ("aturan penulis", "praktis", {"ubah": S(aturan=[{"pola": r"\banda\b", "ganti": "Pakai kamu."}]), "b2": P2 + "\nAnda bisa.\n"}, "Pakai kamu"),
 ("bab rujukan hilang", "praktis", {"b2": P2 + "\nLihat Bab 9.\n"}, "Bab 9"),
 ("konfirmasi di final", "praktis", {"final": True, "b2": P2 + "\n[KONFIRMASI: tahun]\n"}, "KONFIRMASI"),
 ("ringkasan basi", "praktis", {"final": True, "setelah": lambda f: (f / "bab/02.md").write_text(P2 + "\nBaru.\n")}, "disegel"),
 ("kerangka belum disetujui", "praktis", {"ubah": S(disetujui={})}, "kerangka disetujui"),
 ("bab contoh belum disetujui", "praktis", {"ubah": S(disetujui={"kerangka": True})}, "bab contoh"),
 ("janji belum dibayar", "novel", {"ubah": S(setoran=[{"isi": "surat", "dibuka": 1}])}, "belum dibayar"),
 ("kalimat berulang", "novel", {"b1": N1 + sama, "b2": N2 + sama}, "berulang"),
 ("nama salah eja", "novel", {"b2": "# X\n\nDi peron, Ratma duduk.\n"}, "Ratma"),
 ("tokoh sudah keluar", "novel", {"ubah": S(tokoh=[{"nama": "Ratna", "keluar_di_bab": 1}, {"nama": "Bagas"}])}, "keluar cerita"),
 ("sudut pandang bocor", "novel", {"b2": N2 + "\nLalu aku berlari.\n"}, "di luar dialog"),
 ("linimasa mundur", "novel", {"ubah": S(linimasa=[{"bab": 1, "waktu": "1998-05-02", "kejadian": "pergi"}, {"bab": 2, "waktu": "1998-05-01", "kejadian": "tiba"}])}, "mundur"),
 ("kilas balik diterima", "novel", {"ubah": S(linimasa=[{"bab": 1, "waktu": "1998-05-02", "kejadian": "pergi"}, {"bab": 2, "waktu": "1990-01-01", "kejadian": "kecil", "kilas_balik": True}])}, None)]
gagal = 0
def lapor(nama, ok, x=""):
    global gagal; gagal += not ok; print("OK   " if ok else "GAGAL", nama, "" if ok else x)
import contextlib, io
for nama, j, k, harap in K:
    with contextlib.redirect_stdout(io.StringIO()): h = periksa(buat(j, **k))
    lapor(nama, not h if harap is None else any(harap in m for _, _, m in h), h)
for j in ("praktis", "novel"):
    with contextlib.redirect_stdout(io.StringIO()): f = buat(j, final=True)
    r = subprocess.run([sys.executable, R / "scripts/buku.py", "rakit", f], capture_output=True, text=True)
    lapor(f"rakit {j}", r.returncode == 0 and all((f / f"hasil/buku.{e}").exists() for e in ("docx", "epub")), r.stderr)
    import docx; d = docx.Document(f / "hasil/buku.docx")
    lapor(f"bab di halaman baru {j}", d.styles["Heading 1"].paragraph_format.page_break_before and "Daftar Isi" in d.element.xml)
    r = subprocess.run([sys.executable, R / "scripts/buku.py", "konteks", f, "2"], capture_output=True, text=True)
    lapor(f"konteks {j}", "Ringkasan Bab 1" in r.stdout and "BASI" not in r.stdout, r.stderr)
T = '---\njenis: tanya\nbab: 2\n---\nKenapa lupa?\n'
for nama, tambah, harap in (("pertanyaan terbuka", None, "1 pertanyaan terbuka"), ("pertanyaan terjawab", "---\njenis: sumber\nsumber: S1\n---\nKarena [[K02]].", "0 pertanyaan terbuka")):
    with contextlib.redirect_stdout(io.StringIO()): f = buat("praktis", setelah=kartu(KC % ("aku lupa", "")))
    (f / "kartu/K02.md").write_text(T)
    if tambah: (f / "kartu/K03.md").write_text(tambah)
    r = subprocess.run([sys.executable, R / "scripts/buku.py", "papan", f], capture_output=True, text=True)
    lapor("papan " + nama, harap in r.stdout and "bab tanpa cerita: [2]" in r.stdout, r.stdout + r.stderr)
r = subprocess.run([sys.executable, R / "scripts/buku.py", "konteks", f, "1"], capture_output=True, text=True)
lapor("konteks memuat kartu", "Kartu bab ini" in r.stdout and "aku lupa" in r.stdout, r.stdout + r.stderr)
with contextlib.redirect_stdout(io.StringIO()): f = buat("praktis")
r = subprocess.run([sys.executable, R / "scripts/buku.py", "rakit", f], capture_output=True, text=True)
lapor("rakit draf ditolak tanpa --draf", r.returncode != 0, r.stdout)
with contextlib.redirect_stdout(io.StringIO()):
    f = buat("praktis"); (f / "bab/01.md").write_text(P1.replace("[S1]", "[S1, S99]")); h = periksa(f)
lapor("rujukan ganda diperiksa", any("S99" in m for _, _, m in h), h)
subprocess.run([sys.executable, R / "scripts/buku.py", "rakit", f, "--draf"], capture_output=True, text=True)
q = (f / "hasil/buku-draf.md").read_text(); lapor("rujukan ganda dirakit", "[[1]](#sumber-1) [[2]](#sumber-2)" in q and "S99" not in q and q.count("{.catatan}") == 1 and "[Bab 1.]{.nomor}" in q, q)
sys.path.insert(0, str(R / "scripts")); from gaya import ukur
u = ukur("# Judul\n\nOrang yang datang adalah orang yang menang. Siapa?\n\nAku lari pagi ini.\n\n| yang | yang |\n")
lapor("gaya mengabaikan judul dan tabel", len(u["ganda"]) == 1 and u["yang"] > 0 and u["median"] == 5.5, u)
print(f"-- {gagal} gagal"); sys.exit(bool(gagal))
