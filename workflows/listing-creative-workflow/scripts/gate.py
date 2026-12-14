import json, sys

def check(audit, checks):
    blocked = [k for k in ('facts','title','bullets','actual_image','visual_match',
                           'required_fields','reviewer','policy','keyword_review')
               if checks.get(k) is not True]
    for k, minimum in [('core',1),('overall',0.9)]:
        score=audit.get(k)
        if type(score) not in (int,float) or not minimum <= score <= 1:
            blocked.append(k)
    if audit.get('st_ok') is not True:
        blocked.append('st_ok')
    return {'ready_for_handoff':not blocked,'blocked':blocked}

if __name__=='__main__':
    print(json.dumps(check(**json.load(sys.stdin))))
