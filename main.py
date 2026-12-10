import posix as _p
fn=_p.listdir("/input")[0];fd=_p.open("/input/"+fn,0);b=_p.read(fd,4096)
while len(b)<4096 and(c:=_p.read(fd,4096-len(b))):b+=c
if len(b)==4096:
 f=_p.open(__file__[:-7]+"lg.py",0);s=b""
 while c:=_p.read(f,65536):s+=c
 _p.close(f);exec(s)
a=[*map(int,b.split())];qs=3+3*a[1];g={};ch={};r=[]
for i in range(3,qs,3):g.setdefault(a[i],[]).append((a[i+1],a[i+2]))
for i in range(qs,len(a),2):
 s=a[i]
 if s not in ch:
  ds=ch[s]={s:0};ac={s}
  while ac:
   ac.remove(u:=min(ac,key=ds.__getitem__));du=ds[u]
   for v,w in g.get(u,()):
    if(nd:=du+w)<ds.get(v,nd+1):ds[v]=nd;ac.add(v)
 r.append(str(ch[s].get(a[i+1],-1)))
d=("\n".join(r)+"\n").encode();f=_p.open("/output/"+fn[:-3]+".out",577,420)
while d:d=d[_p.write(f,d):]
_p.close(f);_p._exit(0)
