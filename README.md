# Mot à mot

A quick French → English / Czech word lookup, made for reading French novels (built while reading *Harry Potter* in French).

- Type a word, or paste a whole sentence to gloss every word.
- Conjugated verbs, plurals and feminine forms are traced back to the dictionary form (*était* → être, *aperçurent* → apercevoir, *s'envola* → s'envoler).
- Accent-insensitive; searching an English or Czech word finds the French entry.
- About 10,000 entries, including Harry Potter vocabulary with official French and Czech names, and common expressions.

## Files

- `index.html`: the whole app (no build step, no dependencies)
- `dict.json`: the dictionary, generated from `data/`
- `data/*.txt`: source word lists, one entry per line: `french|pos|english|czech`
- `build.py`: merges `data/*.txt` into `dict.json` (`python3 build.py`)

POS codes: `m`, `f`, `mf`, `mpl`, `fpl` (nouns), `v`, `adj`, `adv`, `prep`, `conj`, `pron`, `det`, `num`, `int`, `phr` (phrase), `hp` (Harry Potter term).

## GitHub Pages

Settings → Pages → Deploy from branch → `main` / root. The app loads `dict.json` with a relative fetch, so it works from any path.

## Note

The glosses were written for this app and cover the most common meanings, not every sense.
