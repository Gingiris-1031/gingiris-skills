#!/usr/bin/env python3
"""Offline editorial warnings; not an X weighted-length validator."""
import json,re,sys
text=open(sys.argv[1],encoding='utf-8').read();rows=[]
for m in re.finditer(r'\S[^\n]*(?:\n(?!\s*\n)[^\n]+)*',text):
    para=m.group();n=len(re.findall(r'[\u3400-\u9fff]',para));sentences=[s for s in re.split(r'[。！？!?]+',para) if s.strip()];notes=[]
    if '\n' in para:notes.append('manual line break inside paragraph')
    if len(sentences)>2:notes.append('more than two sentences')
    if n>40:notes.append('long-sentence exception: review readability' if len(sentences)==1 else 'more than 40 Chinese characters')
    if notes:rows.append({'line':text[:m.start()].count('\n')+1,'characters':n,'warnings':notes})
n=len(re.findall(r'[\u3400-\u9fff]',text))
print(json.dumps({'characters':n,'long_draft_target':250<=n<=400,'paragraph_warnings':rows,'scope':'Iris long-draft profile; warnings do not authorize publication'},ensure_ascii=False,indent=2))
