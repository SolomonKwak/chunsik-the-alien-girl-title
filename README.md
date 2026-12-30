# Chunsik the Alien Girl Title

A heavy, slanted display typeface built from the title logo of the Korean web animation *Chunsik the Alien Girl* by WSC Studio.

![Specimen](documentation/specimen.png)

(The larger line of each pair is this font.)

외계소녀춘식이 타이틀체 is a free Korean display font (무료 한글 제목 글꼴) for titles, thumbnails, posters and game logos. It is not meant for body text. The font has one style, Regular.

## Use on the web

```css
@font-face {
  font-family: "Chunsik the Alien Girl Title";
  src: url("https://cdn.jsdelivr.net/gh/SolomonKwak/chunsik-the-alien-girl-title@v1.5/fonts/webfonts/ChunsiktheAlienGirlTitle-Regular.woff2") format("woff2");
  font-weight: 400;
  font-display: swap;
}

h1 {
  font-family: "Chunsik the Alien Girl Title", sans-serif;
  font-weight: 400;
}
```

The WOFF2 file is about 660 KB because it holds every Hangul syllable. Set `font-weight: 400` so that browsers do not add a false bold.

## Install on a computer

Download `fonts/ttf/ChunsiktheAlienGirlTitle-Regular.ttf` and open it, or get the ZIP from https://wsc-studio.com/chunsikche/.

## Coverage

11,172 Hangul syllables, Latin for European languages and Vietnamese, Greek, Cyrillic, Devanagari, Japanese kana and 3,066 kanji, and common symbols. Lowercase Latin, Greek and Cyrillic letters appear as capitals.

As in the logo, 외 has an alien face with antennae and 춘 carries the character 美.

Version 1.5 adds letters for more Cyrillic languages (Tajik, Uzbek, Tatar, Bashkir, Chuvash, Azerbaijani, Sakha, Chechen, Ossetic and others) and for Bambara, Hausa, Fulah, Twi and Yoruba.

## Sources

The glyphs are drawn in Python (`sources/latin.py`, `jamo.py`, `ext.py`, `deva.py`). `sources/ChunsiktheAlienGirlTitle-Regular.ufoz` is exported from the built font. The kanji are adapted from Noto Sans JP; every other glyph was drawn for this font.

To build, run:

```
pip install -r requirements.txt
bash sources/build.sh
```

The script downloads Noto Sans JP from google/fonts for the kanji. Kanji outlines may differ slightly by the Noto Sans JP version.

## License

SIL Open Font License 1.1. See `OFL.txt`. Free for personal and commercial use in video, print, websites, apps and games. No credit is required. The font file may not be sold on its own. The license covers the font only, not the title or characters of the series. `sources/logo.svg` is included only as the drawing the glyphs were built from. It may not be used as a logo or brand of another product.

Website: https://wsc-studio.com/en/chunsikche/
