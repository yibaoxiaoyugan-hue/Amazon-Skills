import json, sys
data=json.load(sys.stdin)
for title in data['titles']:
    limit=data.get('limit')
    print(json.dumps(dict(title=title, length=len(title),
        over=None if limit is None else len(title)>limit,
        positions={t:[title.index(t)+1,title.index(t)+len(t)] if t in title else None
                   for t in data['terms'] if t}),ensure_ascii=False))
