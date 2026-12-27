#!/usr/bin/env python3
"""Periksa satu bab atau seluruh buku.
cek.py <folder buku>        seluruh buku, termasuk konsistensi antarbab
cek.py <folder buku> 3      bab 3 saja
Exit 1 kalau ada ERROR. Skrip memeriksa bentuk dan ingatan, bukan kebenaran klaim atau mutu cerita."""
import difflib, hashlib, json, re, sys
from pathlib import Path
from kartu import cek_kartu

SUARA = Path.home() / ".claude/skills/influencer-mode/scripts"
JENIS = ("praktis", "novel")
KLAIM = re.compile(r"\d+(?:[.,]\d+)*\s?(?:%|persen\b)|\b(?:penelitian|studi|riset|survei)\b", re.I)
DIALOG = re.compile(r'"[^"\n]*"|“[^”\n]*”')
ATRIBUT = re.compile(r"(!\[[^\]]*\]\([^)]*\))\{[^}]*\}")  # {width=88%} pada gambar bukan klaim
MARKA = re.compile(r"\[KONFIRMASI[^\]]*\]")


def muat(folder):
    return json.loads((Path(folder) / "buku.json").read_text(encoding="utf-8"))

def berkas(folder, no): return Path(folder) / "bab" / f"{no:02d}.md"
def ringkasan(folder, no): return Path(folder) / "ringkasan" / f"{no:02d}.md"
def sidik(p): return hashlib.sha256(p.read_bytes()).hexdigest()[:12]
def kata(t): return re.findall(r"[^\W\d_]+(?:-[^\W\d_]+)*", t)
def ada(k, t): return re.search(r"(?<!\w)" + re.escape(k) + r"(?!\w)", t, re.I)
def paragraf(t): return [p.strip() for p in re.split(r"\n\s*\n", t) if p.strip() and not p.lstrip().startswith("#")]


def cek_bab(folder, b, info):
    out = []; no = info["no"]; p = berkas(folder, no)
    def e(m): out.append(("ERROR", no, m))
    def w(m): out.append(("WARN", no, m))
    if not p.exists():
        if info.get("status", "rencana") != "rencana": e(f"berkas {p.name} tidak ada")
        return out
    t = p.read_text(encoding="utf-8")
    final = info.get("status") == "final"
    if len(re.findall(r"^# \S", t, re.M)) != 1: e("harus punya tepat satu judul '# '")
    n = len(kata(t)); lo, hi = b.get("kata_per_bab", [0, 10**9])
    if not lo <= n <= hi: w(f"{n} kata, target {lo} sampai {hi}")
    tanda = MARKA.findall(t)
    if tanda: (e if final else w)(f"{len(tanda)} [KONFIRMASI] belum dijawab: {tanda[0][:70]}")
    for i in b.get("istilah", []):
        for h in i.get("hindari", []):
            if ada(h, t): e(f"istilah '{h}' harus '{i['baku']}'")
    for a in b.get("aturan", []):
        m = re.search(a["pola"], t, re.I)
        if m: e(f"aturan penulis: '{m.group(0)}'. {a['ganti']}")
    rapat = lambda x: " ".join(x.split())
    for k in b.get("kunci", []):
        if k.get("bab") == no and rapat(k["teks"]) not in rapat(t): e(f"kalimat terkunci berubah atau hilang: \"{k['teks'][:60]}\"")
    nomor = {x["no"] for x in b["bab"]}
    for r in re.findall(r"\bBab (\d+)\b", t):
        if int(r) not in nomor: e(f"merujuk Bab {r} yang tidak ada")
    if b["jenis"] == "praktis":
        f = Path(folder) / "sumber.json"; s = json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}
        t = re.sub(r"\[S\d+(?:\s*[,;]\s*S\d+)+\]", lambda m: " ".join(f"[{x}]" for x in re.findall(r"S\d+", m[0])), t)
        for sid in sorted(set(re.findall(r"\[(S\d+)\]", t))):
            if not all(s.get(sid, {}).get(k) for k in ("judul", "lokasi", "tahun")): e(f"[{sid}] tidak lengkap di sumber.json")
        for q in paragraf(t):
            m = KLAIM.search(MARKA.sub("", ATRIBUT.sub(r"\1", q)))
            if m and not re.search(r"\[(S\d+|PENGALAMAN|CONTOH)\]", q) and not MARKA.search(q):
                e(f"klaim tanpa sumber: '{m.group(0)}' di \"{q[:60]}\"")
        if b.get("wajib_sumber") and not re.search(r"\[S\d+\]", t): w("belum ada satu pun rujukan ilmiah, padahal wajib_sumber aktif")
        if info.get("latihan", True) and not re.search(r"^## (Latihan|Coba|Praktikkan)\b", t, re.M | re.I): w("tidak ada '## Latihan' (isi latihan: false kalau disengaja)")
    else:
        narasi = DIALOG.sub(" ", t)
        orang1 = re.findall(r"\b(?:aku|saya|gue)\b", narasi, re.I)
        pov = info.get("pov", b.get("pov"))
        if pov == "dia" and orang1: w(f"sudut pandang 'dia', tapi narasi memakai '{orang1[0]}' {len(orang1)} kali di luar dialog")
        if pov == "aku" and not orang1: w("sudut pandang 'aku', tapi narasi tidak pernah memakainya")
        nama = {x for k in b.get("tokoh", []) for q in [k["nama"], *k.get("alias", [])] for x in q.split()}
        dekat = {}
        # hanya huruf besar di tengah kalimat: kata pertama kalimat bukan bukti nama
        for k in set(re.findall(r"(?<=[a-z,] )[A-Z][a-z]{3,}", t)) - nama:
            m = difflib.get_close_matches(k, [x for x in nama if len(x) > 3], 1, .8)
            if m: dekat[k] = m[0]
        for k, m in sorted(dekat.items()): w(f"nama '{k}' mirip tokoh '{m}': salah eja atau tokoh baru?")
        for k in b.get("tokoh", []):
            if k.get("keluar_di_bab") and no > k["keluar_di_bab"] and any(ada(x, t) for x in [k["nama"], *k.get("alias", [])]):
                w(f"{k['nama']} keluar cerita di Bab {k['keluar_di_bab']} tapi disebut lagi: kenangan atau kesalahan?")
    if final:
        r = ringkasan(folder, no)
        if not r.exists(): e("final tanpa ringkasan")
        elif f"naskah: {sidik(p)}" not in r.read_text(encoding="utf-8"): e("naskah berubah setelah ringkasan disegel: perbarui ringkasan, lalu buku.py segel")
    contoh = Path(folder) / "suara.txt"
    if contoh.exists() and contoh.read_text(encoding="utf-8").strip() and SUARA.exists():
        sys.path.insert(0, str(SUARA)); from suara import ukur, banding
        isi = DIALOG.sub(" ", t) if b["jenis"] == "novel" else t
        for x in banding(ukur(contoh.read_text(encoding="utf-8")), ukur(isi)): w("suara: " + x)
    return out


def cek_buku(folder, b):
    out = []
    def e(m): out.append(("ERROR", 0, m))
    def w(m): out.append(("WARN", 0, m))
    if b.get("jenis") not in JENIS: e("jenis harus praktis atau novel"); return out
    for k in ("judul", "pembaca", "janji"):
        if not b.get(k): e(f"buku.json: '{k}' kosong")
    if b.get("bab") and not b.get("inti"): w("'inti' kosong: rumuskan seluruh buku dalam satu paragraf")
    no = [x["no"] for x in b["bab"]]
    if no != list(range(1, len(no) + 1)): e("nomor bab harus urut mulai 1")
    tertulis = [n for n in no if berkas(folder, n).exists()]
    liar = [p.name for p in (Path(folder) / "bab").glob("*.md") if p not in [berkas(folder, n) for n in no]]
    if liar: e(f"berkas bab tidak terdaftar di buku.json: {', '.join(liar)}")
    ok = b.get("disetujui", {})
    if tertulis and not ok.get("kerangka"): e("bab sudah ditulis sebelum kerangka disetujui penulis")
    if len(tertulis) > 1 and not ok.get("bab_contoh"): e("lebih dari satu bab ditulis sebelum bab contoh disetujui")
    akhir = bool(no) and all(x.get("status") == "final" for x in b["bab"])
    for s in b.get("setoran", []):
        d, y = s.get("dibuka"), s.get("dibayar")
        if y is None: (e if akhir else w)(f"janji belum dibayar: {s['isi']} (dibuka Bab {d})")
        elif y not in no or d not in no: e(f"setoran '{s['isi']}' menunjuk bab yang tidak ada")
        elif y < d: e(f"setoran '{s['isi']}' dibayar di Bab {y} sebelum dibuka di Bab {d}")
    for o in b.get("orang", []):
        siap = [n for n in o.get("bab", []) if any(x["no"] == n and x.get("status") == "final" for x in b["bab"])]
        if siap and not o.get("dibaca"): e(f"Bab {siap[0]} final, tapi bagian tentang {o['siapa']} belum ditunjukkan ke orangnya (isi dibaca: tanggal, atau alasan kalau tidak bisa)")
    for k in b.get("abaikan", []):
        if not k.get("alasan") or not k.get("pola"): e("abaikan harus berisi pola dan alasan")
    semua = "\n".join(berkas(folder, n).read_text(encoding="utf-8") for n in tertulis)
    for k in b.get("glosarium", []):
        if not k.get("istilah") or not k.get("arti"): e("glosarium harus berisi istilah dan arti")
        elif tertulis and not ada(k["istilah"], semua): w(f"glosarium: '{k['istilah']}' tidak ada di naskah")
    for k in b.get("kunci", []):
        if k.get("bab") not in no or not k.get("teks"): e("kunci harus menunjuk bab yang ada dan berisi teks")
    out += cek_kartu(folder, b)
    lalu = None
    for k in b.get("linimasa", []):  # urut sesuai penceritaan
        if k.get("kilas_balik"): continue
        if lalu and k["waktu"] < lalu["waktu"]: e(f"linimasa mundur: '{k['kejadian']}' {k['waktu']} setelah '{lalu['kejadian']}' {lalu['waktu']}")
        lalu = k
    pernah = {}; hit = {}
    for n in tertulis:
        ks = [x.lower() for x in kata(re.sub(r"^#.*$", "", berkas(folder, n).read_text(encoding="utf-8"), flags=re.M))]
        for i in range(len(ks) - 7):
            g = " ".join(ks[i:i + 8])
            if pernah.setdefault(g, n) != n: hit.setdefault((pernah[g], n), g)
    for (a, c), g in hit.items(): w(f"kalimat berulang di Bab {a} dan {c}: \"{g}\"")
    return out


def saring(folder, h):
    """Pisahkan WARN yang sudah dibaca dan diberi alasan. ERROR tidak pernah disaring."""
    pola = [k["pola"] for k in muat(folder).get("abaikan", []) if k.get("alasan") and k.get("pola")]
    diam = [x for x in h if x[0] == "WARN" and any(re.search(p, x[2], re.I) for p in pola)]
    return [x for x in h if x not in diam], len(diam)


def periksa(folder, no=None):
    b = muat(folder); out = cek_buku(folder, b)
    if any("jenis harus" in m for _, _, m in out): return out
    if no is not None:
        pilih = [i for i in b["bab"] if i["no"] == no]
        return cek_bab(folder, b, pilih[0]) if pilih else [("ERROR", no, "tidak ada di buku.json")]
    return out + [x for i in b["bab"] for x in cek_bab(folder, b, i)]


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3): sys.exit(__doc__)
    h = periksa(sys.argv[1], int(sys.argv[2]) if len(sys.argv) == 3 else None)
    h, diam = saring(sys.argv[1], h)
    for l, n, m in h: print(f"{l:5} {'buku' if not n else f'Bab {n}'}: {m}")
    err = sum(l == "ERROR" for l, _, _ in h)
    print(f"-- {'GAGAL' if err else 'LOLOS'}: {err} ERROR, {len(h) - err} WARN" + (f", {diam} WARN diabaikan dengan alasan" if diam else "")); sys.exit(bool(err))
