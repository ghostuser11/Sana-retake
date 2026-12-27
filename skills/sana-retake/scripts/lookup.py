"""Look up technique notes. No downloads, plugin loading or evaluation."""
import json
import os
import re
import sys
from pathlib import Path


def lookup(root, query):
    root = root.resolve()
    words = set(re.findall(r'[\w]+',query.casefold()))
    items = json.loads((root/'index.json').read_text(encoding='utf-8'))
    matches = {}
    for name, rel, tags in items:
        tokens = set(re.findall(r'[\w]+',name.casefold()))
        stems = tags.casefold().split()
        score = 50 * (name.casefold()==query.casefold()) + sum(
            4 if w in tokens else 3 if w in stems else
            2 if any(len(t)>=3 and w.startswith(t) for t in stems) else 0
            for w in words)
        if score and name not in matches:
            path = (root/rel).resolve()
            if root in path.parents and path.is_file():
                matches[name]=(score, str(path))
    return sorted(matches.items(),key=lambda row:-row[1][0])[:4]


if __name__=='__main__':
    here = Path(__file__).resolve().parents[1]
    root = Path(os.environ.get('SANA_RETAKE_LIBRARY') or os.environ.get('QADAM_LIBRARY') or here.parent/'Library')
    if len(sys.argv)<2:
        sys.exit('Expected a topic')
    if not (root/'index.json').is_file():
        sys.exit('Optional library absent. Use the built-in guides.')
    for name, (_,path) in lookup(root, ' '.join(sys.argv[1:])):
        print(name, path, sep='\t')
