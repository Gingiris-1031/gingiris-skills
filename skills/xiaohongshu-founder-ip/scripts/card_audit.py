#!/usr/bin/env python3
"""Audit card specs and recorded rendering evidence without rendering or publishing."""
import json,re,sys
from pathlib import Path
META=re.compile(r'^\s*`?(?:xhs_title|kicker|source_ids?|public_permission|render_mode)`?\s*[：:]|^\s*---\s*$',re.I|re.M)

def audit(d):
    errors=[];warnings=[]
    if not isinstance(d,dict):return {'result':'reject','reasons':['object required']}
    cards=d.get('cards',[]);sources={s.get('id') for s in d.get('sources',[]) if isinstance(s,dict)};required=set(d.get('required_section_ids',[]));covered=set();rendered=d.get('rendered') is True
    if not cards:errors.append('cards missing')
    budget=d.get('page_budget',18)
    if not isinstance(budget,int) or budget<1:errors.append('invalid page budget');budget=18
    if len(cards)>budget:errors.append('page budget exceeded')
    if d.get('omitted_sections'):errors.append('content omitted; record TRUNCATED.txt and do not publish')
    mode=d.get('density_mode','ordinary');limit=620 if mode=='dense' else 130
    if mode not in ['ordinary','dense']:errors.append('unknown density mode')
    if mode=='dense' and d.get('dense_mode_requested') is not True:errors.append('dense mode was not selected')
    for i,c in enumerate(cards,1):
        if not isinstance(c,dict):errors.append(f'card {i} must be an object');continue
        if c.get('index')!=i:errors.append(f'card {i} order mismatch')
        paras=c.get('paragraphs',[c.get('body','')]);
        if not isinstance(paras,list) or not all(isinstance(p,str) for p in paras):errors.append(f'card {i} invalid paragraphs');continue
        text='\n'.join(paras);alltext=c.get('heading','')+'\n'+text
        if META.search(alltext):errors.append(f'card {i} metadata leakage')
        if len(re.findall(r'[\u3400-\u9fff]',text))>limit:errors.append(f'card {i} exceeds density tier')
        ids=c.get('source_ids',[])
        if not isinstance(ids,list) or not set(ids)<=sources:errors.append(f'card {i} unknown source IDs')
        covered.update(c.get('section_ids',[]))
        if rendered:
            r=c.get('render_check',{})
            if r.get('overflow') is not False or not isinstance(r.get('body_font_px'),(int,float)) or r['body_font_px']<30:errors.append(f'card {i} render metrics missing/invalid')
    if required-covered:errors.append('source sections not covered: '+','.join(sorted(required-covered)))
    if not required:warnings.append('source section coverage not supplied; completeness requires review')
    if rendered and not d.get('render_inspected_at'):errors.append('actual render inspection timestamp missing')
    if not rendered:warnings.append('specification only; no rendered-image QA')
    if cards:
        last=cards[-1];end='\n'.join(last.get('paragraphs',[last.get('body','')])) if isinstance(last,dict) else ''
        if not re.search(r'[。！？.!?][”’"\']?\s*$',end):errors.append('ending is incomplete or lacks terminal punctuation')
    return {'result':'reject' if errors else ('pass' if rendered else 'specification_only'),'reasons':errors,'warnings':warnings,'metadata_leakage_allowed':0}

if __name__=='__main__':
    try:r=audit(json.loads(Path(sys.argv[1]).read_text()))
    except (OSError,ValueError,TypeError,KeyError,IndexError,AttributeError):r={'result':'reject','reasons':['invalid card specification']}
    print(json.dumps(r,ensure_ascii=False,indent=2));sys.exit(r['result']=='reject')
