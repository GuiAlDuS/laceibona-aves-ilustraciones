#!/usr/bin/env python3
"""Refresh this repository from the La Ceibona illustrations folder.

Copies every <genus>-<species>.png (and -2.png) from the source folder into
illustrations/, makes small previews in previews/, and rewrites especies.csv
and the gallery in README.md.

Usage:  python3 tools/actualizar.py [source folder]
Default source: ../HomeAssistant/Aves/arte/illustrations (next to this repo).

English and Spanish names come from BirdNET's label lists, downloaded on each
run (they are not stored here: they carry their own licence). A name already
in especies.csv is kept, so a name corrected by hand stays corrected.
Needs Pillow.
"""
import csv
import json
import re
import shutil
import sys
import urllib.request
from pathlib import Path

from PIL import Image

REPO = Path(__file__).resolve().parent.parent
SRC = Path(sys.argv[1]) if len(sys.argv) > 1 else REPO.parent / "HomeAssistant" / "Aves" / "arte" / "illustrations"
ILL = REPO / "illustrations"
PRE = REPO / "previews"
CSV = REPO / "especies.csv"
README = REPO / "README.md"
NAME = re.compile(r"^[a-z]+-[a-z]+(-2)?\.png$")
PREVIEW_HEIGHT = 200

EN_URL = "https://raw.githubusercontent.com/adamoberley/HABirdDashboard/HABirdDashboard/avian/scripts/labels.txt"
ES_URL = "https://raw.githubusercontent.com/Twarner491/AvianVisitors/main/model/l18n/labels_es.json"
# File name -> the name BirdNET uses, where they differ.
BIRDNET_NAME = {"Strix virgata": "Ciccaba virgata", "Botaurus exilis": "Ixobrychus exilis"}
# Names BirdNET's lists lack.
FIXED = {"Strix virgata": ("Mottled Owl", "Cárabo Café")}


def fetch(url):
    with urllib.request.urlopen(url, timeout=60) as r:
        return r.read().decode("utf-8")


def main():
    pngs = sorted(p for p in SRC.glob("*.png") if NAME.match(p.name))
    if not pngs:
        sys.exit(f"no <genus>-<species>.png files in {SRC}")
    ILL.mkdir(exist_ok=True)
    PRE.mkdir(exist_ok=True)

    wanted = {p.name for p in pngs}
    for old in ILL.glob("*.png"):
        if old.name not in wanted:
            print("removed", old.name)
            old.unlink()
            (PRE / (old.stem + ".webp")).unlink(missing_ok=True)

    for p in pngs:
        dst = ILL / p.name
        if not dst.exists() or dst.read_bytes() != p.read_bytes():
            shutil.copyfile(p, dst)
            print("copied", p.name)
        prev = PRE / (p.stem + ".webp")
        if not prev.exists() or prev.stat().st_mtime < dst.stat().st_mtime:
            im = Image.open(dst)
            w = round(im.width * PREVIEW_HEIGHT / im.height)
            im.resize((w, PREVIEW_HEIGHT), Image.LANCZOS).save(prev, "WEBP", quality=85)

    known = {}
    if CSV.exists():
        with CSV.open(encoding="utf-8") as f:
            for row in csv.DictReader(f):
                known[row["scientific_name"]] = (row["english"], row["spanish"])

    slugs = sorted({p.stem.removesuffix("-2") for p in pngs})
    need = [s for s in slugs if s.replace("-", " ").capitalize() not in known]
    en, es = {}, {}
    if need:
        en = dict(l.split("_", 1) for l in fetch(EN_URL).splitlines() if "_" in l)
        es = json.loads(fetch(ES_URL))

    rows = []
    for s in slugs:
        sci = s.replace("-", " ").capitalize()
        if sci in known:
            eng, spa = known[sci]
        elif sci in FIXED:
            eng, spa = FIXED[sci]
        else:
            b = BIRDNET_NAME.get(sci, sci)
            eng, spa = en.get(b, ""), es.get(b, "")
            if spa == b:
                spa = ""
            if not eng or not spa:
                print(f"missing a name for {sci}: fill it in especies.csv")
        files = [f for f in (s + ".png", s + "-2.png") if f in wanted]
        rows.append({"scientific_name": sci, "english": eng, "spanish": spa,
                     "files": " ".join(files)})

    with CSV.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["scientific_name", "english", "spanish", "files"])
        w.writeheader()
        w.writerows(rows)

    cells = []
    for r in rows:
        stem = r["files"].split()[0][:-4]
        imgs = " ".join(f'<a href="illustrations/{fn}"><img src="previews/{fn[:-4]}.webp" height="100" alt=""></a>'
                        for fn in r["files"].split())
        cells.append(f'| {imgs} | <i>{r["scientific_name"]}</i><br>{r["spanish"]}<br>{r["english"]} |')
    gallery = ("<!-- gallery: written by tools/actualizar.py -->\n"
               f"{len(rows)} especies, {len(pngs)} ilustraciones · {len(rows)} species, {len(pngs)} illustrations\n\n"
               "| | |\n|---|---|\n" + "\n".join(cells) + "\n<!-- /gallery -->")
    text = README.read_text(encoding="utf-8")
    text = re.sub(r"<!-- gallery:.*?<!-- /gallery -->", lambda m: gallery, text, flags=re.S)
    README.write_text(text, encoding="utf-8")
    print(f"{len(rows)} species, {len(pngs)} illustrations")


if __name__ == "__main__":
    main()
