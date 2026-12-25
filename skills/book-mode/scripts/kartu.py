"""Kartu Zettelkasten untuk buku: satu berkas, satu gagasan, saling terhubung lewat [[K01]]."""
import json, re
from pathlib import Path

JENIS = ("cerita", "tanya", "sumber", "gagasan")
rapat = lambda t: re.sub(r"\s+", " ", t).strip().lower()


def baca(folder):
    """{id: kartu}. Kepala berkas: baris 'kunci: nilai' di antara dua ---."""
    out = {}
    for p in sorted((Path(folder) / "kartu").glob("*.md")):
        m = re.match(r"---\n(.*?)\n---\n?(.*)", p.read_text(encoding="utf-8"), re.S)
        k = dict(re.findall(r"^(\w+):[ \t]*(.*)$", m[1], re.M)) if m else {}
        isi = m[2].strip() if m else ""
        out[p.stem] = {"jenis": k.get("jenis", "").strip(), "bab": [int(x) for x in re.findall(r"\d+", k.get("bab", ""))],
                       "kutipan": k.get("kutipan", "").strip().strip('"'), "sumber": k.get("sumber", "").strip(),
                       "isi": isi, "ke": re.findall(r"\[\[([^\]|]+)", isi)}
    return out


def terjawab(k, i):
    """Pertanyaan terjawab kalau ada kartu sumber yang terhubung dengannya, dari arah mana pun."""
    return any(x["jenis"] == "sumber" and (i in x["ke"] or n in k[i]["ke"]) for n, x in k.items())


def cek_kartu(folder, b):
    out = []; k = baca(folder); f = Path(folder)
    def e(m): out.append(("ERROR", 0, m))
    def w(m): out.append(("WARN", 0, m))
    mentah = rapat((f / "cerita-mentah.md").read_text(encoding="utf-8")) if (f / "cerita-mentah.md").exists() else ""
    s = json.loads((f / "sumber.json").read_text(encoding="utf-8")) if (f / "sumber.json").exists() else {}
    nomor = {x["no"] for x in b["bab"]}
    for i, x in k.items():
        if x["jenis"] not in JENIS: e(f"kartu {i}: jenis harus {', '.join(JENIS)}"); continue
        if not x["isi"]: e(f"kartu {i}: kosong")
        if len(x["isi"].split()) > 120: w(f"kartu {i}: lebih dari 120 kata, mungkin lebih dari satu gagasan")
        for t in x["ke"]:
            if t not in k: e(f"kartu {i}: menghubung ke [[{t}]] yang tidak ada")
        for n in x["bab"]:
            if n not in nomor: e(f"kartu {i}: Bab {n} tidak ada")
        if x["jenis"] == "cerita" and b["jenis"] == "praktis":
            if not x["kutipan"]: e(f"kartu {i}: cerita tanpa kutipan kata asli penulis")
            elif rapat(x["kutipan"]) not in mentah: e(f"kartu {i}: kutipan tidak ada di cerita-mentah.md")
        if x["jenis"] == "sumber" and not all(s.get(x["sumber"], {}).get(q) for q in ("judul", "lokasi", "tahun")):
            e(f"kartu {i}: sumber '{x['sumber']}' tidak lengkap di sumber.json")
        if x["jenis"] == "gagasan" and not x["ke"]: w(f"kartu {i}: gagasan belum terhubung ke cerita atau sumber")
    return out


def baris(i, x):
    return f"- **{i}** ({x['jenis']}{', ' + x['sumber'] if x['sumber'] else ''}) {rapat_tampil(x['isi'])}"

def rapat_tampil(t): return re.sub(r"\s+", " ", t)


def papan(folder, b):
    k = baca(folder); o = [f"# Papan kartu: {b['judul']}", "", "Dibuat otomatis dari `kartu/`. Ubah kartunya, bukan berkas ini."]
    if b.get("inti"): o += ["", f"**Inti buku:** {b['inti']}"]
    for n in b["bab"]:
        milik = {i: x for i, x in k.items() if n["no"] in x["bab"]}
        o += ["", f"## Bab {n['no']}. {n['judul']}", ""] + [baris(i, x) for j in JENIS for i, x in milik.items() if x["jenis"] == j]
        if not any(x["jenis"] == "cerita" for x in milik.values()): o.append("- **BELUM ADA CERITA.** Tanya penulis dulu.")
    lepas = [i for i, x in k.items() if not x["bab"]]
    buka = [i for i, x in k.items() if x["jenis"] == "tanya" and not terjawab(k, i)]
    o += ["", "## Pertanyaan riset yang belum terjawab", ""] + ([baris(i, k[i]) for i in buka] or ["- Tidak ada."])
    o += ["", "## Kartu yang belum punya bab", ""] + ([baris(i, k[i]) for i in lepas] or ["- Tidak ada."])
    p = Path(folder) / "hasil" / "papan.md"; p.parent.mkdir(exist_ok=True); p.write_text("\n".join(o) + "\n", encoding="utf-8")
    kosong = [n["no"] for n in b["bab"] if not any(x["jenis"] == "cerita" and n["no"] in x["bab"] for x in k.values())]
    print(f"{p}\n-- {len(k)} kartu, {len(buka)} pertanyaan terbuka, {len(lepas)} tanpa bab, bab tanpa cerita: {kosong or 'tidak ada'}")
