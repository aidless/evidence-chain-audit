import json, sys, re
tid = sys.argv[1]
limit = int(sys.argv[2]) if len(sys.argv) > 2 else 4500
tws = {json.loads(l)['id']: json.loads(l) for l in open('tweets.jsonl')}
tw = tws[tid]
print('TEXT>>>', tw['text'])
print('screen', tw['screen'], 'views', tw['views'], 'counts', tw['counts'])
e = json.load(open(f'evidence_deep/{tid}.json'))
for i, p in enumerate(e['pages']):
    txt = p.get('deep_text') or p.get('text') or ''
    print('=' * 20, i, p.get('url'), p.get('deep_status'), len(txt))
    m = re.search(r'Repository files navigation|Repository files navigation', txt)
    start = 0
    if m: start = m.start()
    elif 'Skip to content Navigation Menu' in txt:
        start = txt.find('Sign in Sign up') or 0
    print(txt[start:start + (limit if i == 0 else limit // 2)])
