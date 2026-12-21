"""H. Hamam | EV charging review | MIT"""
import csv, json
from pathlib import Path
base = Path(__file__).resolve().parent
flow = json.loads((base/"flow.json").read_text())
def rows(name):
    with (base/(name+".csv")).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

from collections import Counter
if not __debug__:
    raise RuntimeError("Run with assertions enabled")
a,b = flow["paired"][0]
c,d = flow["paired"][1]
n = a+b+c+d
availability = flow["availability"]
assert sum(availability.values()) == flow["referred"] == 747
assert n == availability["DOI matched"]+availability["Check version"] == 135
assert sum(flow["decisions"].values()) == n
print("Screened, referred, locally assessed",flow["screened"],flow["referred"],n)
print("Local decisions",flow["decisions"])
po = (a+d)/n
pe = ((a+b)*(a+c)+(c+d)*(b+d))/n**2
print(f"Observed agreement {po:.2%}, Cohen's kappa {(po-pe)/(1-pe):.5f}")
m = rows("Evidence131")
assert len(m) == len({r["Record"] for r in m}) == flow["decisions"]["Include"] == 131
for key in ["File check","Topic","Evidence design","Use"]:
    print(key,dict(Counter(r[key] for r in m)))
assert sum(r["File check"]=="Check version" for r in m) == 13
series=rows('EV009')
assert len(series)==24
for i in range(0,24,4):
 block=series[i:i+4]
 assert [x['Strategy'] for x in block]==list('1234')
 assert len({(x['Day'],x['Fleet']) for x in block})==1
 for field,pct,order in [('Cost_yuan','Cost_change_pct',[2,4,1,3]),('Emissions_kg','Emissions_change_pct',[3,4,1,2])]:
  vals=[float(x[field]) for x in block]
  assert sorted(range(1,5),key=lambda j:vals[j-1])==order
  for x,v in zip(block,vals):assert abs(100*(v/vals[0]-1)-float(x[pct]))<0.00001
assert Counter(x['Use'] for x in m)=={'Paired levels':11,'Reported magnitude':48,'Direction or profile':26,'Context or design':40,'Hold claim':6}
assert Counter(x['Topic'] for x in m)=={'Network and scheduling':55,'Renewables and storage':34,'Emissions':25,'Access and service':17}
assert Counter(x['Use'] for x in m if x['File check']=='DOI matched')=={'Paired levels':10,'Reported magnitude':44,'Direction or profile':24,'Context or design':36,'Hold claim':4}
assert len(rows('Contrasts'))==29
for x in rows('Contrasts'):
    a0,a1=map(float,[x['Reference value'],x['Comparison value']])
    assert abs(a1-a0-float(x['Difference']))<1e-5
    if x['Unit']!='%':assert abs(100*(a1/a0-1)-float(x['Relative change (%)']))<1e-5
mismatch=0
for x in rows('Swap'):
    g=100*(1-float(x['Strategy kg CO2e'])/float(x['Baseline kg CO2e']))
    assert abs(g-float(x['From means (%)']))<1e-5
    mismatch+=int(round(g,1)!=float(x['Reported saving (%)']))
assert mismatch==8 and len(rows('Swap'))==12
for x in rows('Grid'):
    assert abs(float(x['Saving on total (%)'])-float(x['Saving on EV increment (%)'])*88.4/188.4)<.0001
print('Validated all 131 reports, 29 contrasts, 12 swapping comparisons and 4 reinforcement scenarios')

assert Counter(x['Evidence design'] for x in m)=={'System model or optimization':98,'Device or station model':13,'Inventory or profile':7,'Spatial or survey':6,'Trial or prototype':4,'Methods or demonstration':3}
assert Counter(x['Use'] for x in m if x['File check']=='DOI matched')=={'Paired levels':10,'Reported magnitude':44,'Direction or profile':24,'Context or design':36,'Hold claim':4}
assert len({x['Record'] for x in rows('Contrasts')})==13
assert {x['Record'] for x in m if x['Use']=='Hold claim'}=={'EV-057','EV-169','EV-206','EV-614','EV-753','EV-854'}

print("EV-206 differences at one decimal", mismatch, "of 12")
print("EV-031 final saving on total investment",rows("Grid")[-1]["Saving on total (%)"],"%")
print("Claims on hold", [r["Record"] for r in m if r["Use"]=="Hold claim"])
