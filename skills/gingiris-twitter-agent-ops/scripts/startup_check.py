#!/usr/bin/env python3
"""Check declared artifact and credential-reference presence, never print secret values."""
import json,os,sys
from pathlib import Path
try:
    d=json.loads(Path(sys.argv[1]).read_text());errors=[]
    for i,p in enumerate(d.get('required_artifacts',[])):
        if not Path(p).is_file() or Path(p).stat().st_size==0:errors.append('artifact '+str(i)+' missing/empty')
    refs=d.get('credential_env_refs',[])
    if not isinstance(refs,list) or not refs:errors.append('credential reference list missing')
    elif any(not isinstance(k,str) or not os.environ.get(k) for k in refs):errors.append('one or more credential references unavailable')
    if not d.get('required_artifacts'):errors.append('artifact list missing')
    result={'result':'reject' if errors else 'pass','reasons':errors,'scope':'presence only; authenticate and verify account read-only before publishing'}
except (OSError,ValueError,TypeError,IndexError) as e:result={'result':'reject','reasons':['invalid startup configuration']}
print(json.dumps(result,ensure_ascii=False,indent=2));sys.exit(result['result']!='pass')
