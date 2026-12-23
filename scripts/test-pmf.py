"""Offline decision regression. No model, network or account access."""
import runpy
from pathlib import Path

select = runpy.run_path(str(Path(__file__).resolve().parents[1] /
                            'skills/gingiris-growth-finder/scripts/pmf.py'))['select']
for role, caps in [('proc',[0,100,500,1000,2000]), ('smb',[0,100,500,1500,3000]),
                   ('enterprise',[0,100,500,2000,4000])]:
    for cash, cap in zip([0,1000,10000,50000,100000], caps):
        result = select(role, cash, 400)
        assert result['cap'] == cap <= cash and result['gate']
        for who, hours, status in [('unknown',400,'clarify'),(role,0,'blocked')]:
            result = select(who,cash,hours)
            assert result['status'] == status and result['cap'] == 0
assert select('proc',50000,10)['status']=='scope'
assert select('smb',19999,80)['tier']==10000
assert select('enterprise',None,100)['cash_unknown']
assert select('smb',10000,None)['cap']==0
for val in [-1,float('nan'),float('inf')]:
    try:
        select('proc',val,100)
    except ValueError:
        continue
    raise AssertionError(val)
print('45 route cases and 7 boundary checks passed')
