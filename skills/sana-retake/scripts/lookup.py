"""Read up to three relevant techniques. Offline, no third-party code."""
import argparse
import json
import os
from pathlib import Path
import re

BASE = Path(__file__).resolve().parents[1]
DIR = BASE / "techniques"


def words(s):
    return set(re.findall(r"[a-zа-яәғқңөұүһіё0-9]+", s.casefold()))


def cards():
    for path in sorted(DIR.glob("*.md")):
        for entry in path.read_text(encoding="utf8").split("\n## ")[1:]:
            title, tags, body = entry.strip().split("\n\n", 2)
            yield path.stem, title, tags.strip("_"), body


def lookup(query, area=None, limit=2):
    terms = words(query)
    result = []
    for group, title, tags, body in cards():
        if area and area != group:
            continue
        keys = words(tags)
        label = words(title)
        score = sum(5 if t in keys else 4 if t in label else
                    3 if any(len(k) >= 3 and t.startswith(k) for k in keys) else 0
                    for t in terms)
        if terms == label:
            score += 20
        if score:
            result.append((score, group, title, body))
    return sorted(result, key=lambda x: -x[0])[:limit]


def external(query, limit):
    root = Path(os.environ.get('SANA_RETAKE_LIBRARY') or os.environ.get('QADAM_LIBRARY') or BASE.parent/'Library').resolve()
    if not (root/'index.json').is_file():
        raise SystemExit('Optional local index not present')
    rows = json.loads((root/'index.json').read_text(encoding='utf8'))
    terms = words(query)
    found = {}
    for name, rel, tags in rows:
        path = (root/rel).resolve()
        score = len(terms & words(name+' '+tags))
        if score and root in path.parents and path.is_file():
            found.setdefault(name, (score, str(path)))
    for name, (_, path) in sorted(found.items(), key=lambda x:-x[1][0])[:limit]:
        print(name, path, sep='\t')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('query', nargs='+')
    parser.add_argument('--area', choices=sorted(p.stem for p in DIR.glob('*.md')))
    parser.add_argument('--limit', type=int, choices=[1,2,3], default=2)
    parser.add_argument('--external', action='store_true')
    args = parser.parse_args()
    query = ' '.join(args.query)
    if args.external:
        external(query, args.limit)
    else:
        results = lookup(query, args.area, args.limit)
        if not results:
            print('No close match. Use the nearest guide or a shorter topic.')
        for _, group, title, text in results:
            print(f'[{group}] {title}\n{text}')
