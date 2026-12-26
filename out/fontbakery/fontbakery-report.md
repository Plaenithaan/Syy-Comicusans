## FontBakery report

fontbakery version: 1.1.0







## Check results



<details><summary>[19] SyyComicusansBMP-Regular.ttf</summary>
<div>
<details>
    <summary>🔥 <b>FAIL</b> Check accent of Lcaron, dcaron, lcaron, tcaron <a href="https://fontbakery.readthedocs.io/en/stable/fontbakery/checks/universal.html#alt-caron">alt_caron</a></summary>
    <div>







* 🔥 **FAIL** <p>dcaron uses component uni030C.</p>
 [code: wrong-mark]



* 🔥 **FAIL** <p>tcaron uses component uni030C.</p>
 [code: wrong-mark]



</div>
</details>

<details>
    <summary>🔥 <b>FAIL</b> Ensure the font supports case swapping for all its glyphs. <a href="https://fontbakery.readthedocs.io/en/stable/fontbakery/checks/universal.html#case-mapping">case_mapping</a></summary>
    <div>







* 🔥 **FAIL** <p>The following glyphs lack their case-swapping counterparts:</p>
<table>
<thead>
<tr>
<th align="left">Glyph present in the font</th>
<th align="left">Missing case-swapping counterpart</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left">U+0190: LATIN CAPITAL LETTER OPEN E</td>
<td align="left">U+025B: LATIN SMALL LETTER OPEN E</td>
</tr>
<tr>
<td align="left">U+026A: LATIN LETTER SMALL CAPITAL I</td>
<td align="left">U+A7AE: LATIN CAPITAL LETTER SMALL CAPITAL I</td>
</tr>
<tr>
<td align="left">U+0283: LATIN SMALL LETTER ESH</td>
<td align="left">U+01A9: LATIN CAPITAL LETTER ESH</td>
</tr>
</tbody>
</table>
 [code: missing-case-counterparts]



</div>
</details>

<details>
    <summary>🔥 <b>FAIL</b> Checking OS/2 usWinAscent & usWinDescent. <a href="https://fontbakery.readthedocs.io/en/stable/fontbakery/checks/universal.html#family-win-ascent-and-descent">family/win_ascent_and_descent</a></summary>
    <div>







* 🔥 **FAIL** <p>OS/2.usWinAscent value should be equal or greater than 1088, but got 960 instead</p>
 [code: ascent]



* 🔥 **FAIL** <p>OS/2.usWinDescent value should be equal or greater than 320, but got 256 instead</p>
 [code: descent]



</div>
</details>

<details>
    <summary>🔥 <b>FAIL</b> Shapes languages in all GF glyphsets. <a href="https://fontbakery.readthedocs.io/en/stable/fontbakery/checks/googlefonts.html#googlefonts-glyphsets-shape-languages">googlefonts/glyphsets/shape_languages</a></summary>
    <div>







* 🔥 **FAIL** <p>GF_Phonetics_SinoExt glyphset:</p>
<table>
<thead>
<tr>
<th align="left">FAIL messages</th>
<th align="left">Languages</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left">Mandatory orthography codepoints:</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following base characters are missing from the font: ɲ, Ɲ, ɛ</td>
<td align="left">bm_Latn (Bambara)</td>
</tr>
<tr>
<td align="left">Mandatory orthography codepoints:</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following base characters are missing from the font: Ɲ, ɛ, ɲ</td>
<td align="left">dyu_Latn (Dyula)</td>
</tr>
<tr>
<td align="left">Mandatory orthography codepoints:</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following base characters are missing from the font: ɛ</td>
<td align="left">fat_Latn (Fanti) and tw_akuapem_Latn (Akuapem Twi)</td>
</tr>
<tr>
<td align="left">Mandatory orthography codepoints:</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following base characters are missing from the font: ƴ, Ƴ</td>
<td align="left">ff_Latn (Fulah)</td>
</tr>
<tr>
<td align="left">Mandatory orthography codepoints:</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following base characters are missing from the font: ƙ, Ƙ, Ƴ, ƴ</td>
<td align="left">ha_Latn (Hausa)</td>
</tr>
<tr>
<td align="left">Mandatory orthography codepoints:</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach acutecomb to uni1EB9 when shaping the text 'ẹ́'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach gravecomb to uni1EB9 when shaping the text 'ẹ̀'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach gravecomb to m when shaping the text 'm̀'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach acutecomb to uni1ECD when shaping the text 'ọ́'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach gravecomb to uni1ECD when shaping the text 'ọ̀'</td>
<td align="left">yo_Latn (Yoruba)</td>
</tr>
</tbody>
</table>
 [code: failed-language-shaping]



* ⚠️ **WARN** <p>GF_Phonetics_SinoExt glyphset:</p>
<table>
<thead>
<tr>
<th align="left">WARN messages</th>
<th align="left">Languages</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left">Auxiliary orthography codepoints:</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: Ǥ</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: Ʒ</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: Ǯ</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: ǥ</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: ʒ</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: ǯ</td>
<td align="left">fi_Latn (Finnish)</td>
</tr>
<tr>
<td align="left">Auxiliary orthography codepoints:</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach acutecomb to aogonek when shaping the text 'ą́'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach tildecomb to aogonek when shaping the text 'ą̃'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach acutecomb to eogonek when shaping the text 'ę́'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach tildecomb to eogonek when shaping the text 'ę̃'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach tildecomb to m when shaping the text 'm̃'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach tildecomb to r when shaping the text 'r̃'</td>
<td align="left">lt_Latn (Lithuanian)</td>
</tr>
<tr>
<td align="left">Auxiliary orthography codepoints:</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach tildecomb to r when shaping the text 'r̃'</td>
<td align="left">ha_Latn (Hausa)</td>
</tr>
<tr>
<td align="left">Auxiliary orthography codepoints:</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: ɛ</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: ɵ</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">The following auxiliary characters are missing from the font: Ɵ</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach gravecomb to m when shaping the text 'm̀'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach acutecomb to uni1ECD when shaping the text 'ọ́'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach gravecomb to uni1ECD when shaping the text 'ọ̀'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach acutecomb to uni1EE5 when shaping the text 'ụ́'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach gravecomb to uni1EE5 when shaping the text 'ụ̀'</td>
<td align="left">ig_Latn (Igbo)</td>
</tr>
<tr>
<td align="left">Auxiliary orthography codepoints:</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach uni030C to uni1EB9 when shaping the text 'ẹ̌'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach uni030C to uni1ECD when shaping the text 'ọ̌'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach uni0329 to e when shaping the text 'e̩'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach uni0329 to E when shaping the text 'E̩'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach uni0329 to eacute when shaping the text 'é̩'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach uni0329 to Eacute when shaping the text 'É̩'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach uni0329 to egrave when shaping the text 'è̩'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach uni0329 to Egrave when shaping the text 'È̩'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach uni0329 to ecircumflex when shaping the text 'ê̩'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach uni0329 to Ecircumflex when shaping the text 'Ê̩'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach uni0329 to ecaron when shaping the text 'ě̩'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach uni0329 to Ecaron when shaping the text 'Ě̩'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach uni0329 to o when shaping the text 'o̩'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach uni0329 to O when shaping the text 'O̩'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach uni0329 to oacute when shaping the text 'ó̩'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach uni0329 to Oacute when shaping the text 'Ó̩'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach uni0329 to ograve when shaping the text 'ò̩'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach uni0329 to Ograve when shaping the text 'Ò̩'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach uni0329 to ocircumflex when shaping the text 'ô̩'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach uni0329 to Ocircumflex when shaping the text 'Ô̩'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach uni0329 to uni01D2 when shaping the text 'ǒ̩'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach uni0329 to uni01D1 when shaping the text 'Ǒ̩'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach uni0329 to s when shaping the text 's̩'</td>
<td align="left"></td>
</tr>
<tr>
<td align="left">Shaper didn't attach uni0329 to S when shaping the text 'S̩'</td>
<td align="left">yo_Latn (Yoruba)</td>
</tr>
</tbody>
</table>
 [code: warning-language-shaping]



</div>
</details>

<details>
    <summary>🔥 <b>FAIL</b> Name table entries should not contain line-breaks. <a href="https://fontbakery.readthedocs.io/en/stable/fontbakery/checks/googlefonts.html#googlefonts-name-line-breaks">googlefonts/name/line_breaks</a></summary>
    <div>







* 🔥 **FAIL** <p>Name entry LICENSE_DESCRIPTION on platform WINDOWS contains a line-break.</p>
 [code: line-break]



</div>
</details>

<details>
    <summary>🔥 <b>FAIL</b> Check license file has good copyright string. <a href="https://fontbakery.readthedocs.io/en/stable/fontbakery/checks/googlefonts.html#googlefonts-license-OFL-copyright">googlefonts/license/OFL_copyright</a></summary>
    <div>







* 🔥 **FAIL** <p>First line in license file is:</p>
<p>&quot;copyright (c) 2026 the syy comicusans project authors (<a href="https://github.com/plaenithaan/syy-comicusans">https://github.com/plaenithaan/syy-comicusans</a>)&quot;</p>
<p>which does not match the expected format, similar to:</p>
<p>&quot;Copyright 2022 The Familyname Project Authors (git url)&quot;</p>
 [code: bad-format]



</div>
</details>

<details>
    <summary>🔥 <b>FAIL</b> Check font follows the Google Fonts vertical metric schema <a href="https://fontbakery.readthedocs.io/en/stable/fontbakery/checks/googlefonts.html#googlefonts-vertical-metrics">googlefonts/vertical_metrics</a></summary>
    <div>







* 🔥 **FAIL** <p>The sum of hhea.ascender + abs(hhea.descender) + hhea.lineGap is 1216 when it should be at least 1228</p>
 [code: bad-hhea-range]



</div>
</details>

<details>
    <summary>⚠️ <b>WARN</b> Check mark characters are in GDEF mark glyph class. <a href="https://fontbakery.readthedocs.io/en/stable/fontbakery/checks/opentype.html#opentype-gdef-mark-chars">opentype/gdef_mark_chars</a></summary>
    <div>







* ⚠️ **WARN** <p>The following mark characters could be in the GDEF mark glyph class:
uni0334 (U+0334), uni0335 (U+0335), uni0336 (U+0336), uni0337 (U+0337), uni0338 (U+0338) and uni0358 (U+0358)</p>
 [code: mark-chars]



</div>
</details>

<details>
    <summary>⚠️ <b>WARN</b> Check if each glyph has the recommended amount of contours. <a href="https://fontbakery.readthedocs.io/en/stable/fontbakery/checks/universal.html#contour-count">contour_count</a></summary>
    <div>







* ⚠️ **WARN** <p>This check inspects the glyph outlines and detects the total number of contours in each of them. The expected values are infered from the typical ammounts of contours observed in a large collection of reference font families. The divergences listed below may simply indicate a significantly different design on some of your glyphs. On the other hand, some of these may flag actual bugs in the font such as glyphs mapped to an incorrect codepoint. Please consider reviewing the design and codepoint assignment of these to make sure they are correct.</p>
<p>The following glyphs do not have the recommended number of contours:</p>
<pre><code>- Glyph name: seven	Contours detected: 2	Expected: 1

- Glyph name: at	Contours detected: 1	Expected: 2

- Glyph name: N	Contours detected: 2	Expected: 1

- Glyph name: asciitilde	Contours detected: 2	Expected: 1

- Glyph name: Ntilde	Contours detected: 3	Expected: 2

- Glyph name: oslash	Contours detected: 2	Expected: 3

- Glyph name: aogonek	Contours detected: 3	Expected: 2

- Glyph name: eogonek	Contours detected: 3	Expected: 2

- Glyph name: Lcaron	Contours detected: 3	Expected: 2

- Glyph name: lcaron	Contours detected: 3	Expected: 2

- Glyph name: Nacute	Contours detected: 3	Expected: 2

- Glyph name: uni0145	Contours detected: 3	Expected: 2

- Glyph name: Ncaron	Contours detected: 3	Expected: 2

- Glyph name: napostrophe	Contours detected: 3	Expected: 2

- Glyph name: Eng	Contours detected: 2	Expected: 1

- Glyph name: Uogonek	Contours detected: 2	Expected: 1

- Glyph name: uogonek	Contours detected: 2	Expected: 1

- Glyph name: uhorn	Contours detected: 2	Expected: 1

- Glyph name: uni01EA	Contours detected: 3	Expected: 2

- Glyph name: uni01EB	Contours detected: 3	Expected: 2

- Glyph name: uni01F8	Contours detected: 3	Expected: 2

- Glyph name: oslashacute	Contours detected: 3	Expected: 4

- Glyph name: uni0228	Contours detected: 2	Expected: 1

- Glyph name: uni0229	Contours detected: 3	Expected: 2

- Glyph name: tilde	Contours detected: 2	Expected: 1

- Glyph name: hungarumlaut	Contours detected: 4	Expected: 2

- Glyph name: uni0312	Contours detected: 2	Expected: 1

- Glyph name: uni0313	Contours detected: 2	Expected: 1

- Glyph name: uni031B	Contours detected: 2	Expected: 1

- Glyph name: uni0E43	Contours detected: 2	Expected: 1 or 3

- Glyph name: uni0E4F	Contours detected: 3	Expected: 4

- Glyph name: uni0E53	Contours detected: 3	Expected: 1 or 2

- Glyph name: uni0E55	Contours detected: 2	Expected: 1 or 3

- Glyph name: uni1E44	Contours detected: 3	Expected: 2

- Glyph name: uni1E46	Contours detected: 3	Expected: 2

- Glyph name: uni1E48	Contours detected: 3	Expected: 2

- Glyph name: uni1EE9	Contours detected: 3	Expected: 2

- Glyph name: uni1EEB	Contours detected: 3	Expected: 2

- Glyph name: uni1EED	Contours detected: 3	Expected: 2

- Glyph name: uni1EEF	Contours detected: 3	Expected: 2

- Glyph name: uni1EF1	Contours detected: 3	Expected: 2

- Glyph name: quoteleft	Contours detected: 2	Expected: 1

- Glyph name: quoteright	Contours detected: 2	Expected: 1

- Glyph name: quotesinglbase	Contours detected: 2	Expected: 1

- Glyph name: quotereversed	Contours detected: 2	Expected: 1

- Glyph name: quotedblleft	Contours detected: 4	Expected: 2

- Glyph name: quotedblright	Contours detected: 4	Expected: 2

- Glyph name: quotedblbase	Contours detected: 4	Expected: 2

- Glyph name: uni201F	Contours detected: 4	Expected: 2

- Glyph name: perthousand	Contours detected: 5	Expected: 6 or 7

- Glyph name: uni2105	Contours detected: 3	Expected: 4

- Glyph name: uni2116	Contours detected: 5	Expected: 3 or 4

- Glyph name: uni2120	Contours detected: 1	Expected: 2

- Glyph name: uni21E5	Contours detected: 1	Expected: 2

- Glyph name: uni2243	Contours detected: 3	Expected: 2

- Glyph name: congruent	Contours detected: 4	Expected: 3

- Glyph name: approxequal	Contours detected: 4	Expected: 2

- Glyph name: uni2506	Contours detected: 4	Expected: 3

- Glyph name: uni2507	Contours detected: 4	Expected: 3

- Glyph name: uni256D	Contours detected: 4	Expected: 1

- Glyph name: uni256E	Contours detected: 4	Expected: 1

- Glyph name: uni256F	Contours detected: 3	Expected: 1

- Glyph name: uni2570	Contours detected: 3	Expected: 1

- Glyph name: uni2571	Contours detected: 8	Expected: 1

- Glyph name: uni2572	Contours detected: 8	Expected: 1

- Glyph name: uni2573	Contours detected: 13	Expected: 1

- Glyph name: uni25C9	Contours detected: 9	Expected: 3

- Glyph name: circle	Contours detected: 3	Expected: 2

- Glyph name: uni25CC	Contours detected: 8	Expected: 16 or 12

- Glyph name: uniFFFC	Contours detected: 18	Expected: 22

- Glyph name: Eng	Contours detected: 2	Expected: 1

- Glyph name: Lcaron	Contours detected: 3	Expected: 2

- Glyph name: N	Contours detected: 2	Expected: 1

- Glyph name: Nacute	Contours detected: 3	Expected: 2

- Glyph name: Ncaron	Contours detected: 3	Expected: 2

- Glyph name: Ntilde	Contours detected: 3	Expected: 2

- Glyph name: Uogonek	Contours detected: 2	Expected: 1

- Glyph name: aogonek	Contours detected: 3	Expected: 2

- Glyph name: approxequal	Contours detected: 4	Expected: 2

- Glyph name: asciitilde	Contours detected: 2	Expected: 1

- Glyph name: at	Contours detected: 1	Expected: 2

- Glyph name: circle	Contours detected: 3	Expected: 2

- Glyph name: congruent	Contours detected: 4	Expected: 3

- Glyph name: eogonek	Contours detected: 3	Expected: 2

- Glyph name: hungarumlaut	Contours detected: 4	Expected: 2

- Glyph name: lcaron	Contours detected: 3	Expected: 2

- Glyph name: napostrophe	Contours detected: 3	Expected: 2

- Glyph name: oslash	Contours detected: 2	Expected: 3

- Glyph name: oslashacute	Contours detected: 3	Expected: 4

- Glyph name: perthousand	Contours detected: 5	Expected: 6 or 7

- Glyph name: quotedblbase	Contours detected: 4	Expected: 2

- Glyph name: quotedblleft	Contours detected: 4	Expected: 2

- Glyph name: quotedblright	Contours detected: 4	Expected: 2

- Glyph name: quoteleft	Contours detected: 2	Expected: 1

- Glyph name: quotereversed	Contours detected: 2	Expected: 1

- Glyph name: quoteright	Contours detected: 2	Expected: 1

- Glyph name: quotesinglbase	Contours detected: 2	Expected: 1

- Glyph name: seven	Contours detected: 2	Expected: 1

- Glyph name: tilde	Contours detected: 2	Expected: 1

- Glyph name: uhorn	Contours detected: 2	Expected: 1

- Glyph name: uni0145	Contours detected: 3	Expected: 2

- Glyph name: uni01F8	Contours detected: 3	Expected: 2

- Glyph name: uni0228	Contours detected: 2	Expected: 1

- Glyph name: uni0229	Contours detected: 3	Expected: 2

- Glyph name: uni0312	Contours detected: 2	Expected: 1

- Glyph name: uni0313	Contours detected: 2	Expected: 1

- Glyph name: uni031B	Contours detected: 2	Expected: 1

- Glyph name: uni0E43	Contours detected: 2	Expected: 1 or 3

- Glyph name: uni0E4F	Contours detected: 3	Expected: 4

- Glyph name: uni0E53	Contours detected: 3	Expected: 1 or 2

- Glyph name: uni0E55	Contours detected: 2	Expected: 1 or 3

- Glyph name: uni1E44	Contours detected: 3	Expected: 2

- Glyph name: uni1E46	Contours detected: 3	Expected: 2

- Glyph name: uni1E48	Contours detected: 3	Expected: 2

- Glyph name: uni1EE9	Contours detected: 3	Expected: 2

- Glyph name: uni1EEB	Contours detected: 3	Expected: 2

- Glyph name: uni1EED	Contours detected: 3	Expected: 2

- Glyph name: uni1EEF	Contours detected: 3	Expected: 2

- Glyph name: uni1EF1	Contours detected: 3	Expected: 2

- Glyph name: uni201F	Contours detected: 4	Expected: 2

- Glyph name: uni2105	Contours detected: 3	Expected: 4

- Glyph name: uni2116	Contours detected: 5	Expected: 3 or 4

- Glyph name: uni2120	Contours detected: 1	Expected: 2

- Glyph name: uni21E5	Contours detected: 1	Expected: 2

- Glyph name: uni2243	Contours detected: 3	Expected: 2

- Glyph name: uni2506	Contours detected: 4	Expected: 3

- Glyph name: uni2507	Contours detected: 4	Expected: 3

- Glyph name: uni256D	Contours detected: 4	Expected: 1

- Glyph name: uni256E	Contours detected: 4	Expected: 1

- Glyph name: uni256F	Contours detected: 3	Expected: 1

- Glyph name: uni2570	Contours detected: 3	Expected: 1

- Glyph name: uni2571	Contours detected: 8	Expected: 1

- Glyph name: uni2572	Contours detected: 8	Expected: 1

- Glyph name: uni2573	Contours detected: 13	Expected: 1

- Glyph name: uni25C9	Contours detected: 9	Expected: 3

- Glyph name: uni25CC	Contours detected: 8	Expected: 16 or 12

- Glyph name: uniFFFC	Contours detected: 18	Expected: 22

- Glyph name: uogonek	Contours detected: 2	Expected: 1
</code></pre>
 [code: contour-count]



</div>
</details>

<details>
    <summary>⚠️ <b>WARN</b> Does GPOS table have kerning information? This check skips monospaced fonts as defined by post.isFixedPitch value <a href="https://fontbakery.readthedocs.io/en/stable/fontbakery/checks/universal.html#gpos-kerning-info">gpos_kerning_info</a></summary>
    <div>







* ⚠️ **WARN** <p>GPOS table lacks kerning information.</p>
 [code: lacks-kern-info]



</div>
</details>

<details>
    <summary>⚠️ <b>WARN</b> Check math signs have the same width. <a href="https://fontbakery.readthedocs.io/en/stable/fontbakery/checks/universal.html#math-signs-width">math_signs_width</a></summary>
    <div>







* ⚠️ **WARN** <p>The most common width is 768 among a set of 11 math glyphs.
The following math glyphs have a different width, though:</p>
<p>Width = 512:
equal, plus, minus, divide, plusminus, uni2213, logicalnot</p>
<p>Width = 384:
greaterequal, greater, uni2276, uni2267, uni2277, lessequal, less, uni2266</p>
<p>Width = 640:
multiply</p>
<p>Width = 1024:
perpendicular, angle, uni223D, proportional</p>
<p>Width = 576:
congruent, approxequal, uni2243, equivalence, uni2262, uni2252, notequal</p>
 [code: width-outliers]



</div>
</details>

<details>
    <summary>⚠️ <b>WARN</b> Check there are no overlapping path segments <a href="https://fontbakery.readthedocs.io/en/stable/fontbakery/checks/universal.html#overlapping-path-segments">overlapping_path_segments</a></summary>
    <div>







* ⚠️ **WARN** <p>The following glyphs have overlapping path segments:</p>
<pre><code>* Uogonek (U+0172): L&lt;&lt;384.0,0.0&gt;--&lt;192.0,0.0&gt;&gt; has the same coordinates as a previous segment.

* uni1EAA (U+1EAA): L&lt;&lt;384.0,640.0&gt;--&lt;448.0,640.0&gt;&gt; has the same coordinates as a previous segment.
</code></pre>
 [code: overlapping-path-segments]



</div>
</details>

<details>
    <summary>⚠️ <b>WARN</b> Check font contains no unreachable glyphs <a href="https://fontbakery.readthedocs.io/en/stable/fontbakery/checks/universal.html#unreachable-glyphs">unreachable_glyphs</a></summary>
    <div>







* ⚠️ **WARN** <p>The following glyphs could not be reached by codepoint or substitution rules:</p>
<pre><code>- nonmarkingreturn
</code></pre>
 [code: unreachable-glyphs]



</div>
</details>

<details>
    <summary>⚠️ <b>WARN</b> Validate size, and resolution of article images, and ensure article page has minimum length and includes visual assets. <a href="https://fontbakery.readthedocs.io/en/stable/fontbakery/checks/googlefonts.html#googlefonts-article-images">googlefonts/article/images</a></summary>
    <div>







* ⚠️ **WARN** <p>Family metadata at fonts/ttf does not have an article.</p>
 [code: lacks-article]



</div>
</details>

<details>
    <summary>⚠️ <b>WARN</b> Check for codepoints not covered by METADATA subsets. <a href="https://fontbakery.readthedocs.io/en/stable/fontbakery/checks/googlefonts.html#googlefonts-metadata-unreachable-subsetting">googlefonts/metadata/unreachable_subsetting</a></summary>
    <div>







* ⚠️ **WARN** <p>The following codepoints supported by the font are not covered by
any subsets defined in the font's metadata file, and will never
be served. You can solve this by either manually adding additional
subset declarations to METADATA.pb, or by editing the glyphset
definitions.</p>
<ul>
<li>U+02D8 BREVE: try adding one of: yi, canadian-aboriginal</li>
<li>U+02D9 DOT ABOVE: try adding one of: yi, canadian-aboriginal</li>
<li>U+02DB OGONEK: try adding one of: yi, canadian-aboriginal</li>
<li>U+0302 COMBINING CIRCUMFLEX ACCENT: try adding one of: math, cherokee, tifinagh, coptic</li>
<li>U+0305 COMBINING OVERLINE: try adding one of: gothic, math, elbasan, glagolitic, coptic</li>
<li>U+0306 COMBINING BREVE: try adding one of: old-permic, tifinagh</li>
<li>U+0307 COMBINING DOT ABOVE: try adding one of: old-permic, malayalam, tifinagh, todhri, duployan, math, tai-le, canadian-aboriginal, syriac, hebrew, coptic</li>
<li>U+030A COMBINING RING ABOVE: try adding one of: syriac, duployan</li>
<li>U+030B COMBINING DOUBLE ACUTE ACCENT: try adding one of: cherokee, osage</li>
<li>U+030C COMBINING CARON: try adding one of: cherokee, tai-le</li>
<li>U+030D COMBINING VERTICAL LINE ABOVE: try adding sunuwar</li>
<li>U+030E COMBINING DOUBLE VERTICAL LINE ABOVE: try adding ethiopic</li>
<li>U+030F COMBINING DOUBLE GRAVE ACCENT: not included in any glyphset definition</li>
<li>U+0311 COMBINING INVERTED BREVE: try adding one of: todhri, coptic</li>
<li>U+0312 COMBINING TURNED COMMA ABOVE: try adding math</li>
<li>U+0313 COMBINING COMMA ABOVE: try adding one of: todhri, old-permic</li>
<li>U+0314 COMBINING REVERSED COMMA ABOVE: not included in any glyphset definition</li>
<li>U+0315 COMBINING COMMA ABOVE RIGHT: try adding math</li>
<li>U+031A COMBINING LEFT ANGLE ABOVE: try adding math</li>
<li>U+031B COMBINING HORN: not included in any glyphset definition</li>
<li>U+0324 COMBINING DIAERESIS BELOW: try adding one of: syriac, cherokee, duployan</li>
<li>U+0325 COMBINING RING BELOW: try adding syriac</li>
<li>U+0326 COMBINING COMMA BELOW: try adding math</li>
<li>U+0327 COMBINING CEDILLA: try adding math</li>
<li>U+0328 COMBINING OGONEK: not included in any glyphset definition</li>
<li>U+032A COMBINING BRIDGE BELOW: not included in any glyphset definition</li>
<li>U+032B COMBINING INVERTED DOUBLE ARCH BELOW: not included in any glyphset definition</li>
<li>U+032C COMBINING CARON BELOW: try adding math</li>
<li>U+032D COMBINING CIRCUMFLEX ACCENT BELOW: try adding one of: syriac, sunuwar</li>
<li>U+032E COMBINING BREVE BELOW: try adding syriac</li>
<li>U+032F COMBINING INVERTED BREVE BELOW: try adding math</li>
<li>U+0330 COMBINING TILDE BELOW: try adding one of: math, cherokee, syriac</li>
<li>U+0332 COMBINING LOW LINE: try adding math</li>
<li>U+0334 COMBINING TILDE OVERLAY: not included in any glyphset definition</li>
<li>U+0335 COMBINING SHORT STROKE OVERLAY: not included in any glyphset definition</li>
<li>U+0336 COMBINING LONG STROKE OVERLAY: not included in any glyphset definition</li>
<li>U+0337 COMBINING SHORT SOLIDUS OVERLAY: not included in any glyphset definition</li>
<li>U+0338 COMBINING LONG SOLIDUS OVERLAY: try adding math</li>
<li>U+0358 COMBINING DOT ABOVE RIGHT: try adding osage</li>
<li>U+0E83 : not included in any glyphset definition</li>
<li>U+0E85 : not included in any glyphset definition</li>
<li>U+0EA4 : not included in any glyphset definition</li>
<li>U+0EA6 : not included in any glyphset definition</li>
<li>U+2010 HYPHEN: try adding one of: sundanese, armenian, kaithi, arabic, yi, lisu, kharoshthi, kayah-li, cham, syloti-nagri, sora-sompeng, hebrew, coptic</li>
<li>U+2011 NON-BREAKING HYPHEN: try adding one of: arabic, syloti-nagri, yi</li>
<li>U+2012 FIGURE DASH: not included in any glyphset definition</li>
<li>U+2015 HORIZONTAL BAR: try adding adlam</li>
<li>U+2016 DOUBLE VERTICAL LINE: try adding math</li>
<li>U+201B SINGLE HIGH-REVERSED-9 QUOTATION MARK: try adding adlam</li>
<li>U+201F DOUBLE HIGH-REVERSED-9 QUOTATION MARK: not included in any glyphset definition</li>
<li>U+2021 DOUBLE DAGGER: try adding adlam</li>
<li>U+2025 TWO DOT LEADER: try adding phags-pa</li>
<li>U+2030 PER MILLE SIGN: try adding adlam</li>
<li>U+2034 TRIPLE PRIME: try adding math</li>
<li>U+203B REFERENCE MARK: not included in any glyphset definition</li>
<li>U+203E OVERLINE: not included in any glyphset definition</li>
<li>U+2070 SUPERSCRIPT ZERO: try adding math</li>
<li>U+2071 SUPERSCRIPT LATIN SMALL LETTER I: try adding math</li>
<li>U+2074 SUPERSCRIPT FOUR: try adding math</li>
<li>U+2075 SUPERSCRIPT FIVE: try adding math</li>
<li>U+2076 SUPERSCRIPT SIX: try adding math</li>
<li>U+2077 SUPERSCRIPT SEVEN: try adding math</li>
<li>U+2078 SUPERSCRIPT EIGHT: try adding math</li>
<li>U+2079 SUPERSCRIPT NINE: try adding math</li>
<li>U+207A SUPERSCRIPT PLUS SIGN: try adding math</li>
<li>U+207B SUPERSCRIPT MINUS: try adding math</li>
<li>U+207C SUPERSCRIPT EQUALS SIGN: try adding math</li>
<li>U+207D SUPERSCRIPT LEFT PARENTHESIS: try adding math</li>
<li>U+207E SUPERSCRIPT RIGHT PARENTHESIS: try adding math</li>
<li>U+207F SUPERSCRIPT LATIN SMALL LETTER N: try adding math</li>
<li>U+2080 SUBSCRIPT ZERO: try adding math</li>
<li>U+2081 SUBSCRIPT ONE: try adding math</li>
<li>U+2082 SUBSCRIPT TWO: try adding math</li>
<li>U+2083 SUBSCRIPT THREE: try adding math</li>
<li>U+2084 SUBSCRIPT FOUR: try adding math</li>
<li>U+2085 SUBSCRIPT FIVE: try adding math</li>
<li>U+2086 SUBSCRIPT SIX: try adding math</li>
<li>U+2087 SUBSCRIPT SEVEN: try adding math</li>
<li>U+2088 SUBSCRIPT EIGHT: try adding math</li>
<li>U+2089 SUBSCRIPT NINE: try adding math</li>
<li>U+208A SUBSCRIPT PLUS SIGN: try adding math</li>
<li>U+208B SUBSCRIPT MINUS: try adding math</li>
<li>U+208C SUBSCRIPT EQUALS SIGN: try adding math</li>
<li>U+208D SUBSCRIPT LEFT PARENTHESIS: try adding math</li>
<li>U+208E SUBSCRIPT RIGHT PARENTHESIS: try adding math</li>
<li>U+2103 DEGREE CELSIUS: try adding math</li>
<li>U+2105 CARE OF: try adding math</li>
<li>U+210F PLANCK CONSTANT OVER TWO PI: try adding math</li>
<li>U+2116 NUMERO SIGN: try adding cyrillic</li>
<li>U+2120 SERVICE MARK: try adding math</li>
<li>U+2126 OHM SIGN: try adding math</li>
<li>U+2127 INVERTED OHM SIGN: try adding math</li>
<li>U+212B ANGSTROM SIGN: try adding math</li>
<li>U+212E ESTIMATED SYMBOL: try adding math</li>
<li>U+2135 ALEF SYMBOL: try adding math</li>
<li>U+215B VULGAR FRACTION ONE EIGHTH: try adding symbols</li>
<li>U+215C VULGAR FRACTION THREE EIGHTHS: try adding symbols</li>
<li>U+215D VULGAR FRACTION FIVE EIGHTHS: try adding symbols</li>
<li>U+215E VULGAR FRACTION SEVEN EIGHTHS: try adding symbols</li>
<li>U+215F FRACTION NUMERATOR ONE: try adding symbols</li>
<li>U+2190 LEFTWARDS ARROW: try adding one of: math, symbols</li>
<li>U+2192 RIGHTWARDS ARROW: try adding one of: math, symbols</li>
<li>U+2194 LEFT RIGHT ARROW: try adding one of: math, symbols</li>
<li>U+2195 UP DOWN ARROW: try adding one of: math, symbols</li>
<li>U+2196 NORTH WEST ARROW: try adding one of: math, symbols</li>
<li>U+2197 NORTH EAST ARROW: try adding one of: math, symbols</li>
<li>U+2198 SOUTH EAST ARROW: try adding one of: math, symbols</li>
<li>U+2199 SOUTH WEST ARROW: try adding one of: math, symbols</li>
<li>U+21A9 LEFTWARDS ARROW WITH HOOK: try adding math</li>
<li>U+21AA RIGHTWARDS ARROW WITH HOOK: try adding math</li>
<li>U+21B5 DOWNWARDS ARROW WITH CORNER LEFTWARDS: try adding math</li>
<li>U+21C4 RIGHTWARDS ARROW OVER LEFTWARDS ARROW: try adding math</li>
<li>U+21D0 LEFTWARDS DOUBLE ARROW: try adding math</li>
<li>U+21D1 UPWARDS DOUBLE ARROW: try adding math</li>
<li>U+21D2 RIGHTWARDS DOUBLE ARROW: try adding math</li>
<li>U+21D3 DOWNWARDS DOUBLE ARROW: try adding math</li>
<li>U+21D4 LEFT RIGHT DOUBLE ARROW: try adding math</li>
<li>U+21D5 UP DOWN DOUBLE ARROW: try adding math</li>
<li>U+21D6 NORTH WEST DOUBLE ARROW: try adding math</li>
<li>U+21D7 NORTH EAST DOUBLE ARROW: try adding math</li>
<li>U+21D8 SOUTH EAST DOUBLE ARROW: try adding math</li>
<li>U+21D9 SOUTH WEST DOUBLE ARROW: try adding math</li>
<li>U+21E5 RIGHTWARDS ARROW TO BAR: try adding math</li>
<li>U+21E6 LEFTWARDS WHITE ARROW: try adding symbols</li>
<li>U+21E7 UPWARDS WHITE ARROW: try adding symbols</li>
<li>U+21E8 RIGHTWARDS WHITE ARROW: try adding symbols</li>
<li>U+21E9 DOWNWARDS WHITE ARROW: try adding symbols</li>
<li>U+21EA UPWARDS WHITE ARROW FROM BAR: try adding symbols</li>
<li>U+21EB UPWARDS WHITE ARROW ON PEDESTAL: try adding symbols</li>
<li>U+21EC UPWARDS WHITE ARROW ON PEDESTAL WITH HORIZONTAL BAR: try adding symbols</li>
<li>U+21ED UPWARDS WHITE ARROW ON PEDESTAL WITH VERTICAL BAR: try adding symbols</li>
<li>U+21EE UPWARDS WHITE DOUBLE ARROW: try adding symbols</li>
<li>U+21EF UPWARDS WHITE DOUBLE ARROW ON PEDESTAL: try adding symbols</li>
<li>U+21F0 RIGHTWARDS WHITE ARROW FROM WALL: try adding symbols</li>
<li>U+21F1 NORTH WEST ARROW TO CORNER: try adding math</li>
<li>U+21F2 SOUTH EAST ARROW TO CORNER: try adding math</li>
<li>U+21F3 UP DOWN WHITE ARROW: try adding symbols</li>
<li>U+2200 FOR ALL: try adding math</li>
<li>U+2202 PARTIAL DIFFERENTIAL: try adding math</li>
<li>U+2203 THERE EXISTS: try adding math</li>
<li>U+2205 EMPTY SET: try adding math</li>
<li>U+2206 INCREMENT: try adding math</li>
<li>U+2207 NABLA: try adding math</li>
<li>U+2208 ELEMENT OF: try adding math</li>
<li>U+2209 NOT AN ELEMENT OF: try adding math</li>
<li>U+220B CONTAINS AS MEMBER: try adding math</li>
<li>U+220F N-ARY PRODUCT: try adding math</li>
<li>U+2211 N-ARY SUMMATION: try adding math</li>
<li>U+2213 MINUS-OR-PLUS SIGN: try adding math</li>
<li>U+2219 BULLET OPERATOR: try adding one of: math, tai-tham, symbols, yi</li>
<li>U+221A SQUARE ROOT: try adding math</li>
<li>U+221D PROPORTIONAL TO: try adding math</li>
<li>U+221E INFINITY: try adding math</li>
<li>U+2220 ANGLE: try adding math</li>
<li>U+2225 PARALLEL TO: try adding math</li>
<li>U+2226 NOT PARALLEL TO: try adding math</li>
<li>U+2227 LOGICAL AND: try adding math</li>
<li>U+2228 LOGICAL OR: try adding math</li>
<li>U+2229 INTERSECTION: try adding math</li>
<li>U+222A UNION: try adding math</li>
<li>U+222B INTEGRAL: try adding math</li>
<li>U+222C DOUBLE INTEGRAL: try adding math</li>
<li>U+2234 THEREFORE: try adding math</li>
<li>U+2235 BECAUSE: try adding math</li>
<li>U+223D REVERSED TILDE: try adding math</li>
<li>U+2243 ASYMPTOTICALLY EQUAL TO: try adding math</li>
<li>U+2245 APPROXIMATELY EQUAL TO: try adding math</li>
<li>U+2248 ALMOST EQUAL TO: try adding math</li>
<li>U+2252 APPROXIMATELY EQUAL TO OR THE IMAGE OF: try adding math</li>
<li>U+2260 NOT EQUAL TO: try adding math</li>
<li>U+2261 IDENTICAL TO: try adding math</li>
<li>U+2262 NOT IDENTICAL TO: try adding math</li>
<li>U+2264 LESS-THAN OR EQUAL TO: try adding math</li>
<li>U+2265 GREATER-THAN OR EQUAL TO: try adding math</li>
<li>U+2266 LESS-THAN OVER EQUAL TO: try adding math</li>
<li>U+2267 GREATER-THAN OVER EQUAL TO: try adding math</li>
<li>U+226A MUCH LESS-THAN: try adding math</li>
<li>U+226B MUCH GREATER-THAN: try adding math</li>
<li>U+2276 LESS-THAN OR GREATER-THAN: try adding math</li>
<li>U+2277 GREATER-THAN OR LESS-THAN: try adding math</li>
<li>U+2282 SUBSET OF: try adding math</li>
<li>U+2283 SUPERSET OF: try adding math</li>
<li>U+2284 NOT A SUBSET OF: try adding math</li>
<li>U+2285 NOT A SUPERSET OF: try adding math</li>
<li>U+2286 SUBSET OF OR EQUAL TO: try adding math</li>
<li>U+2287 SUPERSET OF OR EQUAL TO: try adding math</li>
<li>U+228A SUBSET OF WITH NOT EQUAL TO: try adding math</li>
<li>U+228B SUPERSET OF WITH NOT EQUAL TO: try adding math</li>
<li>U+2295 CIRCLED PLUS: try adding math</li>
<li>U+2296 CIRCLED MINUS: try adding math</li>
<li>U+2297 CIRCLED TIMES: try adding math</li>
<li>U+22A5 UP TACK: try adding math</li>
<li>U+2305 PROJECTIVE: try adding symbols</li>
<li>U+2306 PERSPECTIVE: try adding symbols</li>
<li>U+2312 ARC: try adding symbols</li>
<li>U+2318 PLACE OF INTEREST SIGN: try adding symbols</li>
<li>U+2325 OPTION KEY: try adding symbols</li>
<li>U+232B ERASE TO THE LEFT: try adding symbols</li>
<li>U+2387 ALTERNATIVE KEY SYMBOL: try adding symbols</li>
<li>U+23CE RETURN SYMBOL: try adding symbols</li>
<li>U+25A0 BLACK SQUARE: try adding symbols</li>
<li>U+25A1 WHITE SQUARE: try adding symbols</li>
<li>U+25B2 BLACK UP-POINTING TRIANGLE: try adding symbols</li>
<li>U+25B3 WHITE UP-POINTING TRIANGLE: try adding one of: math, symbols</li>
<li>U+25B6 BLACK RIGHT-POINTING TRIANGLE: try adding symbols</li>
<li>U+25B7 WHITE RIGHT-POINTING TRIANGLE: try adding one of: math, symbols</li>
<li>U+25BC BLACK DOWN-POINTING TRIANGLE: try adding symbols</li>
<li>U+25BD WHITE DOWN-POINTING TRIANGLE: try adding one of: math, symbols</li>
<li>U+25C0 BLACK LEFT-POINTING TRIANGLE: try adding symbols</li>
<li>U+25C1 WHITE LEFT-POINTING TRIANGLE: try adding one of: math, symbols</li>
<li>U+25C6 BLACK DIAMOND: try adding symbols</li>
<li>U+25C7 WHITE DIAMOND: try adding symbols</li>
<li>U+25C9 FISHEYE: try adding symbols</li>
<li>U+25CA LOZENGE: try adding one of: math, symbols</li>
<li>U+25CB WHITE CIRCLE: try adding symbols</li>
<li>U+25CE BULLSEYE: try adding symbols</li>
<li>U+25CF BLACK CIRCLE: try adding symbols</li>
<li>U+25E1 LOWER HALF CIRCLE: try adding symbols</li>
<li>U+25E6 WHITE BULLET: try adding symbols</li>
<li>U+25EF LARGE CIRCLE: try adding symbols</li>
<li>U+2605 BLACK STAR: try adding symbols</li>
<li>U+2606 WHITE STAR: try adding symbols</li>
<li>U+2640 FEMALE SIGN: try adding symbols</li>
<li>U+2642 MALE SIGN: try adding symbols</li>
<li>U+2661 WHITE HEART SUIT: try adding symbols</li>
<li>U+2665 BLACK HEART SUIT: try adding symbols</li>
<li>U+2669 QUARTER NOTE: try adding one of: music, symbols</li>
<li>U+266A EIGHTH NOTE: try adding one of: music, symbols</li>
<li>U+266B BEAMED EIGHTH NOTES: try adding one of: music, symbols</li>
<li>U+266C BEAMED SIXTEENTH NOTES: try adding one of: music, symbols</li>
<li>U+266D MUSIC FLAT SIGN: try adding one of: math, music, symbols</li>
<li>U+266E MUSIC NATURAL SIGN: try adding one of: math, music, symbols</li>
<li>U+266F MUSIC SHARP SIGN: try adding one of: math, music, symbols</li>
<li>U+26A0 WARNING SIGN: try adding symbols</li>
<li>U+2726 BLACK FOUR POINTED STAR: try adding symbols</li>
<li>U+2727 WHITE FOUR POINTED STAR: try adding symbols</li>
<li>U+2764 HEAVY BLACK HEART: try adding symbols</li>
<li>U+2765 ROTATED HEAVY BLACK HEART BULLET: try adding symbols</li>
<li>U+E133 : not included in any glyphset definition</li>
<li>U+E134 : not included in any glyphset definition</li>
<li>U+E139 : not included in any glyphset definition</li>
<li>U+E140 : not included in any glyphset definition</li>
<li>U+F001 : not included in any glyphset definition</li>
<li>U+F002 : not included in any glyphset definition</li>
<li>U+F003 : not included in any glyphset definition</li>
<li>U+F700 : not included in any glyphset definition</li>
<li>U+F701 : not included in any glyphset definition</li>
<li>U+F702 : not included in any glyphset definition</li>
<li>U+F703 : not included in any glyphset definition</li>
<li>U+F704 : not included in any glyphset definition</li>
<li>U+F705 : not included in any glyphset definition</li>
<li>U+F706 : not included in any glyphset definition</li>
<li>U+F707 : not included in any glyphset definition</li>
<li>U+F708 : not included in any glyphset definition</li>
<li>U+F709 : not included in any glyphset definition</li>
<li>U+F70A : not included in any glyphset definition</li>
<li>U+F70B : not included in any glyphset definition</li>
<li>U+F70C : not included in any glyphset definition</li>
<li>U+F70D : not included in any glyphset definition</li>
<li>U+F70E : not included in any glyphset definition</li>
<li>U+F70F : not included in any glyphset definition</li>
<li>U+F710 : not included in any glyphset definition</li>
<li>U+F711 : not included in any glyphset definition</li>
<li>U+F712 : not included in any glyphset definition</li>
<li>U+F713 : not included in any glyphset definition</li>
<li>U+F714 : not included in any glyphset definition</li>
<li>U+F715 : not included in any glyphset definition</li>
<li>U+F716 : not included in any glyphset definition</li>
<li>U+F717 : not included in any glyphset definition</li>
<li>U+F718 : not included in any glyphset definition</li>
<li>U+F719 : not included in any glyphset definition</li>
<li>U+F71A : not included in any glyphset definition</li>
<li>U+F71E : not included in any glyphset definition</li>
<li>U+F71F : not included in any glyphset definition</li>
<li>U+F720 : not included in any glyphset definition</li>
<li>U+F880 : not included in any glyphset definition</li>
<li>U+F881 : not included in any glyphset definition</li>
<li>U+F882 : not included in any glyphset definition</li>
<li>U+FB00 LATIN SMALL LIGATURE FF: not included in any glyphset definition</li>
<li>U+FB01 LATIN SMALL LIGATURE FI: not included in any glyphset definition</li>
<li>U+FB02 LATIN SMALL LIGATURE FL: not included in any glyphset definition</li>
<li>U+FB03 LATIN SMALL LIGATURE FFI: not included in any glyphset definition</li>
<li>U+FB04 LATIN SMALL LIGATURE FFL: not included in any glyphset definition</li>
<li>U+FFFC OBJECT REPLACEMENT CHARACTER: not included in any glyphset definition</li>
<li>U+1F494 BROKEN HEART: not included in any glyphset definition</li>
<li>U+1FBB0 ARROWHEAD-SHAPED POINTER: try adding symbols</li>
<li>U+1FBB2 LEFT HALF RUNNING MAN: try adding symbols</li>
<li>U+1FBB3 RIGHT HALF RUNNING MAN: try adding symbols</li>
</ul>
<p>Or you can add the above codepoints to one of the subsets supported by the font: <code>lao</code>, <code>latin</code>, <code>latin-ext</code>, <code>symbols2</code>, <code>thai</code>, <code>vietnamese</code></p>
 [code: unreachable-subsetting]



</div>
</details>

<details>
    <summary>⚠️ <b>WARN</b> Check copyright namerecords match license file. <a href="https://fontbakery.readthedocs.io/en/stable/fontbakery/checks/googlefonts.html#googlefonts-name-license">googlefonts/name/license</a></summary>
    <div>







* ⚠️ **WARN** <p>Please consider using HTTPS URLs at name table entry [plat=3, enc=1, name=13]</p>
 [code: http-in-description]



* ⚠️ **WARN** <p>Please consider updating the url from '<a href="https://scripts.sil.org/OFL">https://scripts.sil.org/OFL</a>' to '<a href="https://openfontlicense.org">https://openfontlicense.org</a>'.</p>
 [code: old-url]



</div>
</details>

<details>
    <summary>⚠️ <b>WARN</b> License URL matches License text on name table? <a href="https://fontbakery.readthedocs.io/en/stable/fontbakery/checks/googlefonts.html#googlefonts-name-license-url">googlefonts/name/license_url</a></summary>
    <div>









* ⚠️ **WARN** <p>Please consider using HTTPS URLs at name table entry [plat=3, enc=1, name=13]</p>
 [code: http-in-description]



* ⚠️ **WARN** <p>Please consider using HTTPS URLs at name table entry [plat=3, enc=1, name=13]</p>
 [code: http-in-description]



* ⚠️ **WARN** <p>Please consider using HTTPS URLs at name table entry [plat=3, enc=1, name=13]</p>
 [code: http-in-description]



</div>
</details>

<details>
    <summary>⚠️ <b>WARN</b> Ensure soft_dotted characters lose their dot when combined with marks that replace the dot. <a href="https://fontbakery.readthedocs.io/en/stable/fontbakery/checks/universal.html#soft-dotted">soft_dotted</a></summary>
    <div>







* ⚠️ **WARN** <p>The dot of soft dotted characters used in orthographies <em>must</em> disappear in the following strings: i̊ i̋ i̍ i̓ j̀ j́ j̃ j̄ j̈ j̑ į̀ į́ į̂ į̃ į̄ į̌ ɨ̀ ɨ́ ɨ̂ ɨ̃ ɨ̄ ɨ̈ ɨ̋ ɨ̌ ɨ̏ ɨ̧̀ ɨ̧́ ɨ̧̂ ɨ̧̌ ɨ̱̀ ɨ̱́ ɨ̱̈ ḭ̀ ḭ́ ḭ̄ ị̀ ị́ ị̂ ị̃ ị̄</p>
<p>The dot of soft dotted characters <em>should</em> disappear in other cases, for example: i̅ i̇ i̎ i̒ i̔ i̛̅ i̛̇ i̛̊ i̛̋ i̛̍ i̛̎ i̛̒ i̛̓ i̛̔ i̤̅ i̤̇ i̤̊ i̤̋ i̤̍ i̤̎</p>
 [code: soft-dotted]



</div>
</details>

<details>
    <summary>⚠️ <b>WARN</b> Ensure fonts have ScriptLangTags declared on the 'meta' table. <a href="https://fontbakery.readthedocs.io/en/stable/fontbakery/checks/googlefonts.html#googlefonts-meta-script-lang-tags">googlefonts/meta/script_lang_tags</a></summary>
    <div>







* ⚠️ **WARN** <p>This font file does not have a 'meta' table.</p>
 [code: lacks-meta-table]



</div>
</details>
</div>
</details>




### Summary

| 💥 ERROR | ☠ FATAL | 🔥 FAIL | ⚠️ WARN | ⏩ SKIP | ℹ️ INFO | ✅ PASS | 🔎 DEBUG | 
| ---|---|---|---|---|---|---|---|
| 0 | 0 | 7 | 12 | 106 | 6 | 105 | 0 | 
| 0% | 0% | 3% | 5% | 45% | 3% | 44% | 0% | 



**Note:** The following loglevels were omitted in this report:


* SKIP
* INFO
* PASS
* DEBUG
