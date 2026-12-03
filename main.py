import json,os,re
F=re.findall;P=r'[^\W_]+'
N=lambda t:[x for x in F(P,t)if x[0].isupper()and x!='I']
S=lambda t:{x.lower()for x in F(P,t)if x[2:]}
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}
os.makedirs('/output',0o777,1)
for f in os.listdir('/input'):
 if f[-3:]=='.in':
  d=json.load(open('/input/'+f));g=d['message'];s=S(g);r=[]
  for h in d['history']:
   if h[0]=='u'and s&S(h[6:]):r+=N(h[6:])
  r=[*dict.fromkeys(r)]
  t=d['name']+', '+M[d['mood']]+'! '+('i remember '+' and '.join(r)+'. 'if r else'')+'tell me more.'
  json.dump({'reply':t,'remember':[*dict.fromkeys(N(g))]},open('/output/'+f[:-3]+'.out','w'))
