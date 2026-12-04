"""Stage 1 .com, stage 2 .ai (DNS over HTTPS), stage 3 .lt (DOMREG). Usage: check3.py cands.json out.json"""
import json, sys, time, urllib.request, concurrent.futures as cf, itertools, threading
C = json.load(open(sys.argv[1])); out = sys.argv[2]
try: R = json.load(open(out))
except Exception: R = {}
prov = itertools.cycle(['g', 'c']); lock = threading.Lock()
def doh(name):
    with lock: p = next(prov)
    url = (f'https://dns.google/resolve?name={name}&type=NS' if p == 'g'
           else f'https://cloudflare-dns.com/dns-query?name={name}&type=NS')
    for i in range(4):
        try:
            req = urllib.request.Request(url, headers={'accept': 'application/dns-json'})
            with urllib.request.urlopen(req, timeout=20) as r:
                st = json.loads(r.read().decode()).get('Status')
                return 'free' if st == 3 else 'taken' if st in (0, 2) else 'err'
        except Exception:
            time.sleep(1.5 * (i + 1))
    return 'err'
def lt(name):
    for i in range(4):
        try:
            with urllib.request.urlopen(f'https://www.domreg.lt/api/whois/status/{name}.lt', timeout=20) as r:
                d = json.loads(r.read().decode())
                return 'free' if d.get('domainstatus') == 'available' else 'taken'
        except Exception:
            time.sleep(1.5 * (i + 1))
    return 'err'
def stage(key, names, fn, threads):
    with cf.ThreadPoolExecutor(threads) as ex:
        for n, s in zip(names, ex.map(fn, names)):
            R.setdefault(n, {'root': C.get(n, '')})[key] = s
    json.dump(R, open(out, 'w'))
todo = [n for n in C if R.get(n, {}).get('com') in (None, 'err')]
stage('com', todo, lambda n: doh(n + '.com'), 16)
print('com free', sum(1 for n in R if R[n].get('com') == 'free'), 'of', len(R), flush=True)
todo = [n for n in R if R[n].get('com') == 'free' and R[n].get('ai') in (None, 'err')]
stage('ai', todo, lambda n: doh(n + '.ai'), 16)
print('ai free', sum(1 for n in R if R[n].get('com') == 'free' and R[n].get('ai') == 'free'), flush=True)
todo = [n for n in R if R[n].get('com') == 'free' and R[n].get('ai') == 'free' and R[n].get('lt') in (None, 'err')]
stage('lt', todo, lt, 4)
all3 = sorted(n for n in R if R[n].get('com') == R[n].get('ai') == R[n].get('lt') == 'free')
print('free on all three', len(all3))
print('errors', sum(1 for n in R if 'err' in R[n].values()))
