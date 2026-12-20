# EcoPark Canarias — www.ecoparkcanarias.com

*A subtropical fruit finca in the sun of the Canary Islands.* A project of Tsolepou International SLU (www.tsolepou.com).
First site: Granadilla de Abona, south Tenerife.

Static website, **English first** (Spanish and French to follow), hosted on Netlify (publish folder: `site`).

## Structure
- `src/content/en.py`: all page text (add `es.py` and `fr.py` with the same structure, then add them to `LANGS` in `build.py`)
- `src/build.py`: builds every page into `site/`; run `python3 src/build.py` after any change (needs `pip install cairosvg pillow` for the logo PNGs)
- `src/site.css`, `src/site.js`, `src/art.py`: design, behaviour, illustrated artwork, logo and icons
- `IMAGES.md`: photo slots and their file names

## Pages
Home · The Finca · Learning & Training · About · Contact · Legal notice · Privacy

## Forms (Netlify Forms)
`contact`, `newsletter`. Submissions appear in Netlify → Forms; set up email notifications there.

## Logo
The round emblem (volcano, Atlantic and orchard terraces in a sun-gold ring) is drawn by `src/art.py` (`logo_emblem_svg`) and written to `site/assets/logo-emblem.svg` / `.png`.
