# 정답 만들기: python3 scripts/build_truth.py <OpenMetadata 클론 경로>
import subprocess as s,re,json,sys
R=sys.argv[1];out={}
for k in json.load(open('data/cases.json')):
    c,h=k['id'],k['fix']; keep=[];drop=[]
    for x in s.run(['git','-C',R,'show','--no-renames','--format=','--name-status',h],capture_output=True,text=True).stdout.strip().split('\n'):
        st,f=x.split('\t')
        why=None
        if not re.search(r'\.(java|py|tsx?|json|sql|ya?ml|xml)$',f): why='비코드'
        elif re.search(r'(^|/)(tests?|elasticsearch/(jp|ru|zh)|playwright|e2e|mocks?|generated|locale|\.basedpyright)/|\.(test|spec|mock)\.|sample_data|integration-tests',f): why='테스트/목/번역/샘플'
        elif st=='A': why='신규 파일'
        else:
            d=[y for y in s.run(['git','-C',R,'show','--format=','-U0',h,'--',f],capture_output=True,text=True).stdout.split('\n') if re.match(r'[+-](?![+-]{2})',y)]
            if all(re.match(r'[+-]\s*(//|#|\*|/\*|$)',y) for y in d): why='주석만 변경'
        (drop.append((f,why)) if why else keep.append(f))
    out[c]=keep; print(c,h,len(keep)); [print('   ',f) for f in keep]; print('   제외:',[(f.split('/')[-1],w) for f,w in drop if w not in('비코드','테스트/목/번역/샘플')])
json.dump(out,open('data/truth.json','w'),indent=1)
