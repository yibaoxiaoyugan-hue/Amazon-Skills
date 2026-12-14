"""Read one UTF-8 JSON object from stdin. Literal phrase audit, not indexing evidence."""
import json, re, sys, unicodedata

def norm(x):
    return ' '.join(unicodedata.normalize('NFKC', x).casefold().split())

def audit(data):
    levels = {}
    for row in data['terms']:
        term, level = norm(row['term']), row['level']
        if not term or level not in ('S','A','B','C','D','E'):
            raise ValueError(row)
        if term in levels and levels[term] != level:
            raise ValueError('Resolve conflicting grades')
        levels[term] = level
    fields = {x:norm(data['fields'].get(x,'')) for x in
              ['title', *['bp'+str(i) for i in range(1,6)], 'description','st']}
    hits, warnings = {}, []
    for term, level in levels.items():
        if level == 'E':
            continue
        pattern = re.compile((r'(?<![a-z0-9])' if term[0].isascii() else '') +
                             re.escape(term) +
                             (r'(?![a-z0-9])' if term[-1].isascii() else ''))
        hits[term] = [key for key,val in fields.items() if pattern.search(val)]
        count = sum(len(pattern.findall(val)) for key,val in fields.items()
                    if key not in ('description','st'))
        if count > data.get('max_repeat',3):
            warnings.append([term,count])
    def ratio(group):
        selected = [t for t in hits if not group or levels[t]==group]
        return sum(bool(hits[t]) for t in selected)/len(selected) if selected else None
    size = len(data['fields'].get('st','').encode('utf-8'))
    budget = data.get('budget')
    return dict(hits=hits, warnings=warnings, overall=ratio(None), core=ratio('S'),
                priority=ratio('A'), st_bytes=size,
                st_ok=None if budget is None else size<=budget)

if __name__=='__main__':
    print(json.dumps(audit(json.load(sys.stdin)),ensure_ascii=False,indent=2))
