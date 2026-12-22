#!/usr/bin/env python3
"""runs/<version>/ 아래 모든 실행을 모아 표를 만든다.
사용법: python3 bench/summarize.py runs/actions-v1
만드는 파일: <폴더>/runs.csv (실행 1회 = 1행), <폴더>/comparison.csv (KB 없음 대비 조건별 비교)
비교 방법(README 의 평가 기준): 케이스마다 반복 회차 평균을 낸 뒤, 같은 케이스의 (조건 - KB 없음) 차이를 구하고 그 중앙값과 개선/악화/동일 건수를 본다.
전체와 c10 을 뺀 경우를 함께 낸다."""
import csv, glob, json, os, statistics as st, sys
from collections import defaultdict

D = sys.argv[1]
rows = []
for meta_p in sorted(glob.glob(f'{D}/*/*/*/meta.json')):
    d = os.path.dirname(meta_p)
    try:
        m, u, s = (json.load(open(f'{d}/{n}.json')) for n in ('meta', 'usage', 'score'))
    except FileNotFoundError:
        continue
    w = json.load(open(f'{d}/warnings.json')) if os.path.exists(f'{d}/warnings.json') else []
    rows.append({'조건': m['condition'], '케이스': m['case'], '이슈': m['issue_number'], '회차': m['repeat'], '실행 ID': m['run_id'],
                 '토큰': u['tokens'], '도구 호출 수': u['tool_calls'], '전체 시간': u['duration_s'],
                 '탐색 시간': u['explore_s'], 'HTML 작성 시간': u['html_s'],
                 '정답 파일 수': s['정답 파일 수'], '예측 파일 수': s['예측 파일 수'], '파일 적중 수': s['파일 적중 수'],
                 '정답 적중률 (적중 / 정답)': s['정답 적중률'], '예측 적중률 (적중 / 예측)': s['예측 적중률'],
                 '상위3 적중': s['상위3 적중'], '모듈 재현율(파일대신 폴더계산)': s['모듈 재현율'],
                 '경고': ' / '.join(w), '놓친 파일': ' '.join(s['놓친 파일']), '정답 외 예측': ' '.join(s['정답 외 예측'])})
if not rows:
    sys.exit('실행 결과 없음')
with open(f'{D}/runs.csv', 'w', newline='', encoding='utf-8-sig') as f:
    wr = csv.DictWriter(f, fieldnames=list(rows[0])); wr.writeheader(); wr.writerows(rows)

METRICS = [('정답 적중률 (적중 / 정답)', 1), ('예측 적중률 (적중 / 예측)', 1), ('토큰', -1), ('전체 시간', -1), ('도구 호출 수', -1)]
avg = defaultdict(dict)  # avg[조건][케이스] = {지표: 회차 평균, 'n': 회차 수}
grp = defaultdict(list)
for r in rows: grp[(r['조건'], r['케이스'])].append(r)
for (c, k), rs in grp.items():
    avg[c][k] = {name: st.mean(r[name] for r in rs) for name, _ in METRICS} | {'n': len(rs)}

out = []
base = avg.get('nokb', {})
for cond in sorted(avg):
    if cond == 'nokb': continue
    for scope, keep in (('10건', lambda k: True), ('c10 제외', lambda k: k != 'c10')):
        cases = sorted(k for k in avg[cond] if k in base and keep(k))
        if not cases: continue
        for name, better in METRICS:
            diffs = [avg[cond][k][name] - base[k][name] for k in cases]
            out.append({'비교': f'{cond} - nokb', '범위': scope, '케이스 수': len(cases), '지표': name,
                        'KB 없음 평균': round(st.mean(base[k][name] for k in cases), 4),
                        '조건 평균': round(st.mean(avg[cond][k][name] for k in cases), 4),
                        '차이 중앙값': round(st.median(diffs), 4),
                        '개선': sum(d * better > 0 for d in diffs), '악화': sum(d * better < 0 for d in diffs),
                        '동일': sum(d == 0 for d in diffs),
                        '차이 최소': round(min(diffs), 4), '차이 최대': round(max(diffs), 4)})
if out:
    with open(f'{D}/comparison.csv', 'w', newline='', encoding='utf-8-sig') as f:
        wr = csv.DictWriter(f, fieldnames=list(out[0])); wr.writeheader(); wr.writerows(out)
print(f'{len(rows)}회 실행, 비교 {len(out)}행 → {D}/runs.csv, {D}/comparison.csv')
