"""Collect bounded review leads without running a project's build or tests."""
import json
from pathlib import Path
import re
import subprocess
import sys

CHECKS = {
    "unfinished": r"\b(?:TODO|FIXME|NotImplementedError|unimplemented!)\b",
    "suppression": r"@ts-(?:ignore|nocheck)|eslint-disable|#\s*(?:noqa|type:\s*ignore)",
    "skipped test": r"\b(?:it|describe|test)\.(?:skip|only)\s*\(|pytest\.mark\.skip",
    "empty handler": r"(?:catch\s*(?:\([^)]*\))?|on\w+\s*=\s*\{?\s*\([^)]*\)\s*=>)\s*\{\s*\}",
    "mock boundary": r"\b(?:mockData|fakeResponse|mockSuccess|dummyData)\b",
}
RULES = [(k, re.compile(v)) for k,v in CHECKS.items()]
EXT = {'.py','.ts','.tsx','.js','.jsx','.mjs','.vue','.svelte','.rs','.go','.java','.kt','.swift','.c','.cpp','.cs','.rb','.php'}


def git(*args):
    return subprocess.check_output(
        ['git','-c','core.fsmonitor=false','-c','core.hooksPath=/dev/null',*args],
        stderr=subprocess.PIPE, timeout=25)


def scan():
    root = Path(git('rev-parse','--show-toplevel').decode().rstrip('\n'))
    def paths(*options):
        return set(x.decode(errors='replace') for x in git('-C',str(root),*options).split(b'\0') if x)
    try:
        git('rev-parse','--verify','HEAD')
        has_head = True
    except subprocess.CalledProcessError:
        has_head = False
    if has_head:
        tracked = paths('diff','--no-ext-diff','--no-textconv','--no-renames','--name-only','-z','HEAD','--')
    else:
        tracked = paths('ls-files','-z')
    new = paths('ls-files','--others','--exclude-standard','-z')
    changed = sorted(tracked | new)
    hits, skipped = [], []
    for name in changed[:80]:
        path = root / name
        if path.suffix.lower() not in EXT or path.is_symlink() or not path.is_file():
            skipped.append(name)
            continue
        if root not in path.resolve().parents or path.stat().st_size>512000:
            skipped.append(name)
            continue
        touched = None
        if name in tracked and has_head:
            patch = git('-C',str(root),'--literal-pathspecs','diff','--no-ext-diff','--no-textconv','--no-renames','-U0','HEAD','--',name)
            touched = set()
            for start,count in re.findall(rb'^@@ -[0-9,]+ \+(\d+)(?:,(\d+))? @@',patch,re.M):
                touched.update(range(int(start),int(start)+int(count or 1)))
        for line,text in enumerate(path.read_text(errors='replace').splitlines(),1):
            if touched is not None and line not in touched:
                continue
            for label,regex in RULES:
                if regex.search(text):
                    hits.append([name,line,label])
    return dict(changed=len(changed),paths=changed[:20],examined=min(len(changed),80)-len(skipped),
                review=hits[:16],more_hits=max(0,len(hits)-16),skipped=skipped[:8],
                note='Heuristics on changed lines only. No tests executed.')


if __name__=='__main__':
    try:
        print(json.dumps(scan(),ensure_ascii=False))
    except (OSError,subprocess.SubprocessError) as e:
        sys.exit(f'Git review unavailable: {e}')
