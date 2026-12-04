"""Check .ai (DNS) then .lt (DOMREG) for every name; .com read from earlier outputs or checked too."""
import json,sys,importlib.util
spec=importlib.util.spec_from_file_location('c3x','check3.py')
src=open('check3.py').read().split('todo = ')[0]
ns={'__name__':'x'}
sys.argv=['x',sys.argv[1],sys.argv[2]]
exec(src,ns)
C,R,stage,doh,lt=ns['C'],ns['R'],ns['stage'],ns['doh'],ns['lt']
todo=[n for n in C if R.get(n,{}).get('ai') in (None,'err')]
stage('ai',todo,lambda n: doh(n+'.ai'),16)
print('ai free',sum(1 for n in R if R[n].get('ai')=='free'),flush=True)
todo=[n for n in R if R[n].get('ai')=='free' and R[n].get('lt') in (None,'err')]
stage('lt',todo,lt,4)
todo=[n for n in R if R[n].get('ai')=='free' and R[n].get('lt')=='free' and R[n].get('com') in (None,'err')]
stage('com',todo,lambda n: doh(n+'.com'),16)
print('ai+lt free',sum(1 for n in R if R[n].get('ai')=='free' and R[n].get('lt')=='free'),'all three',sum(1 for n in R if all(R[n].get(k)=='free' for k in ('com','ai','lt'))),flush=True)
print('errors',sum(1 for n in R if 'err' in R[n].values()))
