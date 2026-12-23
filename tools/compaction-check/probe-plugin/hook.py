import sys,json,os
d=json.load(sys.stdin); here=os.path.dirname(os.path.abspath(__file__))
d['_env']=sorted(k for k in os.environ if k.startswith('CLAUDE'))
open(os.path.join(here,'hooklog.jsonl'),'a').write(json.dumps(d)+'\n')
if d.get('source')=='compact': print(f'진행 중인 skill: smallprobe. 지금 단계 파일: {here}/step2.md. 다음 일을 하기 전에 그 파일을 읽는다.')
