# 채점: python3 scripts/score.py data/baseline   (조건별 결과 폴더를 넘긴다)
import json,os,sys
D=sys.argv[1]; T=json.load(open('data/truth.json')); U=json.load(open(f'{D}/usage.json'))
mod=lambda f:f.rsplit('/',1)[0]; rows=[]
print('케이스  토큰  도구  시간(초)  재현율  정밀도  상위3  모듈재현율')
for c,t in T.items():
    if not os.path.exists(f'{D}/{c}/manifest.json'): continue
    p=json.load(open(f'{D}/{c}/manifest.json'))['files']; h=[f for f in t if f in p]
    tm={mod(f) for f in t}; pm={mod(f) for f in p}; u=U[c]
    r=(u['tokens'],u['tool_uses'],u['duration_ms']/1000,len(h)/len(t),len(h)/len(p),sum(f in t for f in p[:3]),len(tm&pm)/len(tm))
    rows.append(r); print(c,*(round(x,3) for x in r))
print('평균',*(round(sum(x)/len(rows),3) for x in zip(*rows)))
