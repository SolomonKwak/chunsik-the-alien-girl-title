# Chunsik the Alien Girl Title

A heavy, slanted display typeface built from the title logo of the Korean web animation *Chunsik the Alien Girl* by WSC Studio.

![Specimen](documentation/specimen.png)

(The larger line of each pair is this font.)

## Coverage

11,172 Hangul syllables, Latin for European languages and Vietnamese, Greek, Cyrillic, Devanagari, Japanese kana and 3,066 kanji, and common symbols. Lowercase Latin, Greek and Cyrillic letters appear as capitals.

As in the logo, 외 has an alien face with antennae and 춘 carries the character 美.

## Sources

The glyphs are drawn in Python (`sources/latin.py`, `jamo.py`, `ext.py`, `deva.py`). `sources/ChunsikTheAlienGirlTitle-Regular.ufoz` is exported from the built font. The kanji are adapted from Noto Sans JP; every other glyph was drawn for this font.

To build, put `NotoSansJP.ttf` (variable, from google/fonts) in `sources/` and run:

```
pip install fonttools shapely skia-pathops
cd sources
python build.py out.ttf --kanji
python names.py title out.ttf ChunsikTheAlienGirlTitle-Regular.ttf
```

## License

SIL Open Font License 1.1. See `OFL.txt`. The license covers the font only, not the title or characters of the series. `sources/logo.svg` is included only as the drawing the glyphs were built from. It may not be used as a logo or brand of another product.

Website: https://wsc-studio.com/en/chunsikche/
