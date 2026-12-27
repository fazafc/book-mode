#!/usr/bin/env python3
"""EPUB hasil rakit menjadi PDF ukuran buku (A5): sampul, daftar isi, nomor halaman, tautan.
Pakai: pdf.py buku.epub keluar.pdf   (perlu Google Chrome atau Chromium)"""
import os, re, shutil, subprocess, sys, tempfile, time, zipfile
from pathlib import Path

CSS = """
@page{size:148mm 210mm;margin:17mm 16mm 19mm;@bottom-center{content:counter(page);font:8pt Georgia,serif;color:#888}}
@page sampul{margin:0;@bottom-center{content:none}}
@page judul{@bottom-center{content:none}}
html{font-size:10.5pt}body{margin:0;font-family:Georgia,'Times New Roman',serif;line-height:1.5}
.sampul{page:sampul;height:210mm;width:148mm;overflow:hidden}
.sampul img,.sampul svg{width:148mm;height:210mm;object-fit:contain;display:block}
.titlepage{page:judul;break-before:page;text-align:center;padding-top:55mm}
.titlepage h1{break-before:auto;margin:0 0 .5em;font-size:26pt}
h1{margin-top:0;font-size:20pt;line-height:1.2}h2{font-size:13pt}
p{orphans:2;widows:2}.catatan,blockquote{break-inside:avoid}thead{display:table-header-group}
nav{break-before:page}nav h1{break-before:auto}nav ol ol{display:none}nav li{margin:.7em 0}
figure{margin:1.2em 0;break-inside:avoid}figure img{display:block;max-width:100%;height:auto}
col{width:auto!important}h2+p:has(+table){break-after:avoid}
"""

def chrome():
    for c in ("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "/Applications/Chromium.app/Contents/MacOS/Chromium",
              *(shutil.which(n) for n in ("google-chrome", "chromium", "chromium-browser"))):
        if c and os.path.exists(c): return c
    sys.exit("Google Chrome atau Chromium tidak ditemukan")

def gabung(d):
    isi = lambda p: re.search(r"<body[^>]*>(.*)</body>", p.read_text(), re.S)[1]
    t = d / "EPUB" / "text"; bab = sorted(t.glob("ch*.xhtml")); awal = {}
    for p in bab:
        m = re.search(r'\bid="([^"]+)"', isi(p)); awal[p.name] = m[1] if m else ""
    def taut(s):
        s = re.sub(r'href="(?:text/)?(ch\d+\.xhtml)(?:#([^"]*))?"', lambda m: f'href="#{m[2] or awal.get(m[1], "")}"', s)
        return re.sub(r'((?:src|href)=")\.\./', r"\1EPUB/", s)
    sampul = f'<div class="sampul">{taut(isi(t / "cover.xhtml"))}</div>' if (t / "cover.xhtml").exists() else ""
    sampul = sampul.replace('preserveAspectRatio="xMidYMid"', 'preserveAspectRatio="xMidYMid slice"')
    nav = re.search(r'<nav[^>]*epub:type="toc".*?</nav>', (d / "EPUB" / "nav.xhtml").read_text(), re.S)
    gaya = "".join(p.read_text() for p in sorted((d / "EPUB" / "styles").glob("*.css")))
    judul = re.search(r"<title>(.*?)</title>", (t / "title_page.xhtml").read_text(), re.S)[1]
    return (f'<!DOCTYPE html><html lang="id"><head><meta charset="utf-8"><title>{judul}</title><style>{gaya}{CSS}</style></head><body>'
            + sampul + taut(isi(t / "title_page.xhtml")) + taut(nav[0] if nav else "") + "".join(taut(isi(p)) for p in bab) + "</body></html>")

def main():
    if len(sys.argv) != 3: sys.exit(__doc__)
    epub, keluar = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(); c = chrome()
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as x:
        d = Path(x); zipfile.ZipFile(epub).extractall(d)
        (d / "buku.html").write_text(gabung(d)); hasil = d / "buku.pdf"
        p = subprocess.Popen([c, "--headless=new", "--disable-gpu", "--no-first-run", f"--user-data-dir={d}/profil", "--no-pdf-header-footer",
                              "--generate-pdf-document-outline", f"--print-to-pdf={hasil}", (d / "buku.html").as_uri()], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        lama = -1
        for _ in range(90):  # Chrome kadang tidak menutup diri setelah PDF jadi
            time.sleep(1); n = hasil.stat().st_size if hasil.exists() else 0
            if n and n == lama: break
            lama = n
        p.kill(); p.wait()
        if not hasil.exists() or not hasil.read_bytes().rstrip().endswith(b"%%EOF"): sys.exit("PDF gagal dibuat")
        shutil.copy(hasil, keluar)
    print(keluar)

if __name__ == "__main__": main()
