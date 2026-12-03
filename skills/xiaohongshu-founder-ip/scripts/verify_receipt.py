#!/usr/bin/env python3
"""Validate a recorded scheduled-note readback and latch failures. Never publishes."""
import argparse, json, sys
from datetime import datetime, timezone
from pathlib import Path

def stamp(v):
    x=datetime.fromisoformat(v.replace('Z','+00:00'))
    if x.tzinfo is None:raise ValueError('timezone required')
    return x

def verify(d, now=None):
    if not isinstance(d,dict):return ['receipt must be an object']
    e=d.get('expected',{});a=d.get('actual',{});errors=[]
    if not isinstance(e,dict) or not isinstance(a,dict):return ['expected and actual objects required']
    for k in ['account','title','text_sha256']:
        if not e.get(k) or e.get(k)!=a.get(k):errors.append('mismatch or missing '+k)
    if not a.get('note_id'):errors.append('note_id missing')
    if a.get('state')!='scheduled':errors.append('actual state is not scheduled')
    if a.get('review_state') not in ['pending','approved','not_required']:errors.append('review state unknown or rejected')
    try:
        if stamp(e['target_at'])!=stamp(a['target_at']):errors.append('target time mismatch')
        age=((now or datetime.now(timezone.utc))-stamp(a['checked_at'])).total_seconds()
        if not 0<=age<=300:errors.append('readback is stale or future-dated')
    except (KeyError,TypeError,ValueError,AttributeError):errors.append('valid timezone-aware target and check timestamps required')
    return errors

def main():
    p=argparse.ArgumentParser();p.add_argument('receipt');p.add_argument('--halt-file',required=True);a=p.parse_args();flag=Path(a.halt_file)
    try:
        if flag.exists():r={'result':'reject','reasons':['existing halt flag requires reconciled operator clearance']}
        else:
            with open(a.receipt,encoding='utf-8') as f:errors=verify(json.load(f))
            r={'result':'reject' if errors else 'pass','reasons':errors,'checked_at':datetime.now(timezone.utc).isoformat()}
            if errors:
                with flag.open('x',encoding='utf-8') as f:f.write(json.dumps(r,ensure_ascii=False,indent=2))
    except (OSError,ValueError,TypeError,AttributeError,KeyError) as e:
        r={'result':'reject','reasons':['receipt or halt-file error: '+str(e)]}
        try:
            with flag.open('x',encoding='utf-8') as f:f.write(json.dumps(r,ensure_ascii=False,indent=2))
        except OSError:r['reasons'].append('could not persist halt; caller must stop')
    print(json.dumps(r,ensure_ascii=False,indent=2));return 0 if r['result']=='pass' else 1
if __name__=='__main__':sys.exit(main())
