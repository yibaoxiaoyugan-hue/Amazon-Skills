import json, runpy, subprocess, sys
from pathlib import Path
root=Path(__file__).resolve().parents[1]
k=root/'skills/listing/keyword-layout'
audit=runpy.run_path(str(k/'scripts/coverage.py'))['audit']
gate=runpy.run_path(str(root/'workflows/listing-creative-workflow/scripts/gate.py'))['check']
d=json.loads((k/'tests/input.json').read_text(encoding='utf8'))
a=audit(d)
assert a['overall']==2/3 and a['st_bytes']==9 and a['st_ok']
assert not audit(dict(d,budget=8))['st_ok']
assert audit(dict(d,terms=[]))['core'] is None
checks=dict.fromkeys('facts title bullets policy actual_image visual_match required_fields reviewer keyword_review'.split(),True)
assert not gate(a,checks)['ready_for_handoff']
a.update(overall=.9)
assert gate(a,checks)['ready_for_handoff']
for key in checks:
    assert not gate(a,dict(checks,**{key:False}))['ready_for_handoff']
for key,val in [('core',None),('core',.99),('overall',.899),('st_ok',None)]:
    assert not gate(dict(a,**{key:val}),checks)['ready_for_handoff']
result=json.loads(subprocess.check_output([sys.executable,str(root/'skills/listing/title-forge/scripts/title.py')],input=json.dumps(dict(titles=['A マイク'],limit=4,terms=['マイク'])).encode()))
assert result['over'] and result['positions']['マイク']==[3,5]
print('OK')
