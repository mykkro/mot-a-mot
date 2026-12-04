# Mot à mot

A quick word lookup for reading novels in **French**, **Spanish** or **Italian**, with translations into **English and Czech** (built while reading *Harry Potter* in French).

- Switch between Français, Español and Italiano at the top (or open `#fr` / `#es` / `#it` directly).
- Type a word, or paste a whole sentence to gloss every word.
- Inflected forms are traced back to the dictionary form:
  - French: *était* → être, *aperçurent* → apercevoir, *s'envola* → s'envoler, *vieilles* → vieux
  - Spanish: *estaba* → estar, *dijeron* → decir, *pidió* → pedir, *llegué* → llegar, *mirándola* → mirar, *felices* → feliz
  - Italian: *fece* → fare, *rimase* → rimanere, *guardandolo* → guardare, *dell'acqua* → acqua, *uomini* → uomo
- Accent-insensitive; searching an English or Czech word finds the source-language entry.
- French: about 10,000 entries, including Harry Potter vocabulary with official French and Czech names, and common expressions.
- Spanish: about 8,350 entries, including common expressions.
- Italian: about 8,350 entries, including Harry Potter vocabulary with the Italian and Czech names, and common expressions.

## Files

- `index.html`: the whole app (no build step, no dependencies)
- `dict.json`, `dict-es.json`, `dict-it.json`: the dictionaries, generated from the word lists
- `data/*.txt` (French), `data_es/*.txt` (Spanish), `data_it/*.txt` (Italian): source word lists, one entry per line: `word|pos|english|czech`
- `build.py`: merges the word lists into the JSON files (`python3 build.py`)

POS codes: `m`, `f`, `mf`, `mpl`, `fpl` (nouns), `v`, `adj`, `adv`, `prep`, `conj`, `pron`, `det`, `num`, `int`, `phr` (phrase), `hp` (Harry Potter term).

## GitHub Pages

Settings → Pages → Deploy from branch → `main` / root. The app loads its dictionaries with relative fetches, so it works from any path.

## Note

The glosses were written for this app and cover the most common meanings, not every sense.
