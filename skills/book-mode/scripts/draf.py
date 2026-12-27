#!/usr/bin/env python3
"""Satu putaran revisi tanpa langkah yang terlupa.
draf.py mulai <folder>                       cadangkan teks sebelum diubah, ke cadangan/sebelum-draf-N
draf.py banding <folder>                     rujukan, angka, judul, dan peringatan yang berubah sejak cadangan
draf.py selesai <folder> [--bahasa] [--dibaca "alasan"] [--tanpa-pdf]
    periksa, segel, rakit, simpan sebagai Draf N. Tidak menimpa draf lama.
    --bahasa: suntingan bahasa saja; berhenti kalau rujukan, angka, atau peringatan berubah
    --dibaca: perubahan itu sudah dibaca satu per satu dan memang aman; alasannya disimpan di riwayat.jsonl
draf.py halaman <lama.pdf> <baru.pdf> 9 15-17    cari letak halaman lama di PDF baru"""
import json, re, shutil, subprocess, sys
from datetime import date
from pathlib import Path
from cek import berkas, kata, muat, periksa, ringkasan, saring, sidik
from gaya import ukur

TEKS = ("bab", "ringkasan", "kartu", "gambar", "buku.json", "cerita-mentah.md", "sumber.json", "suara.txt")


def nomor(f):
    n = [int(m[1]) for p in (f / "hasil").glob("*") if (m := re.search(r" - Draf (\d+)\.\w+$", p.name))]
    return max(n, default=0) + 1

def cadangan(f): return f / "cadangan" / f"sebelum-draf-{nomor(f)}"


def mulai(f):
    b = muat(f); c = cadangan(f)
    if c.exists(): print("cadangan sudah ada, tidak ditimpa:", c); return
    tmp = c.with_name(c.name + ".belum"); shutil.rmtree(tmp, ignore_errors=True); tmp.mkdir(parents=True)
    for n in (*TEKS, *b.get("depan", []), *b.get("belakang", [])):
        p = f / n
        if p.is_dir(): shutil.copytree(p, tmp / n)
        elif p.exists(): (tmp / n).parent.mkdir(parents=True, exist_ok=True); shutil.copy2(p, tmp / n)
    tmp.rename(c); print("dicadangkan:", c)


def ciri(t):
    ref = set(re.findall(r"S\d+", " ".join(re.findall(r"\[S\d+[^\]]*\]", t))))
    polos = re.sub(r"\[S\d+[^\]]*\]|\bBab \d+|^\d+\. ", "", t, flags=re.M)
    return {"rujukan": ref, "angka": set(re.findall(r"\d+(?:[.,/:]\d+)*", polos)), "judul": set(re.findall(r"^#+ .*", t, re.M)),
            "peringatan": [x.strip() for x in re.split(r"(?<=[.!?])\s+|\n+", t) if re.search(r"(?i)\b(?:dokter|IGD|psikolog)\b", x)]}


def banding(f):
    """Kembalikan daftar (bab, jenis, hilang, baru)."""
    c = cadangan(f)
    if not c.exists(): sys.exit("belum ada cadangan untuk draf ini: jalankan draf.py mulai sebelum mengubah naskah")
    out = []; baca = lambda p: p.read_text(encoding="utf-8") if p.exists() else ""
    for n in sorted({p.name for d in (f, c) for p in (d / "bab").glob("*.md")}):
        a, z = ciri(baca(c / "bab" / n)), ciri(baca(f / "bab" / n))
        out += [(n[:-3], k, sorted(a[k] - z[k]), sorted(z[k] - a[k])) for k in ("rujukan", "angka", "judul") if a[k] != z[k]]
        # kalimat peringatan boleh berubah bunyi; yang ditahan kalau jumlahnya berkurang
        if len(z["peringatan"]) < len(a["peringatan"]): out.append((n[:-3], "peringatan", [x for x in a["peringatan"] if x not in z["peringatan"]], [x for x in z["peringatan"] if x not in a["peringatan"]]))
    for n, k, h, r in out: print(f"BEDA Bab {n} {k}: hilang {h or '-'}, baru {r or '-'}")
    if not out: print("rujukan, angka, judul, dan peringatan sama dengan cadangan")
    return out


def selesai(f, bahasa, pdf, dibaca=None):
    beda = banding(f); inti = [x for x in beda if x[1] != "judul"]
    if bahasa and inti and not dibaca: sys.exit(f"-- BERHENTI: {len(inti)} perubahan isi pada suntingan bahasa. Kembalikan, atau baca satu per satu lalu ulangi dengan --dibaca \"alasan\".")
    b = muat(f); n = nomor(f); c = cadangan(f)
    isi = lambda p: re.sub(r"^naskah: .*\n?", "", p.read_text(encoding="utf-8"), flags=re.M).strip() if p.exists() else ""
    ubah = [i["no"] for i in b["bab"] if berkas(f, i["no"]).exists() and (not berkas(c, i["no"]).exists() or sidik(berkas(f, i["no"])) != sidik(berkas(c, i["no"])))]
    basi = [x for x in ubah if not isi(ringkasan(f, x)) or isi(ringkasan(f, x)) == isi(ringkasan(c, x))]
    if basi: sys.exit(f"-- BERHENTI: naskah berubah tapi ringkasannya belum: Bab {basi}")
    from buku import kerangka, papan, rakit, segel
    for x in ubah: segel(f, x)
    h, diam = saring(f, periksa(f)); err = [x for x in h if x[0] == "ERROR"]
    for l, no, m in err: print(l, f"Bab {no}:", m)
    if err: sys.exit(f"-- BERHENTI: {len(err)} ERROR")
    kerangka(f); papan(f, b); rakit(f, True)
    dasar = f / "hasil" / f"{re.sub(r'[/:]', '-', b['judul'])} - Draf {n}"; jadi = []
    for e in ("docx", "epub"):
        t = Path(f"{dasar}.{e}")
        if t.exists(): sys.exit(f"{t} sudah ada, tidak ditimpa")
        shutil.copy2(f / "hasil" / f"{f.name}-draf.{e}", t); jadi.append(t)
    if pdf:
        t = Path(f"{dasar}.pdf"); subprocess.run([sys.executable, Path(__file__).with_name("pdf.py"), jadi[1], t], check=True); jadi.append(t)
    semua = "\n\n".join(berkas(f, i["no"]).read_text(encoding="utf-8") for i in b["bab"] if berkas(f, i["no"]).exists()); u = ukur(semua) or {}
    catat = {"draf": n, "tanggal": str(date.today()), "kata": len(kata(semua)), "warn": len(h), **({"dibaca": dibaca} if dibaca else {}), **{k: round(v, 1) for k, v in u.items() if isinstance(v, (int, float))}}
    r = f / "riwayat.jsonl"; lama = [json.loads(x) for x in r.read_text(encoding="utf-8").splitlines() if x.strip()] if r.exists() else []
    r.write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in lama + [catat]), encoding="utf-8")
    if lama: print("dibanding draf", lama[-1]["draf"], {k: f"{lama[-1][k]} -> {v}" for k, v in catat.items() if k in lama[-1] and k not in ("draf", "tanggal", "dibaca") and lama[-1][k] != v})
    print(f"-- DRAF {n}: Bab berubah {ubah}, 0 ERROR, {len(h)} WARN, {diam} diabaikan. Lihat halamannya sebelum dikirim."); [print(x) for x in jadi]


def halaman(a, z, minta):
    def baca(p): return [(lambda w: {tuple(w[i:i + 4]) for i in range(len(w) - 3)})(re.findall(r"\w+", x.lower())) for x in
                         subprocess.run(["pdftotext", "-layout", p, "-"], capture_output=True, text=True, check=True).stdout.split("\f")]
    A, Z = baca(a), baca(z)
    for m in minta:
        x = [int(y) for y in m.split("-")]; cocok = {}
        for p in range(x[0], x[-1] + 1):
            if not 0 < p <= len(A) or not A[p - 1]: continue
            for i, s in enumerate(Z, 1):
                k = len(A[p - 1] & s) / len(A[p - 1])
                if k > .2: cocok[i] = max(k, cocok.get(i, 0))
        print(f"{m} -> " + (", ".join(f"{i} ({k:.0%})" for i, k in sorted(cocok.items())) or "TIDAK KETEMU, cari sendiri"))
    print("-- Persennya kemiripan teks. Baca halamannya sebelum menulis nomornya.")


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) < 2: sys.exit(__doc__)
    f = Path(a[1]).expanduser().resolve()
    if a[0] == "mulai": mulai(f)
    elif a[0] == "banding": banding(f)
    elif a[0] == "selesai": 
        i = a.index("--dibaca") + 1 if "--dibaca" in a else 0
        if i and (i >= len(a) or a[i].startswith("--") or len(a[i].split()) < 3): sys.exit("--dibaca perlu alasan, minimal tiga kata")
        selesai(f, "--bahasa" in a, "--tanpa-pdf" not in a, a[i] if i else None)
    elif a[0] == "halaman" and len(a) > 3: halaman(a[1], a[2], a[3:])
    else: sys.exit(__doc__)
