#!/bin/bash
# Builds fonts/ttf and fonts/webfonts from the drawings in this folder.
set -e
cd "$(dirname "$0")"
if [ ! -f NotoSansJP.ttf ]; then
  curl -fL -o NotoSansJP.ttf "https://github.com/google/fonts/raw/main/ofl/notosansjp/NotoSansJP%5Bwght%5D.ttf"
fi
N=ChunsiktheAlienGirlTitle-Regular
python3 build.py /tmp/$N-raw.ttf --kanji
python3 names.py title /tmp/$N-raw.ttf ../fonts/ttf/$N.ttf
python3 -c "from fontTools.ttLib import TTFont; f=TTFont('../fonts/ttf/$N.ttf'); f.flavor='woff2'; f.save('../fonts/webfonts/$N.woff2')"
