from pathlib import Path
import runpy
for n in ('aso-playbook','gingiris-aso-growth','gingiris-ugc-matrix'):
    calc=runpy.run_path(str(Path(__file__).resolve().parents[1]/'skills'/n/'scripts/cohort.py'))['calculate']
    d=dict(currency='CNY',production=300,rights=100,media=150,rewards=50,registrations=100,buyers=8,refund_buyers=2)
    assert calc(d)['cac']==100
    assert calc(d)['cost_per_registration']==6
    for k in d:
        if k!='registrations':
            assert calc({i:v for i,v in d.items() if i!=k})['cac'] is None
    assert calc(dict(d,refund_buyers=8))['cac'] is None
    old,new=[calc(dict(visits=100,installs=i,activated=a)) for i,a in ((20,10),(30,9))]
    assert old['install_rate']<new['install_rate'] and old['activated_per_visit']>new['activated_per_visit']
    assert calc(dict(visits=0,installs=0))['install_rate'] is None
    for bad in [dict(visits=4,activated=5),dict(refund_buyers=10,buyers=2),dict(media=-1),dict(visits=True),dict(media=float('nan'))]:
        try:calc(bad)
        except ValueError:continue
        raise AssertionError(bad)
    print(n,'PASS')
