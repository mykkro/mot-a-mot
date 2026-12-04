"""Merge the word lists into the dictionaries the app loads.

data/*.txt     -> dict.json     (French)
data_es/*.txt  -> dict-es.json  (Spanish)

Each line: word|pos|english|czech
"""
import glob, json, collections, os

HERE = os.path.dirname(os.path.abspath(__file__))


def build(src, out):
    entries, seen, bad = [], set(), []
    for path in sorted(glob.glob(os.path.join(HERE, src, '*.txt'))):
        for n, line in enumerate(open(path, encoding='utf-8'), 1):
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            parts = line.split('|')
            if len(parts) != 4 or not all(p.strip() for p in parts):
                bad.append(f'{path}:{n}: {line}')
                continue
            word, pos, en, cs = (p.strip() for p in parts)
            key = (word.lower(), pos)
            if key in seen:
                continue
            seen.add(key)
            entries.append([word, pos, en, cs])
    with open(os.path.join(HERE, out), 'w', encoding='utf-8') as f:
        f.write('[\n' + ',\n'.join(json.dumps(e, ensure_ascii=False) for e in entries) + '\n]\n')
    print(f'{out}: {len(entries)} entries, {len({e[0].lower() for e in entries})} headwords')
    print('  by pos:', dict(collections.Counter(e[1] for e in entries).most_common()))
    for b in bad[:30]:
        print('  BAD', b)


build('data', 'dict.json')
build('data_es', 'dict-es.json')
build('data_it', 'dict-it.json')
