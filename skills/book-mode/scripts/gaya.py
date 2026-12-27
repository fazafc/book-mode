#!/usr/bin/env python3
"""gaya.py <folder>   ukur irama kalimat tiap bab. Petunjuk, bukan pemeriksaan. Lihat references/gaya.md."""
import re, statistics, sys
from collections import Counter
from pathlib import Path


def ukur(t):
    t = re.sub(r"(?m)^\s*(?:[|#>]|:::).*$", "", t)
    t = re.sub(r" ?\[(?:S\d+(?:\s*[,;]\s*S\d+)*|PENGALAMAN|CONTOH)\]|[*_]", "", t)
    k = [x for x in re.split(r"(?<=[.!?”\"])\s+|\n\s*\n", t) if len(re.findall(r"\w+", x)) > 1]
    if not k: return None
    w = re.findall(r"[^\W\d_]+(?:-[^\W\d_]+)*", t.lower()); per = lambda x: 1000 * w.count(x) / len(w)
    n = [len(x.split()) for x in k]
    return {"median": statistics.median(n), "panjang": 100 * sum(x > 20 for x in n) / len(n), "yang": per("yang"), "adalah": per("adalah"),
            "tanya": 100 * sum("?" in x for x in k) / len(k), "ganda": [x.strip() for x in k if len(re.findall(r"\byang\b", x, re.I)) > 1]}


RUMUS = {"Berdasarkan ...": r"\bBerdasarkan\b", "Menurut ...": r"\bMenurut\b", "X dan rekannya + kerja, dan ...": r"(?:dan rekannya|[Tt]im [A-Z][\w-]+)(?: pernah| lalu)? (?:me\w+)[^.]*?, dan ",
         "bukan X, tapi Y": r"\b[Bb]ukan [^.,]{1,50}, (?:tapi|melainkan)\b"}


def rumus(t):
    """Bentuk kalimat yang dipakai berulang, dan kata pembuka paragraf yang paling sering."""
    p = [x for x in re.split(r"\n\s*\n", t) if re.match(r"[A-Z]", x)]
    return {k: len(re.findall(r, t)) for k, r in RUMUS.items()}, Counter(x.split()[0].strip(",.") for x in p).most_common(5), len(p)


if __name__ == "__main__":
    if len(sys.argv) != 2: sys.exit(__doc__)
    fs = sorted((Path(sys.argv[1]).expanduser() / "bab").glob("*.md"))
    print("bab  median  >20 kata  yang/1000  adalah/1000  tanya/100")
    for nama, t in [(f.stem, f.read_text(encoding="utf-8")) for f in fs] + [("semua", "\n\n".join(f.read_text(encoding="utf-8") for f in fs))]:
        u = ukur(t)
        if u: print(f"{nama:5}{u['median']:6.0f}{u['panjang']:9.0f}%{u['yang']:10.0f}{u['adalah']:12.0f}{u['tanya']:11.0f}")
    if u: print(f"-- {len(u['ganda'])} kalimat memakai 'yang' dua kali atau lebih"); [print("  ", x[:110]) for x in u["ganda"][:10]]
    r, buka, n = rumus(t); print("-- rumus berulang:", r); print(f"-- pembuka {n} paragraf:", dict(buka))
