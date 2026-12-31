import json
C=[]
def g(group,level,*items):
    for i in items:
        id,t=i.split('|'); C.append(dict(id='bus.'+id,title=t,level=level,group=group))
g('Start here','guide','overview|Business: the course map')
g('Start here','pre','f.basics|Business from zero','f.numbers|Numbers for business from zero')
g('Start here','guide','writing|How business answers earn marks')
B='AS: business and its environment'
g(B,'as','activity|Business activity and adding value','enterprise|Entrepreneurs, intrapreneurs and business plans','structure|Economic sectors and business ownership','size|Measuring business size and small businesses','growth|Business growth: organic growth, mergers and takeovers','objectives|Business objectives','stakeholders|Stakeholders')
H='AS: human resource management'
g(H,'as','hrm|Human resource management: planning, recruitment and dismissal','workforce|Morale, training and workforce relations','motivation|Motivation: needs and theories','motivators|Motivation in practice: pay and non-financial motivators','management|Management and managers')
M='AS: marketing'
g(M,'as','marketing|The nature of marketing: objectives, demand and markets','segments|Mass, niche and segmented markets, and customer relationships','research|Market research','mix|The marketing mix: product and portfolio','price|Pricing methods','promotion|Promotion and place')
O='AS: operations management'
g(O,'as','operations|The nature of operations and production methods','inventory|Inventory management','capacity|Capacity utilisation and outsourcing')
F='AS: finance and accounting'
g(F,'as','finance|The need for finance and working capital','sources|Sources of finance','cashflow|Cash flow forecasting','costs|Costs and costing methods','breakeven|Break-even analysis','budgets|Budgets and variances')
g('A Level: business and its environment','guide','casestudy|Case studies: reading, numbers and strategy essays')
B='A Level: business and its environment'
g(B,'a2','political|Political and legal influences','economy|The economy and business','external|Social, technological, competitive and environmental influences','global|International trade and multinationals','strategy|Business strategy and strategic analysis','choice|Strategic choice and decision trees','implementation|Corporate planning, culture and transformational leadership','change|Managing strategic change, contingency and crisis')
H='A Level: human resource management'
g(H,'a2','org|Organisational structure','communication|Business communication','leadership|Leadership','hrmstrategy|Human resource management strategy')
M='A Level: marketing'
g(M,'a2','elasticity|Elasticity of demand','forecasting|Product development and sales forecasting','marketing2|Marketing planning and strategy','intlmarketing|International marketing')
O='A Level: operations management'
g(O,'a2','location|Location and scale','quality|Quality management','opsstrategy|Operations strategy: flexibility, innovation and ERP','lean|Lean production','projects|Critical path analysis')
F='A Level: finance and accounting'
g(F,'a2','accounts|Financial statements','ratios|Ratio analysis: liquidity, profitability and efficiency','ratios2|Gearing and investment ratios','investment|Investment appraisal','finstrategy|Finance and accounting strategy')
E='Exam readiness'
g(E,'guide','calcs|Every calculation in one place','exam.p12|Papers 1 and 2: short answers, essays and data response','exam.p34|Papers 3 and 4: case studies','mixed.as|Mixed practice: AS','mixed.a2|Mixed practice: A Level')
g(E,'mock','mock.p1|Mock Paper 1','mock.p2|Mock Paper 2','mock.p3|Mock Paper 3','mock.p4|Mock Paper 4')
P=[('Start here','overview f.basics f.numbers',''),
('Skills: how answers earn marks','writing casestudy','bus-marker'),
('Business activity, enterprise, ownership','activity enterprise structure',''),
('Size and growth','size growth',''),
('Objectives and stakeholders','objectives stakeholders',''),
('Human resource management','hrm workforce',''),
('Motivation and management','motivation motivators management',''),
('Marketing and market research','marketing segments research',''),
('The marketing mix','mix price promotion','bus-boston'),
('Operations, inventory, capacity','operations inventory capacity','bus-inventory'),
('Finance, sources, cash flow','finance sources cashflow','bus-cashflow'),
('Costs, break-even (gold), budgets','costs breakeven budgets','breakeven'),
('Politics, law and the economy','political economy',''),
('Other external influences, international trade','external global',''),
('Strategy: analysis and choice','strategy choice','bus-tree'),
('Strategy: planning, culture, change','implementation change',''),
('Organisation and communication','org communication',''),
('Leadership and HRM strategy','leadership hrmstrategy',''),
('Elasticity and forecasting','elasticity forecasting','bus-elasticity bus-forecast'),
('Marketing strategy, international marketing','marketing2 intlmarketing',''),
('Location, scale, quality','location quality',''),
('Operations strategy, lean, critical path analysis','opsstrategy lean projects','bus-cpa'),
('Accounts and ratios','accounts ratios ratios2','ratios'),
('Investment appraisal, finance strategy','investment finstrategy','npv'),
('Paper guides','exam.p12 exam.p34',''),
('Calculations and mixed practice','calcs mixed.as mixed.a2',''),
('Mocks 1 and 2','mock.p1 mock.p2',''),
('Mocks 3 and 4','mock.p3 mock.p4','')]
pk=[dict(id=f'P{i+1}',title=t,chapters=['bus.'+c for c in cs.split()],widgets=w.split()) for i,(t,cs,w) in enumerate(P)]
as_=[c['id'] for c in C if c['level']=='as']; a2=[c['id'] for c in C if c['level']=='a2']
j=json.load(open('course.json',encoding='utf8'))
j.update(chapters=C,aliases={},packages=pk,papers=[
 dict(id='P1',title='Paper 1: Business Concepts 1',chapters=as_),dict(id='P2',title='Paper 2: Business Concepts 2',chapters=as_),
 dict(id='P3',title='Paper 3: Business Decision-Making',chapters=a2),dict(id='P4',title='Paper 4: Business Strategy',chapters=a2)])
al=[c for p in pk for c in p['chapters']]
assert sorted(al)==sorted(c['id'] for c in C) and len(al)==len(set(al))
json.dump(j,open('course.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(len(C),len(pk),len(as_),len(a2))
