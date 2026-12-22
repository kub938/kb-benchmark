#!/usr/bin/env python3
"""한 번의 실행 결과를 기록하고 채점한다. Claude 실행이 끝난 뒤 워크플로가 부른다.
사용법: python3 record.py <out 폴더> <execution_file> <truth.json> <case> <meta.json>
만드는 파일: <out>/usage.json (토큰·도구 호출·시간), <out>/score.json (정답 비교)"""
import json, os, sys
from collections import Counter

out, exe, truth_path, case, meta_path = sys.argv[1:6]
msgs = json.load(open(exe)) if os.path.exists(exe) else []
meta = json.load(open(meta_path))

init = next((m for m in msgs if m.get('type') == 'system' and m.get('subtype') == 'init'), {})
result = next((m for m in reversed(msgs) if m.get('type') == 'result'), {})

tools = Counter()
for m in msgs:
    if m.get('type') == 'assistant':
        for b in (m.get('message') or {}).get('content') or []:
            if isinstance(b, dict) and b.get('type') == 'tool_use':
                tools[b.get('name')] += 1

# 토큰 = 입력 + 캐시 생성 + 캐시 읽기 + 출력 (모든 모델 합계)
mu = result.get('modelUsage') or {}
if mu:
    parts = {k: sum(v.get(k, 0) for v in mu.values())
             for k in ('inputTokens', 'cacheCreationInputTokens', 'cacheReadInputTokens', 'outputTokens')}
else:
    u = result.get('usage') or {}
    parts = {'inputTokens': u.get('input_tokens', 0), 'cacheCreationInputTokens': u.get('cache_creation_input_tokens', 0),
             'cacheReadInputTokens': u.get('cache_read_input_tokens', 0), 'outputTokens': u.get('output_tokens', 0)}

def t(name):
    try: return int(open(f'{out}/{name}').read().strip())
    except Exception: return None
t0, t1, t2 = t('t0'), t('t1'), t('t2')

usage = {
    'model_requested': meta['model'], 'model_used': init.get('model'), 'models_billed': sorted(mu),
    'claude_code_version': init.get('claude_code_version'),
    'tokens': sum(parts.values()), 'token_parts': parts,
    'tool_calls': sum(tools.values()), 'tool_calls_by_name': dict(tools),
    'num_turns': result.get('num_turns'), 'cost_usd': result.get('total_cost_usd'),
    'duration_s': (result.get('duration_ms') or 0) / 1000,
    'explore_s': t1 - t0 if t0 and t1 else None, 'html_s': t2 - t1 if t1 and t2 else None,
    'result_subtype': result.get('subtype'), 'is_error': result.get('is_error'),
}
json.dump(usage, open(f'{out}/usage.json', 'w'), indent=1, ensure_ascii=False)

truth = json.load(open(truth_path))[case]
try:
    man = json.load(open(f'{out}/manifest.json')); pred = man.get('files') or []
except Exception:
    man, pred = None, []
mod = lambda f: f.rsplit('/', 1)[0]
hit = [f for f in truth if f in pred]
tm, pm = {mod(f) for f in truth}, {mod(f) for f in pred}
score = {
    'manifest_ok': man is not None,
    '정답 파일 수': len(truth), '예측 파일 수': len(pred), '파일 적중 수': len(hit),
    '정답 적중률': round(len(hit) / len(truth), 4),
    '예측 적중률': round(len(hit) / len(pred), 4) if pred else 0,
    '상위3 적중': sum(f in truth for f in pred[:3]),
    '모듈 재현율': round(len(tm & pm) / len(tm), 4),
    '놓친 파일': [f for f in truth if f not in pred],
    '정답 외 예측': [f for f in pred if f not in truth],
}
json.dump(score, open(f'{out}/score.json', 'w'), indent=1, ensure_ascii=False)

warn = []
if usage['model_used'] and usage['model_used'] != meta['model']: warn.append(f"모델 불일치: {usage['model_used']}")
if usage['claude_code_version'] and usage['claude_code_version'] != meta['claude_code_version']:
    warn.append(f"Claude Code 버전 불일치: {usage['claude_code_version']}")
if not man: warn.append('manifest.json 없음')
if None in (t0, t1, t2): warn.append('t0/t1/t2 기록 누락')
json.dump(warn, open(f'{out}/warnings.json', 'w'), ensure_ascii=False)
print(json.dumps({**usage, **{k: v for k, v in score.items() if not isinstance(v, list)}, 'warnings': warn}, ensure_ascii=False, indent=1))
