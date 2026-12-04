# Mot à mot

A quick word lookup for reading novels in **French** or **Spanish**, with translations into **English and Czech** (built while reading *Harry Potter* in French).

- Switch between Français and Español at the top (or open `#fr` / `#es` directly).
- Type a word, or paste a whole sentence to gloss every word.
- Inflected forms are traced back to the dictionary form:
  - French: *était* → être, *aperçurent* → apercevoir, *s'envola* → s'envoler, *vieilles* → vieux
  - Spanish: *estaba* → estar, *dijeron* → decir, *pidió* → pedir, *llegué* → llegar, *mirándola* → mirar, *felices* → feliz
- Accent-insensitive; searching an English or Czech word finds the source-language entry.
- French: about 10,000 entries, including Harry Potter vocabulary with official French and Czech names, and common expressions.
- Spanish: about 7,400 entries, including common expressions.

## Files

- `index.html`: the whole app (no build step, no dependencies)
- `dict.json`, `dict-es.json`: the dictionaries, generated from the word lists
- `data/*.txt` (French), `data_es/*.txt` (Spanish): source word lists, one entry per line: `word|pos|english|czech`
- `build.py`: merges the word lists into the JSON files (`python3 build.py`)

POS codes: `m`, `f`, `mf`, `mpl`, `fpl` (nouns), `v`, `adj`, `adv`, `prep`, `conj`, `pron`, `det`, `num`, `int`, `phr` (phrase), `hp` (Harry Potter term).

## GitHub Pages

Settings → Pages → Deploy from branch → `main` / root. The app loads its dictionaries with relative fetches, so it works from any path.

## Note

The glosses were written for this app and cover the most common meanings, not every sense.
