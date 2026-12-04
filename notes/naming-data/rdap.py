import json,sys,time,urllib.request,concurrent.futures as cf
names=[l.strip() for l in open(sys.argv[1]) if l.strip()]
out={}
def chk(n):
    for t in range(4):
        try:
            r=urllib.request.urlopen(f'https://rdap.verisign.com/com/v1/domain/{n}.com',timeout=15); return n,'taken'
        except urllib.error.HTTPError as e:
            if e.code==404: return n,'free'
            time.sleep(2+3*t)
        except Exception: time.sleep(2+3*t)
    return n,'err'
with cf.ThreadPoolExecutor(8) as ex:
    for n,s in ex.map(chk,names): out[n]=s
json.dump(out,open(sys.argv[2],'w'))
from collections import Counter; print(Counter(out.values()))
