import json,os,re,sys
s='happy yay sad sorry tired rest anxious breathe angry vent excited thrilling lonely company bored game'.split()
M=dict(zip(s[::2],s[1::2]))
W=re.compile(r'[^\W_]+')
w=lambda s:W.findall(s)
n=lambda s:[x for x in w(s)if x!='I'and x[0].isupper()]
a=sys.argv
p=a[1]if len(a)>1 else'/input/'+sorted(os.listdir('/input'))[0]
N,O,H,S=json.load(open(p)).values()
g={x.lower()for x in w(S)if len(x)>2}
u=[x[6:]for x in H if x[:6]=='user: ']
r=list(dict.fromkeys(x for l in u if any(len(y)>2 and y.lower()in g for y in w(l))for x in n(l)))
t=N+', '+M[O]+'!'+(' '+' '.join(r)if r else'')+' a'
o=[x[11:]for x in H if x[:11]=='companion: ']
while o and[x.lower()for x in w(t)]==[x.lower()for x in w(o[-1])]:t+=' a'
e=list(dict.fromkeys(n(S)))
s=[];b=''
for x in e:
 q=x if not b else b+' '+x
 if len(q)<101:b=q
 else:s.append(b);b=x
if b:s.append(b)
os.makedirs('/output',exist_ok=True)
open('/output/'+p.split('/')[-1][:-3]+'.out','w').write(json.dumps({'reply':t,'remember':s})+'\n')
