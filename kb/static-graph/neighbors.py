#!/usr/bin/env python3
"""후보 파일들과 연결된 파일을 추려서 보여준다.
사용법: python3 neighbors.py <파일 경로> [<파일 경로> ...]   (저장소 루트 기준 경로, 1~10개)
환경: 같은 폴더의 graph.json 을 읽는다."""
import json, os, sys, time
from collections import defaultdict
here = os.path.dirname(os.path.abspath(__file__))
g = json.load(open(f'{here}/graph.json')); F = g['files']
use, used = defaultdict(set), defaultdict(set)
for a, b in g['edges']: use[F[a]].add(F[b]); used[F[b]].add(F[a])
deg = lambda f: len(use[f] | used[f])
seeds = sys.argv[1:11]; CAP = 12; score = defaultdict(float); why = defaultdict(set)
with open(f'{here}/calls.log', 'a') as l: l.write(f'{int(time.time())}\t' + '\t'.join(seeds) + '\n')
for s in seeds:
    if s not in set(F): print(f'[그래프에 없음] {s}\n'); continue
    for q in use[s] | used[s]:
        if q not in seeds: score[q] += (deg(s) * deg(q)) ** -.5; why[q].add(os.path.basename(s))
    print(f'## {s}')
    for name, m in (('이 파일이 사용하는 곳', use[s]), ('이 파일을 사용하는 곳', used[s])):
        r = sorted(m, key=lambda x: (deg(x), x))   # 여기저기서 쓰이는 공용 파일은 뒤로
        print(f'- {name} {len(r)}개' + (f' (연결이 적은 순 {CAP}개만)' if len(r) > CAP else ''))
        for x in r[:CAP]: print('  ', x)
    print()
print('## 후보 전체와 연결이 강한 파일 상위 20개')
for q in sorted(score, key=lambda x: (-score[x], x))[:20]: print(f'- {q}  ← {", ".join(sorted(why[q])[:4])}')
