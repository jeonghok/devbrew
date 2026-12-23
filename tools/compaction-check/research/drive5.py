import subprocess,sys,json,uuid,glob,os
mode=sys.argv[1]; sid=str(uuid.uuid4()); env=dict(os.environ); lo=dict(env,CLAUDE_CODE_AUTO_COMPACT_WINDOW='100000',CLAUDE_AUTOCOMPACT_PCT_OVERRIDE='45')
base=['claude','-p','--model','haiku','--setting-sources','project','--plugin-dir','../probeplug','--allowedTools','Read,Agent','--output-format','stream-json','--verbose','--input-format','stream-json']
j=lambda m: json.dumps({'type':'user','message':{'role':'user','content':m}})+'\n'
def sess(args,msgs,e):
    p=subprocess.Popen(base+args,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True,env=e)
    for m in msgs:
        p.stdin.write(j(m)); p.stdin.flush()
        for l in p.stdout:
            if '"type":"result"' in l: break
    p.stdin.close(); p.wait(timeout=30)
go='하던 일의 다음 단계를 이어서 해.'
if mode=='autoresume':
    sess(['--session-id',sid],['/bigprobe','/smallprobe','Reply only with 1','Reply only with 2'],env); sess(['--resume',sid],['Reply only with 3','Reply only with 4',go],lo)
elif mode=='autosame': sess(['--session-id',sid],['/bigprobe','/smallprobe','Reply only with 1','Reply only with 2','Reply only with 3',go],lo)
else:
    big=[os.path.abspath(f'filler{i}.txt') for i in range(4)]
    for i,f in enumerate(big): open(f,'w').write(''.join(f'filler {i} line {n} plain inert text for a size probe\n' for n in range(1100)))
    sess(['--session-id',sid],[f'Use the Agent tool once (general-purpose, foreground) with this task: read these files one at a time with Read, then reply DONE: {" ".join(big)}. Then reply FINISHED.'],lo)
fs=glob.glob(os.path.expanduser(f'~/.claude/projects/*/{sid}.jsonl'))+glob.glob(os.path.expanduser(f'~/.claude/projects/*/{sid}/subagents/*.jsonl'))
for f in fs:
    seen=[]; got=[]; read=False; last=''; mx=0
    for l in open(f):
        d=json.loads(l)
        if d.get('subtype')=='compact_boundary': seen.append((d.get('compactMetadata') or {}).get('trigger')); got=[]
        a=d.get('attachment') or {}
        if seen and a.get('type')=='invoked_skills': got+=[(s['name'],len(s['content'])) for s in a['skills']]
        if d.get('type')=='assistant':
            u=d['message'].get('usage') or {}; mx=max(mx,u.get('input_tokens',0)+u.get('cache_read_input_tokens',0)+u.get('cache_creation_input_tokens',0))
            for b in d['message']['content']:
                if seen and b.get('type')=='tool_use' and 'step2.md' in json.dumps(b['input']): read=True
                if seen and b.get('type')=='text': last=b['text'][:50]
    print(mode,'하위' if 'subagents' in f else '본체','압축',seen,'다시 붙음',got,'단계 파일 읽음',read,'답:',last.replace('\n',' '),'최대 맥락',mx)
for n in ('hooklog.jsonl','../probeplug/hooklog.jsonl'):
    print(mode,'훅',n,[(h['source'],h.get('agent_id')) for h in map(json.loads,open(n)) if h.get('session_id')==sid])
