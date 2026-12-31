"""Builds the outcome lists from the 9609 syllabus text (scratch/s.txt = pdftotext -layout of the syllabus PDF).
py data/outcomes.py facts      -> rewrites the outcome section of FACTS.md
py data/outcomes.py packages   -> replaces each line '{{OUT <chapter-id>}}' in packages/*.md by its outcomes"""
import re,sys,json,glob
MAP={ # topic code (or code:letters) -> chapter
'1.1.1':'bus.activity','1.1.2':'bus.enterprise','1.1.3':'bus.enterprise','1.2.1':'bus.structure','1.2.2':'bus.structure',
'1.3.1':'bus.size','1.3.2':'bus.size','1.3.3':'bus.growth','1.4.1':'bus.objectives','1.4.2':'bus.objectives',
'1.5.1':'bus.stakeholders','1.5.2':'bus.stakeholders',
'2.1.1':'bus.hrm','2.1.2':'bus.hrm','2.1.3':'bus.hrm','2.1.4':'bus.hrm','2.1.5':'bus.workforce','2.1.6':'bus.workforce','2.1.7':'bus.workforce',
'2.2.1':'bus.motivation','2.2.2':'bus.motivation','2.2.3':'bus.motivation','2.2.4':'bus.motivators','2.3.1':'bus.management',
'3.1.1':'bus.marketing','3.1.2':'bus.marketing','3.1.3':'bus.marketing','3.1.4':'bus.segments','3.1.5':'bus.segments','3.1.6':'bus.segments','3.1.7':'bus.segments',
'3.2.1':'bus.research','3.2.2':'bus.research','3.2.3':'bus.research','3.2.4':'bus.research',
'3.3.1':'bus.mix','3.3.2':'bus.mix','3.3.3':'bus.mix','3.3.4':'bus.price','3.3.5':'bus.promotion','3.3.6':'bus.promotion',
'4.1.1':'bus.operations','4.1.2':'bus.operations','4.1.3':'bus.operations','4.1.4':'bus.operations','4.2.1':'bus.inventory','4.2.2':'bus.inventory',
'4.3.1':'bus.capacity','4.3.2':'bus.capacity',
'5.1.1':'bus.finance','5.1.2':'bus.finance','5.2.1':'bus.sources','5.2.2':'bus.sources','5.2.3':'bus.sources','5.2.4':'bus.sources','5.3.1':'bus.cashflow',
'5.4.1':'bus.costs','5.4.2':'bus.costs','5.4.3':'bus.costs','5.4.4':'bus.breakeven','5.5.1':'bus.budgets','5.5.2':'bus.budgets',
'6.1.1':'bus.political','6.1.2:abc':'bus.political','6.1.2:defg':'bus.economy','6.1.3':'bus.external','6.1.4':'bus.external','6.1.5':'bus.external','6.1.7':'bus.external','6.1.6':'bus.global',
'6.2.1':'bus.strategy','6.2.2:abc':'bus.implementation','6.2.2:de':'bus.change',
'7.1':'bus.org','7.2':'bus.communication','7.3':'bus.leadership','7.4':'bus.hrmstrategy',
'8.1.1':'bus.elasticity','8.1.2':'bus.forecasting','8.1.3':'bus.forecasting','8.2.1':'bus.marketing2','8.2.2':'bus.marketing2','8.2.3':'bus.intlmarketing',
'9.1':'bus.location','9.2':'bus.quality','9.3.1':'bus.opsstrategy','9.3.2':'bus.opsstrategy','9.3.3':'bus.opsstrategy','9.3.4':'bus.lean','9.3.5':'bus.projects',
'10.1':'bus.accounts','10.2.1':'bus.ratios','10.2.2':'bus.ratios','10.2.3':'bus.ratios','10.2.4':'bus.ratios2','10.2.5':'bus.ratios2','10.3':'bus.investment','10.4':'bus.finstrategy'}
raw=open('scratch/s.txt',encoding='utf8',errors='replace').read().split('\n')
a=[i for i,l in enumerate(raw) if l.replace('\x0c','').strip()=='3 Subject content'][0]; b=[i for i,l in enumerate(raw) if 'Ratios to support analysis' in l][-1]
T={};order=[];cur=None;last=None
for l in raw[a:b]:
    l=l.replace('\x0c','');s=l.strip()
    if not s or 'Back to contents' in s or 'syllabus for 2026' in s or 'continued' in s: continue
    m=re.match(r'(\d+\.\d\.\d) (.+)',s)
    if m: cur=m[1];T[cur]=[m[2],[]];order.append(cur);last='t';continue
    if re.match(r'\d+(\.\d)? [A-Z]',s): cur=None;continue
    if cur is None: continue
    if s[0] in '\ufffd•': T[cur][1].append(s[1:].strip())
    elif s.startswith(('- ','– ','\ufffd ')) and T[cur][1]: T[cur][1][-1]+=' '+s[1:].strip()+';'
    elif T[cur][1]: T[cur][1][-1]+=' '+s
    else: T[cur][0]+=' '+s
fix=lambda x:re.sub(r'\s+',' ',x).replace('r\ufffdsum\ufffd','résumé').replace('\ufffd','–').replace('`',"'").replace('infuence','influence').rstrip(';').replace('investment) – 100','investment) × 100')
def chap(code,i):
    for k,v in MAP.items():
        kc,_,let=k.partition(':')
        if (code==kc or code.startswith(kc+'.')) and (not let or chr(97+i) in let):
            if code=='6.2.1': return 'bus.strategy'
            return v
    raise SystemExit('no chapter for '+code)
# 6.2.1 c is one bullet listing nine tools: split by hand
T['6.2.1'][1]=T['6.2.1'][1][:2]+['approaches to develop business strategy: SWOT analysis','approaches: PEST analysis',"approaches: Porter's five forces",'approaches: core competence framework','approaches: blue ocean strategy','approaches: scenario planning','approaches: Ansoff matrix','approaches: decision trees','approaches: force field analysis']
C621=['bus.strategy']*6+['bus.choice']*4+['bus.change']
O={}
lines=[];n=0
for c in order:
    t,bs=T[c]
    groups={}
    for i,x in enumerate(bs):
        ch=C621[i] if c=='6.2.1' else chap(c,i)
        groups.setdefault(ch,[]).append(f"**{chr(97+i)}** {fix(x)}"); n+=1
    for ch,g in groups.items():
        body='; '.join(g)
        lines.append(f"- **{c} {fix(t)}** → `{ch}`: {body}")
        O.setdefault(ch,[]).append(f"- **{c} {fix(t)}**: {body}")
if __name__=='__main__':
    if sys.argv[1:]==['facts']:
        f=open('FACTS.md',encoding='utf8').read()
        h='## Syllabus learning outcomes'
        f=f[:f.index(h)]+h+f"\n{n} outcomes. Letters are ours (the syllabus uses bullets). → names the one chapter that owns the outcome. Topics 1–5 are AS, 6–10 A Level.\n\n"+'\n'.join(lines)+'\n'
        open('FACTS.md','w',encoding='utf8').write(f)
    if sys.argv[1:]==['packages']:
        for p in glob.glob('packages/*.md'):
            s=open(p,encoding='utf8').read()
            s2=re.sub(r'\{\{OUT ([\w.]+)\}\}',lambda m:'Outcomes (every one must be taught):\n'+'\n'.join(O[m[1]]),s)
            if s2!=s: open(p,'w',encoding='utf8').write(s2)
    print(n,'outcomes',len(O),'chapters'); print('\n'.join(lines)[-1500:] if len(sys.argv)<2 else '')
