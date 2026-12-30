"""결과 엑셀만 읽는 독립 검사. 엔진의 점수·모델은 쓰지 않는다."""
import json,re
from collections import Counter,defaultdict
from openpyxl import load_workbook
DAYS='월화수목금'
def slot(h):
    m=re.search(r'([월화수목금])\D*(\d+)',str(h or '')); return (m[1],int(m[2])) if m else None
def grid(path,sheet):
    w=load_workbook(path,read_only=True,data_only=True); rows=list(w[sheet].values); w.close()
    cols={i:slot(h) for i,h in enumerate(rows[0]) if slot(h)}
    return {str(r[0]).strip():{s:str(r[i]).strip() for i,s in cols.items() if i<len(r) and r[i] not in (None,'')} for r in rows[1:] if r and r[0]}
def audit(before,after,occ,rules,match,noon):
    bad=[]; key=lambda t:tuple(map(int,re.findall(r'\d+',t)[:2]))
    A,B=grid(before,'반시간표'),grid(after,'반시간표'); lesson=re.compile(r'^(.+?)\s*[\(（](.+)[\)）]$',re.S)
    norm=lambda g:{k:Counter(v for v in c.values() if lesson.match(v)) for k,c in g.items()}
    if norm(A)!=norm(B): bad.append('일반수업 시수 다름')
    P,Q=grid(before,'고정배치'),grid(after,'고정배치')
    if {k:Counter(c.values()) for k,c in P.items()}!={k:Counter(c.values()) for k,c in Q.items()}: bad.append('이동 코드 수 다름')
    codes={(o['grade'],o['code']):o for o in occ}; at=defaultdict(set)
    for k,c in Q.items():
        for s,v in c.items():
            if (key(k)[0],v) in codes: at[key(k)[0],v].add((key(k)[1],s))
    busy=defaultdict(list); waves=Counter(); rooms=defaultdict(list); gym=[Counter() for _ in rules]; pos={}
    for (g,code),o in codes.items():
        slots={s for _c,s in at[g,code]}
        if len(slots)!=1 or {c for c,_s in at[g,code]}!=set(o['participants']): bad.append(f'{g}학년 차수가 한 칸에 모이지 않음'); continue
        s=slots.pop(); pos[g,code]=s; waves[o['wave'],s[0]]+=1
        for t in {x['teacher'] for x in o['sections']}: busy[t,s].append(code)
        for x in o['sections']:
            rooms[g,int(x['room']),s].append(code)
            for n,r in enumerate(rules): gym[n][s]+=bool(match(r,dict(grade=g,subject=x['subject'],subject_group=x['bucket'],teacher=x['teacher'])))
    daily=Counter()
    for k,c in B.items():
        g,cl=key(k)
        for s,v in c.items():
            m=lesson.match(v)
            if not m or (g,Q.get(k,{}).get(s)) in codes: continue
            busy[m[2].strip(),s].append(k); rooms[g,cl,s].append(k); daily[k,m[1].strip(),s[0]]+=1
            for n,r in enumerate(rules): gym[n][s]+=bool(match(r,dict(grade=g,**{'class':cl},subject=m[1].strip(),subject_group='',teacher=m[2].strip())))
    if any(len(v)>1 for v in busy.values()): bad.append(f'교사 겹침 {sum(len(v)>1 for v in busy.values())}')
    if any(len(v)>1 for v in rooms.values()): bad.append('교실 겹침')
    for n,r in enumerate(rules):
        if r.get('max') is not None and max(gym[n].values(),default=0)>r['max']: bad.append(f'시설 한도 초과 {max(gym[n].values())}/{r["max"]}')
    out=Counter(); mine=defaultdict(set)
    for (t,s) in busy: mine[t].add(s)
    for t,c in mine.items():
        for d in DAYS:
            p={x for dd,x in c if dd==d}; out['day6']+=len(p)>=6; out['day5']+=len(p)>=5
            for a in range(1,8):
                out['run4_창']+=all(a+i in p for i in range(4)); w=all(a+i in p for i in range(3)); out['lunch3' if a<=noon<a+2 else 'run3']+=w
    return dict(out,차수중복=sum(n-1 for n in waves.values() if n>1),같은과목하루2=sum(n>1 for n in daily.values()),이동옮김=None),bad,pos
