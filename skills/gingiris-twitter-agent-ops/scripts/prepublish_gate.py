#!/usr/bin/env python3
"""Offline G1-G4 review. No network calls or writes. Pass is not permission to publish."""
import argparse, hashlib, json, re, sys
from datetime import datetime, timezone

def moment(value):
    dt = datetime.fromisoformat(value.replace('Z', '+00:00'))
    if dt.tzinfo is None: raise ValueError('timestamp needs timezone')
    return dt

def check(d, now=None):
    errors=[]
    def fail(g, reason): errors.append({'gate':g,'reason':reason})
    if not isinstance(d,dict): return {'result':'reject','reasons':[{'gate':'schema','reason':'object required'}]}
    text=d.get('text'); ctx=d.get('context',{})
    if not isinstance(text,str) or not text.strip(): fail('schema','nonempty text required');text=''
    digest=hashlib.sha256(text.encode()).hexdigest()
    if not isinstance(ctx,dict):ctx={}
    for k in ['account','platform','author','workflow','slot_id']:
        if not isinstance(ctx.get(k),str) or not ctx[k].strip():fail('schema','missing context.'+k)
    review=d.get('review',{})
    if not isinstance(review,dict):review={}
    if review.get('text_sha256')!=digest:fail('G3','review does not match current text')
    if d.get('status')!='待发':fail('G1','status must exactly equal 待发')
    if d.get('authorized') is not True:fail('G1','publishing authorization not established')
    live=d.get('live_state',{})
    if not isinstance(live,dict):live={}
    try:
        age=((now or datetime.now(timezone.utc))-moment(live['checked_at'])).total_seconds()
        if not 0<=age<=300:fail('G2','platform state must be checked within 5 minutes')
    except (KeyError,ValueError,TypeError):fail('G2','valid platform readback timestamp required')
    if live.get('intent_state')!='confirmed_absent':fail('G2','intent is present, pending or unknown; reconcile before writing')
    if live.get('account')!=ctx.get('account') or live.get('platform')!=ctx.get('platform'):fail('G2','readback account/platform mismatch')
    for k in ['author','workflow','slot_id']:
        if live.get(k)!=ctx.get(k):fail('G2','readback intent mismatch: '+k)
    if live.get('text_sha256')!=digest:fail('G2','readback not bound to this text')
    history=d.get('history')
    if not isinstance(history,list):fail('G2','history list required, even when empty');history=[]
    for item in history:
        if not isinstance(item,dict):fail('schema','history entries must be objects');continue
        same_account=all(item.get(k)==ctx.get(k) for k in ['account','platform'])
        same_slot=all(item.get(k)==ctx.get(k) for k in ['author','workflow','slot_id'])
        if same_account and (same_slot or item.get('text_sha256')==digest) and item.get('state') not in ['failed','rejected','cancelled']:
            fail('G2','existing or ambiguous delivery intent')
    claims=d.get('claims');sources=d.get('sources')
    if not isinstance(claims,list):fail('G3','claims list required');claims=[]
    if not isinstance(sources,list):fail('G3','sources list required');sources=[]
    source_map={x.get('id'):x for x in sources if isinstance(x,dict) and x.get('id')}
    spans=[]
    for claim in claims:
        if not isinstance(claim,dict):fail('G3','claim must be an object');continue
        span=claim.get('span');ids=claim.get('source_ids')
        if not isinstance(span,str) or not span or span not in text:fail('G3','claim span not found in text');continue
        spans.append(span)
        if not isinstance(ids,list) or not ids:fail('G3','claim requires source IDs');continue
        for sid in ids:
            src=source_map.get(sid,{})
            if src.get('status') not in ['verified','self-report','public']:fail('G3','unresolved or unsupported source: '+str(sid))
            if not src.get('pointer') or not src.get('date') or not src.get('scope'):fail('G3','source needs pointer, date and scope: '+str(sid))
            if src.get('public_permission') is not True:fail('G3','public-use permission missing: '+str(sid))
    for number in re.findall(r'\d+(?:[,，]\d{3})*(?:\.\d+)?',text):
        if not any(number in span for span in spans):fail('G3','numeric text lacks mapped claim: '+number)
    if review.get('all_factual_claims_mapped') is not True:fail('G3','human factual coverage review required, including written-out numbers')
    if review.get('privacy_checked') is not True:fail('G4','privacy review required')
    entities=d.get('entities')
    if not isinstance(entities,list):fail('G4','entities list required');entities=[]
    for entity in entities:
        if not isinstance(entity,dict):fail('G4','entity must be an object');continue
        name=entity.get('name','')
        if entity.get('kind')=='consulting_client' and (entity.get('named') is True or name and name in text):fail('G4','anonymize consulting client in this profile')
        if entity.get('kind')=='paid_partner':
            if not name or name not in text:fail('G4','paid-partner brand missing')
            if entity.get('permission') is not True or entity.get('disclosure_checked') is not True:fail('G4','brand permission/current commercial disclosure missing')
    return {'result':'reject' if errors else 'pass','text_sha256':digest,'reasons':errors,'scope':'offline review only; live platform and human assertions are not independently verified'}

def main():
    p=argparse.ArgumentParser();p.add_argument('draft');a=p.parse_args()
    try:
        with open(a.draft,encoding='utf-8') as f:d=json.load(f)
        result=check(d)
    except (OSError,ValueError,TypeError,AttributeError,KeyError) as e:result={'result':'reject','reasons':[{'gate':'schema','reason':str(e)}]}
    print(json.dumps(result,ensure_ascii=False,indent=2));return 0 if result['result']=='pass' else 1
if __name__=='__main__':sys.exit(main())
