"""qa_topic.py (2026-11-07, S15 G4): python3 qa_topic.py 10kf|usvseu "topic words incl key numbers"  — gate BEFORE scripting.
FAIL if a ledger entry from the last 60 days on the same channel shares >= 50 % of the topic keywords, or a key $ number + 2 keywords."""
import sys, re, datetime
ch, topic = sys.argv[1], sys.argv[2]
_t = sys.argv[sys.argv.index('--type')+1] if '--type' in sys.argv else None
_ok={'usvseu':{'everyday_q','list6'},'10kf':{'dilemma_ab'}}[ch]  # S25 list6 = '6 differences' list (Ajiv 2026-11-18)
if _t not in _ok:
    print('RESULT: FAIL (S16 T1 type gate: --type must be one of %s, got %s)'%(sorted(_ok),_t)); sys.exit(1)
led={'10kf':'/home/user/kit/topic_ledger.md','usvseu':'/home/user/kit/usvseu_ledger.md'}[ch]
STOP=set('this that with from your what when then than does into over more less same year years month months your their they them have will would which about after before only every each just like money'.split())
kw=lambda s:set(w for w in re.findall(r'[a-z]{4,}',s.lower()) if w not in STOP)
num=lambda s:set(re.sub(r'[,$€]','',n) for n in re.findall(r'[$€]\s?[\d,]{2,}',s))
T,TN=kw(topic),num(topic); cutoff=datetime.date.today()-datetime.timedelta(days=60); hits=[]
for line in open(led):
    m=re.search(r'(20\d\d)-(\d\d)-(\d\d)',line)
    if not m: continue
    if datetime.date(*map(int,m.groups()))<cutoff: continue
    head=line[:260]; L=kw(head); share=len(T&L)/max(1,len(T)); nm=TN&num(head)
    if share>=0.5 or (nm and len(T&L)>=2): hits.append((round(share,2),sorted(nm),head.strip()[:140]))
for h in hits[:5]: print('REPEAT?',h)
print('RESULT:','FAIL (topic repeats within 60 days)' if hits else 'PASS'); sys.exit(1 if hits else 0)
