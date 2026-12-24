"""Use one mature cohort per input. Missing data remains unknown."""
import json
import math
import sys


def calculate(data):
    counts = {'visits','installs','activated','registrations','buyers','refund_buyers'}
    costs = {'production','rights','media','rewards'}
    if not isinstance(data, dict) or set(data) - counts - costs - {'currency'}:
        raise ValueError('unknown fields')
    for key in counts | costs:
        v = data.get(key)
        if v is None:
            continue
        if type(v) not in (int, float) or not math.isfinite(v) or v < 0:
            raise ValueError(key)
        if key in counts and type(v) != int:
            raise ValueError(key)
    for chain in [('visits','installs','activated'),('registrations','buyers','refund_buyers')]:
        known = [data[k] for k in chain if data.get(k) is not None]
        if sorted(known, reverse=True) != known:
            raise ValueError('inconsistent nested cohort')
    def ratio(a,b):
        return a/b if a is not None and b else None
    money = data.get('currency')
    total = None
    if isinstance(money,str) and len(money)==3 and money.isascii() and money.isalpha() and money.isupper() and all(data.get(k) is not None for k in costs):
        total = math.fsum(data[k] for k in costs)
    net = None
    if data.get('buyers') is not None and data.get('refund_buyers') is not None:
        net = data['buyers'] - data['refund_buyers']
    return dict(install_rate=ratio(data.get('installs'),data.get('visits')),
                activation_rate=ratio(data.get('activated'),data.get('installs')),
                activated_per_visit=ratio(data.get('activated'),data.get('visits')),
                currency=money, cost_per_registration=ratio(total,data.get('registrations')),
                net_buyers=net, cac=ratio(total,net))


if __name__ == '__main__':
    print(json.dumps(calculate(json.load(sys.stdin)),allow_nan=False))
