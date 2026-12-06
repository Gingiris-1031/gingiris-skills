#!/usr/bin/env python3
"""Summarize saved, explicitly classified AI-search observations. Offline only.

The historical API collector mixed mentions with citations and is replaced.
Usage: python3 scripts/weekly-cite-check.py --input examples/citation-runs.json
No network, credentials, scheduling or publication. URLs are not fetched.
"""
import argparse
import json
from pathlib import Path
from urllib.parse import urlsplit


def matches(url, target):
    u=urlsplit(url);t=urlsplit(target if '://' in target else 'https://'+target)
    return u.scheme in ('http','https') and u.hostname==t.hostname and (not t.path.strip('/') or u.path.rstrip('/')==t.path.rstrip('/') or u.path.startswith(t.path.rstrip('/')+'/'))


def summarize(data):
    if not isinstance(data,dict) or not isinstance(data.get('target'),str):
        raise ValueError('target is required')
    target=data['target'];parsed=urlsplit(target if '://' in target else 'https://'+target)
    if not parsed.hostname:raise ValueError('target hostname is required')
    runs=data.get('runs')
    if not isinstance(runs,list) or not runs:raise ValueError('nonempty runs list required')
    groups={};seen=set();out=[]
    for r in runs:
        if not isinstance(r,dict):raise ValueError('each run must be an object')
        required=('id','query_id','query','model','interface','language','search_mode','timestamp','status')
        if any(not isinstance(r.get(k),str) or not r[k] for k in required):raise ValueError('run metadata missing')
        if r['id'] in seen:raise ValueError('duplicate run id')
        seen.add(r['id'])
        key=tuple(r[k] for k in ('query_id','query','model','interface','language','search_mode'))+(r.get('region'),)
        g=groups.setdefault(key,{'configuration':dict(zip(('query_id','query','model','interface','language','search_mode','region'),key)),'planned':0,'valid':0,'failed':0,'metrics':{k:{'yes':0,'known':0,'unknown':0} for k in ('brand_mention','source_presence','citation')}})
        g['planned']+=1
        record=dict(r)
        if r['status']=='failed':
            if not r.get('failure_reason'):raise ValueError('failed run needs reason')
            g['failed']+=1;record['measured']={'brand_mention':None,'source_presence':None,'citation':None}
        elif r['status']=='ok':
            if not isinstance(r.get('raw_answer'),str) or not r['raw_answer'].strip():raise ValueError('valid run needs complete raw_answer')
            if r['raw_answer'].lstrip().startswith('ERR:'):raise ValueError('error text must be a failed run')
            mention=r.get('brand_mentioned')
            if mention is not None and type(mention) is not bool:raise ValueError('brand_mentioned must be boolean or null')
            values={'brand_mention':mention}
            for field,metric in [('visible_sources','source_presence'),('inline_citations','citation')]:
                urls=r.get(field)
                if urls is not None and (not isinstance(urls,list) or any(not isinstance(u,str) or urlsplit(u).scheme not in ('http','https') or not urlsplit(u).hostname for u in urls)):raise ValueError(field+' must be URL array or null')
                values[metric]=None if urls is None else any(matches(u,target) for u in urls)
            g['valid']+=1;record['measured']=values
            for k,v in values.items():
                if v is None:g['metrics'][k]['unknown']+=1
                else:g['metrics'][k]['known']+=1;g['metrics'][k]['yes']+=int(v)
        else:raise ValueError('status must be ok or failed')
        out.append(record)
    return {'target':target,'method':'explicit captured annotations; no inferred citations from plain mentions; URLs not fetched','groups':list(groups.values()),'runs':out}


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--input',required=True,type=Path);a=p.parse_args()
    try:result=summarize(json.loads(a.input.read_text()))
    except (ValueError,OSError,TypeError) as e:p.error(str(e))
    print(json.dumps(result,ensure_ascii=False,indent=2))

if __name__=='__main__':main()
