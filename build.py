import glob, json, sys, collections

entries, seen, bad = [], set(), []
for path in sorted(glob.glob('data/*.txt')):
    for n, line in enumerate(open(path, encoding='utf-8'), 1):
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        parts = line.split('|')
        if len(parts) != 4 or not all(p.strip() for p in parts):
            bad.append(f'{path}:{n}: {line}')
            continue
        fr, pos, en, cs = (p.strip() for p in parts)
        key = (fr.lower(), pos)
        if key in seen:
            continue
        seen.add(key)
        entries.append([fr, pos, en, cs])

with open('dict.json', 'w', encoding='utf-8') as f:
    f.write('[\n' + ',\n'.join(json.dumps(e, ensure_ascii=False) for e in entries) + '\n]\n')

heads = {e[0].lower() for e in entries}
print('entries:', len(entries), 'distinct headwords:', len(heads))
print('by pos:', collections.Counter(e[1] for e in entries).most_common())
if bad:
    print('BAD LINES:', len(bad)); print('\n'.join(bad[:30]))
