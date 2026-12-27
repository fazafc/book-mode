#!/usr/bin/env python3
"""Kelola folder buku.
buku.py mulai <folder> praktis|novel   buat folder buku baru (tidak menimpa)
buku.py status <folder>                kemajuan tiap bab
buku.py kerangka <folder>              tulis hasil/kerangka.md yang mudah dibaca
buku.py papan <folder>                 tulis hasil/papan.md: kartu per bab, pertanyaan terbuka, lubang
buku.py konteks <folder> <no>          semua yang perlu dibaca sebelum menulis bab itu
buku.py segel <folder> <no>            ikat ringkasan ke naskah bab yang sekarang
buku.py rakit <folder> [--draf]        gabungkan ke hasil/<folder>.docx dan .epub"""
import json, re, shutil, subprocess, sys
from pathlib import Path
from cek import berkas, kata, muat, periksa, ringkasan, sidik
from kartu import baca, baris, papan


def mulai(f, jenis):
    if jenis not in ("praktis", "novel"): sys.exit("jenis harus praktis atau novel")
    if (f / "buku.json").exists(): sys.exit(f"{f}/buku.json sudah ada, tidak ditimpa")
    for d in ("bab", "ringkasan", "kartu"): (f / d).mkdir(parents=True, exist_ok=True)
    b = {"judul": "", "penulis": "", "jenis": jenis, "pembaca": "", "janji": "", "inti": "", "bukan": "",
         "kata_per_bab": [1500, 4000], "disetujui": {"kerangka": False, "bab_contoh": False},
         "istilah": [], "aturan": [], "setoran": [], "orang": [], "bab": []}
    if jenis == "novel": b.update(pov="dia", tokoh=[], linimasa=[])
    (f / "buku.json").write_text(json.dumps(b, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    for n, isi in {"cerita-mentah.md": "# Cerita mentah\n\n", "suara.txt": "", **({"sumber.json": "{}\n"} if jenis == "praktis" else {})}.items():
        if not (f / n).exists(): (f / n).write_text(isi, encoding="utf-8")
    print("dibuat:", f)


def status(f):
    b = muat(f); total = 0
    for i in b["bab"]:
        p = berkas(f, i["no"]); n = len(kata(p.read_text(encoding="utf-8"))) if p.exists() else 0; total += n
        print(f"{i['no']:>3} {i.get('status', 'rencana'):8} {n:>6} kata  {i['judul']}")
    print(f"-- {total} kata. Disetujui: {b.get('disetujui')}")


def kerangka(f):
    b = muat(f); o = [f"# Kerangka: {b['judul']}", "", "Dibuat otomatis dari buku.json. Ubah di sana, bukan di sini.", "", f"**Pembaca:** {b['pembaca']}", "", f"**Janji:** {b['janji']}", "", f"**Inti:** {b.get('inti') or '(belum dirumuskan)'}", "", f"**Bukan:** {b.get('bukan', '')}"]
    for i in b["bab"]:
        o += ["", f"## Bab {i['no']}. {i['judul']}", "", f"- Status: {i.get('status', 'rencana')}", f"- Tugas: {i.get('tugas', '')}"]
        if i.get("bahan"): o.append(f"- Bahan: {i['bahan']}")
        o += [f"- Membuka: {s['isi']} (dijawab di Bab {s.get('dibayar') or '?'})" for s in b.get("setoran", []) if s.get("dibuka") == i["no"]]
        o += [f"- Menjawab: {s['isi']} (dari Bab {s['dibuka']})" for s in b.get("setoran", []) if s.get("dibayar") == i["no"]]
    p = f / "hasil" / "kerangka.md"; p.parent.mkdir(exist_ok=True); p.write_text("\n".join(o) + "\n", encoding="utf-8"); print(p)


def konteks(f, no):
    b = muat(f); ini = next((i for i in b["bab"] if i["no"] == no), None)
    if not ini: sys.exit(f"Bab {no} tidak ada di buku.json")
    j = lambda x: json.dumps(x, ensure_ascii=False)
    print(f"# Konteks Bab {no}\n\nJudul: {b['judul']} ({b['jenis']})\nPembaca: {b['pembaca']}\nJanji: {b['janji']}\nInti: {b.get('inti', '')}\nBukan: {b.get('bukan', '')}\n\nBab ini: {j(ini)}\n\n## Kerangka")
    for i in b["bab"]: print(f"{i['no']}. {i['judul']}: {i.get('tugas', '')}")
    for k in ("mandat", "arahan", "kunci", "glosarium", "istilah", "aturan", "tokoh"):
        if b.get(k): print(f"\n## {k}"); [print("-", j(x)) for x in b[k]]
    milik = {i: x for i, x in baca(f).items() if no in x["bab"]}
    if milik: print("\n## Kartu bab ini"); [print(baris(i, x) + (f' Kata asli: "{x["kutipan"]}"' if x["kutipan"] else "")) for i, x in milik.items()]
    orang = [x for x in b.get("orang", []) if no in x.get("bab", [])]
    if orang: print("\n## Orang nyata di bab ini"); [print("-", j(x)) for x in orang]
    if b.get("linimasa"): print("\n## linimasa"); [print("-", j(x)) for x in b["linimasa"] if x.get("bab", 0) <= no]
    buka = [s for s in b.get("setoran", []) if s.get("dibuka", 0) <= no and (s.get("dibayar") is None or s["dibayar"] >= no)]
    if buka: print("\n## Janji yang masih terbuka"); [print("-", j(s)) for s in buka]
    for n in range(1, no):
        r = ringkasan(f, n)
        if r.exists():
            t = r.read_text(encoding="utf-8")
            basi = berkas(f, n).exists() and f"naskah: {sidik(berkas(f, n))}" not in t
            print(f"\n## Ringkasan Bab {n}{' (BASI, naskah sudah berubah)' if basi else ''}\n{t.strip()}")
        elif berkas(f, n).exists(): print(f"\n## Bab {n}: BELUM ADA RINGKASAN, baca naskahnya")
    p = berkas(f, no - 1)
    if no > 1 and p.exists(): print("\n## Akhir bab sebelumnya\n" + " ".join(p.read_text(encoding="utf-8").split()[-200:]))


def segel(f, no):
    r, p = ringkasan(f, no), berkas(f, no)
    if not r.exists() or not p.exists(): sys.exit("ringkasan atau naskah belum ada")
    t = re.sub(r"^naskah: .*\n?", "", r.read_text(encoding="utf-8"), flags=re.M).rstrip()
    if len(kata(t)) < 20: sys.exit("ringkasan kurang dari 20 kata")
    r.write_text(f"{t}\n\nnaskah: {sidik(p)}\n", encoding="utf-8"); print("disegel: Bab", no)


def halaman_baru(p):
    """Tiap bab mulai di halaman baru."""
    import docx
    d = docx.Document(p); d.styles["Heading 1"].paragraph_format.page_break_before = True; d.save(p)


def cari_istilah(k, t):
    """Kemunculan pertama istilah. Yang seluruhnya kapital (SK, IF) harus persis; selain itu huruf besar kecil disamakan."""
    return re.search(r"(?<!\w)" + re.escape(k) + r"(?!\w)", t, 0 if k.isupper() else re.I)


def catat(t, isi, nomor, ext, istilah=None):
    """Pasang nomor sumber yang bisa diklik, plus catatan kecil di dekat paragraf (EPUB) atau di kaki halaman (Word).
    Tiap sumber dicatat sekali per bab. Tabel cukup nomornya.
    istilah: {kata: arti}, dicatat sekali di kemunculan pertama lalu dikeluarkan dari daftar."""
    sudah = set(); tautan = lambda x: f"[[{nomor[x]}]](#sumber-{nomor[x]})"; o = []
    for blok in t.split("\n\n"):
        if blok.lstrip().startswith("|"):
            o.append(re.sub(r"\[(S\d+)\]", lambda m: tautan(m[1]), blok)); continue
        baru = [x for x in dict.fromkeys(re.findall(r"\[(S\d+)\]", blok)) if x not in sudah]; sisa = set(baru); sudah |= sisa
        def ganti(m):
            x = m[1]
            if ext == "docx" and x in sisa:
                sisa.discard(x); return f"{tautan(x)}^[Sumber {nomor[x]}: {isi(x)}]"
            return tautan(x)
        arti = []
        if istilah and not re.match(r"\s*(?:#|>|!\[|:::)", blok):
            for k in list(istilah):
                m = cari_istilah(k, blok)
                if not m: continue
                a = istilah.pop(k); arti.append((m.start(), f"*{m[0]}*: {a}."))
                if ext == "docx": blok = blok[:m.end()] + f"^[*{m[0]}*: {a}.]" + blok[m.end():]
        o.append(re.sub(r"\[(S\d+)\]", ganti, blok))
        kecil = [x for _, x in sorted(arti)] + [f"[{nomor[x]}] {isi(x)}" for x in baru]
        if ext == "epub" and kecil: o.append("::: {.catatan}\n" + "\n\n".join(kecil) + "\n:::")
    return "\n\n".join(o)


def pisah(t):
    """[S1, S2] menjadi [S1] [S2]."""
    return re.sub(r"\[S\d+(?:\s*[,;]\s*S\d+)+\]", lambda m: " ".join(f"[{x}]" for x in re.findall(r"S\d+", m[0])), t)


def rakit(f, draf):
    b = muat(f); err = [x for x in periksa(f) if x[0] == "ERROR"]
    belum = [i["no"] for i in b["bab"] if i.get("status") != "final"]
    if (err or belum) and not draf: sys.exit(f"belum bisa dirakit: {len(err)} ERROR, bab belum final: {belum}. Pakai --draf untuk versi baca.")
    if not shutil.which("pandoc"): sys.exit("pandoc tidak ditemukan")
    out = f / "hasil"; out.mkdir(exist_ok=True); bab = []; pakai = []
    s = json.loads((f / "sumber.json").read_text(encoding="utf-8")) if (f / "sumber.json").exists() else {}
    for i in b["bab"]:
        if not berkas(f, i["no"]).exists(): continue
        t = berkas(f, i["no"]).read_text(encoding="utf-8")
        t = pisah(t)
        for x in re.findall(r"\[(S\d+)\]", t):
            if x not in pakai: pakai.append(x)
        t = re.sub(r" ?\[(?:PENGALAMAN|CONTOH)\]", "", t)
        # baris isian yang berdiri sendiri jangan terbaca sebagai garis pemisah
        t = re.sub(r"(?m)^_{20,}$", lambda m: "\\_" * 30, t)
        t = re.sub(r"\A# ", f"# [Bab {i['no']}.]{{.nomor}} ", t.strip())
        if i.get("label"): t = re.sub(r"\A(# .*)", lambda m: f"{m[1]}\n\n::: {{.label}}\n*{i['label']}*\n:::", t)
        bab.append(t)
    luar = lambda k: [pisah((f / x).read_text(encoding="utf-8").strip()) for x in b.get(k, [])]
    for x in re.findall(r"\[(S\d+)\]", "\n".join(luar("belakang"))):
        if x not in pakai: pakai.append(x)
    nomor = {x: n for n, x in enumerate(pakai, 1)}
    isi = lambda x, k=("penulis", "judul", "tahun"): ", ".join(str(s.get(x, {}).get(y, "?")) for y in k if y != "penulis" or s.get(x, {}).get(y))
    daftar = ["# Sumber\n\n" + "\n".join(f"{n}. []{{#sumber-{n}}}" + isi(x, ("penulis", "judul", "tahun", "lokasi")) for x, n in nomor.items())] if pakai else []
    nama = f.name + ("-draf" if draf else "")
    for ext in ("docx", "epub"):
        md = out / f"{nama}.{ext}.md"; istilah = {x["istilah"]: x["arti"].rstrip(".") for x in b.get("glosarium", [])}
        md.write_text("\n\n".join(luar("depan") + [catat(t, isi, nomor, ext, istilah) for t in bab] + [catat(t, isi, nomor, ext) for t in luar("belakang")] + daftar) + "\n", encoding="utf-8")
        opsi = ["--css", str(Path(__file__).resolve().parent.parent / "aset" / "buku.css"), "--split-level=1"] if ext == "epub" else []
        if ext == "epub" and b.get("sampul"): opsi += ["--epub-cover-image", str(f / b["sampul"])]
        if b.get("subjudul"): opsi += ["-M", f"subtitle={b['subjudul']}"]
        subprocess.run(["pandoc", str(md), "-f", "markdown-yaml_metadata_block+autolink_bare_uris", "--toc", "--toc-depth=2", "-M", f"title={b['judul']}", "-M", f"author={b.get('penulis', '')}", "-M", "lang=id", "-M", "toc-title=Daftar Isi", f"--resource-path={f}",
                        *opsi, "-o", str(out / f"{nama}.{ext}")], check=True)
        if ext == "docx": halaman_baru(out / f"{nama}.docx"); md.unlink()
        else: md.replace(out / f"{nama}.md")
        print(out / f"{nama}.{ext}")


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) < 2: sys.exit(__doc__)
    f = Path(a[1]).expanduser().resolve()
    if a[0] in ("mulai", "konteks", "segel") and len(a) < 3: sys.exit(__doc__)
    if a[0] == "mulai": mulai(f, a[2])
    elif a[0] == "status": status(f)
    elif a[0] == "kerangka": kerangka(f)
    elif a[0] == "papan": papan(f, muat(f))
    elif a[0] == "konteks": konteks(f, int(a[2]))
    elif a[0] == "segel": segel(f, int(a[2]))
    elif a[0] == "rakit": rakit(f, "--draf" in a)
    else: sys.exit(__doc__)
