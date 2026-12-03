import json,os,re,sys
M=dict(zip('happy sad tired anxious angry excited lonely bored'.split(),'yay sorry rest breathe vent thrilling company game'.split()))
W=re.compile(r'[^\W_]+')
w=lambda s:W.findall(s)
n=lambda s:[x for x in w(s)if x!='I'and x[0].isupper()]
a=sys.argv
p=a[1]if len(a)>1 else'/input/'+sorted(os.listdir('/input'))[0]
N,O,H,S=json.load(open(p)).values()
g={x.lower()for x in w(S)if len(x)>2}
u=[x[6:]for x in H if x[:6]=='user: ']
r=[]
for l in u:
 if any(len(x)>2 and x.lower()in g for x in w(l)):r+=[x for x in n(l)if x not in r]
t=N+', '+M[O]+'!'+(' '+' '.join(r)if r else'')+' a'
o=[x[11:]for x in H if x[:11]=='companion: ']
if o:
 v=[x.lower()for x in w(o[-1])]
 while[x.lower()for x in w(t)]==v:t+=' a'
e=[]
for x in n(S):
 if x not in e:e.append(x)
s=[];b=''
for x in e:
 q=x if not b else b+' '+x
 if len(q)<101:b=q
 else:s.append(b);b=x
if b:s.append(b)
d='/output/'
os.makedirs(d,exist_ok=True)
open(d+os.path.basename(p)[:-3]+'.out','w').write(json.dumps({'reply':t,'remember':s})+'\n')
