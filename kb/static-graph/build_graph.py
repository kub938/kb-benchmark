#!/usr/bin/env python3
"""정적 의존 그래프 만들기 (LLM 사용 안 함)
사용법: python3 build_graph.py <코드 폴더> <출력 graph.json>
Java(import, 같은 패키지 참조), TypeScript(상대 경로 import), Python(import) 를 읽어 'A가 B를 사용' 관계를 만든다.
테스트, 목, 생성 코드는 뺀다."""
import json, os, re, sys
from collections import defaultdict
root = os.path.abspath(sys.argv[1]) + '/'
SKIP = {'node_modules', 'generated', 'playwright', 'test', 'tests', 'e2e', 'mocks', '.git', 'target', 'dist', 'build'}
files = []
for d, ds, fs in os.walk(root):
    ds[:] = [x for x in ds if x not in SKIP]
    files += [os.path.join(d, f)[len(root):] for f in fs
              if re.search(r'\.(java|tsx?|py)$', f) and not re.search(r'\.(test|spec|mock)\.', f)]
S = set(files); java = {}; pkg = defaultdict(dict); py = {}
for f in files:
    if f.endswith('.java') and '/java/' in f:
        q = f.split('/java/', 1)[1][:-5]
        java[q.replace('/', '.')] = f; pkg[os.path.dirname(f)][q.split('/')[-1]] = f
    elif f.endswith('.py'):
        q = f.split('/src/', 1)[-1][:-3].replace('/', '.')
        py[q[:-9] if q.endswith('.__init__') else q] = f
def longest(name, table):
    while name:
        if name in table: return table[name]
        name = name.rpartition('.')[0]
edges = set()
for f in files:
    t = open(root + f, errors='ignore').read(); out = set()
    if f.endswith('.java'):
        out |= {longest(m, java) for m in re.findall(r'^import (?:static )?([\w.]+)', t, re.M)}
        same = pkg[os.path.dirname(f)]
        out |= {same[w] for w in set(re.findall(r'\b[A-Z]\w+', t)) & same.keys()}
    elif f.endswith('.py'):
        for a, b in re.findall(r'^\s*from\s+([\w.]+)\s+import\s+\(?\s*(\w+)', t, re.M): out.add(longest(f'{a}.{b}', py))
        out |= {longest(m, py) for m in re.findall(r'^\s*import\s+([\w.]+)', t, re.M)}
    else:
        for m in re.findall(r'''(?:from|import)\s*\(?\s*['"](\.[^'"]+)['"]''', t):
            b = os.path.normpath(os.path.join(os.path.dirname(f), m))
            out.add(next((b + e for e in ('', '.ts', '.tsx', '/index.ts', '/index.tsx') if b + e in S), None))
    edges |= {(f, g) for g in out if g and g != f}
ids = sorted({x for e in edges for x in e}); n = {f: i for i, f in enumerate(ids)}
json.dump({'files': ids, 'edges': sorted((n[a], n[b]) for a, b in edges)}, open(sys.argv[2], 'w'), separators=(',', ':'))
print(f'파일 {len(ids)}개, 관계 {len(edges)}개')
