import posix as _p
_M0=r"""
def _r(fd,c0,nl,op,_p,_we):
 cs=[c0[nl+1:]]
 while c:=_p.read(fd,65536):cs.append(c)
 t=b"".join(cs).split();r=[b"0" if t[i]==t[i+1] else b"-1" for i in range(0,len(t),2)];r.append(b"");_we(op,b"\n".join(r))
"""
_SC=r"""
import gc,_json
gc.disable()
class _C:
 strict=False;object_hook=None;object_pairs_hook=None;parse_float=float;parse_int=int
 parse_constant=None;parse_string=_json.scanstring;parse_array=None;parse_object=None;memo={}
_S=_json.make_scanner(_C());_tr=bytes.maketrans(b" \n",b",,")
"""
_BI=r"""
def _r(fd,c0,nl,n,m,op,_p):
 from _heapq import heappop,heappush
 cs=[c0];c0=None
 while c:=_p.read(fd,65536):cs.append(c)
 raw=b"".join(cs);cs=None;lo,hi=nl+1,len(raw)
 while lo<hi:
  mid=(lo+hi)>>1
  if raw.count(b"\n",nl+1,mid)<m:lo=mid+1
  else:hi=mid
 ql=raw[lo:].splitlines();uq=list(set(ql))
 if len(uq)>64:return raw
 eb=raw[nl+1:lo-1];raw=None;sh=(n-1).bit_length() or 1;mk=(1<<sh)-1
 fa=[[] for _ in range(n)];ra=[[] for _ in range(n)];ep=0;el=len(eb)
 while ep<el:
  ee=ep+32768
  if ee<el:
   ej=eb.rfind(b"\n",ep,ee)
   if ej<=ep:ej=eb.find(b"\n",ee)
   if ej<0:ej=el
  else:ej=el
  if ej>ep:
   en=_S(f"[{eb[ep:ej].translate(_tr).decode('latin1')}]",0)[0];it=iter(en)
   for u,v,w in zip(it,it,it):
    if u!=v:ws=w<<sh;fa[u].append(ws|v);ra[v].append(ws|u)
   en=None
  ep=ej+1
 eb=None;IK=(1<<56)<<sh;df=[IK]*n;dr=[IK]*n;am={}
 for x in uq:
  sp=x.find(b" ");s=int(x[:sp]);t=int(x[sp+1:])
  if s==t:am[x]=b"0";continue
  if not fa[s] or not ra[t]:am[x]=b"-1";continue
  df[s]=s;dr[t]=t;tf=[s];tr=[t];tfa=tf.append;tra=tr.append;hf=[s];hr=[t];bs=IK
  while hf and hr:
   f0=hf[0];r0=hr[0]
   if(f0-(f0&mk))+(r0-(r0&mk))>=bs:break
   if len(hf)<=len(hr):
    it0=heappop(hf);u=it0&mk
    if it0 is not df[u]:continue
    du=it0-u
    for de in fa[u]:
     nd=du+de;v=nd&mk;dv=df[v]
     if nd<dv:
      if dv is IK:tfa(v)
      df[v]=nd
      if fa[v]:heappush(hf,nd)
      rv=dr[v]
      if rv is not IK:
       cd=(nd-v)+(rv-v)
       if cd<bs:bs=cd
   else:
    it0=heappop(hr);u=it0&mk
    if it0 is not dr[u]:continue
    du=it0-u
    for de in ra[u]:
     nd=du+de;v=nd&mk;dv=dr[v]
     if nd<dv:
      if dv is IK:tra(v)
      dr[v]=nd
      if ra[v]:heappush(hr,nd)
      fv=df[v]
      if fv is not IK:
       cd=(fv-v)+(nd-v)
       if cd<bs:bs=cd
  am[x]=b"-1" if bs is IK else str(bs>>sh).encode("latin1")
  for u in tf:df[u]=IK
  for u in tr:dr[u]=IK
 f=_p.open(op,577,420);g=am.__getitem__;nq=len(ql)
 for i in range(0,nq,8192):
  out=b"\n".join(map(g,ql[i:i+8192]))+b"\n";k=_p.write(f,out)
  if k<len(out):
   mv=memoryview(out)
   while k<len(out):k+=_p.write(f,mv[k:])
 _p.close(f);_p._exit(0)
"""
_DI=r"""
def _r(cn,rem,fd,n,m,q,qs,op,_S,_tr,_p):
 sh=(n-1).bit_length() or 1;bs=1<<sh;mk=bs-1;ad=[[] for _ in range(n)];qn=[];qe=qn.extend;re=qs;mw=0;ok=True
 if fd is None:
  en=cn[:qs];qn=cn[qs:qs+2*q];cn=None;it=iter(en)
  for u,v,w in zip(it,it,it):
   if w>mw:mw=w
   if u!=v:ad[u].append((w<<sh)|v)
  en=None;ok=mw<=64
 else:
  rd=_p.read
  while True:
   if cn:
    if re>0:
     lc=len(cn)
     if re>=lc:ec=cn;re-=lc
     else:ec=cn[:re];qe(cn[re:]);re=0
     if ok:
      cm=max(ec[2::3])
      if cm>mw:mw=cm
      if mw>64:ok=False
     it=iter(ec)
     for u,v,w in zip(it,it,it):
      if u!=v:ad[u].append((w<<sh)|v)
     ec=None
    else:qe(cn)
   cn=None;c=rd(fd,32768)
   if not c:
    if rem:
     if rem[-1]==10:rem=rem[:-1]
     if rem:cn=_S(f"[{rem.translate(_tr).decode('latin1')}]",0)[0];rem=b"";continue
    break
   if rem:c=rem+c
   j=c.rfind(b"\n")
   if j>0:cn=_S(f"[{c[:j].translate(_tr).decode('latin1')}]",0)[0];rem=c[j+1:]
   elif j==0:rem=c[1:]
   else:rem=c
 us=set(qn[0::2])
 if not ok or len(us)>12:
  return [None if not a else (a[0]-u if len(a)==1 else [e-u for e in a]) for u,a in enumerate(ad)],qn,us
 INF=(n-1)*mw+1;B=1<<mw.bit_length() if mw>0 else 1;bm=B-1;ds={}
 for s in us:
  d=[INF]*n;d[s]=0;ds[s]=d
  if not ad[s]:continue
  bk=[[] for _ in range(B)];ba=[b.append for b in bk];ba2=ba+ba;bk[0].append(s);cd=0;ix=0
  while True:
   b=bk[ix]
   if not b:
    if not any(bk):break
    while not b:cd+=1;ix=(ix+1)&bm;b=bk[ix]
   ca=b.append
   for u in b:
    if d[u]!=cd:continue
    for ew in ad[u]:
     if ew<bs:
      if cd<d[ew]:
       d[ew]=cd
       if ad[ew]:ca(ew)
     else:
      v=ew&mk;w=ew>>sh;nd=cd+w
      if nd<d[v]:
       d[v]=nd
       if ad[v]:ba2[ix+w](v)
   b.clear();cd+=1;ix=(ix+1)&bm
 _s=str;f=_p.open(op,577,420);nq=len(qn);d0=ds[next(iter(us))] if len(us)==1 else None
 for i in range(0,nq,4096):
  if d0 is not None:out=("\n".join(["-1" if(x:=d0[t]) is INF else _s(x) for t in qn[i+1:i+4096:2]])+"\n").encode("latin1")
  else:itq=iter(qn[i:i+4096]);out=("\n".join(["-1" if(x:=ds[s][t]) is INF else _s(x) for s,t in zip(itq,itq)])+"\n").encode("latin1")
  k=_p.write(f,out)
  if k<len(out):
   mv=memoryview(out)
   while k<len(out):k+=_p.write(f,mv[k:])
 _p.close(f);_p._exit(0)
"""
_SP=r"""
def _r(qn,n,q,sh,mk,IK,ad,op,_p):
 from _heapq import heappop,heappush,heappushpop
 bs={};qi=0;itq=iter(qn)
 for s,t in zip(itq,itq):
  g=bs.get(s)
  if g is None:bs[s]=[t,qi]
  else:g.append(t);g.append(qi)
  qi+=1
 _T=type;_L=list;_s=str;ans=["-1"]*q;ST=IK;bk=(len(bs)+2)*ST;d=[bk]*n
 for s,g in bs.items():
  au=ad[s]
  if au is None:
   for k in range(0,len(g),2):
    if g[k]==s:ans[g[k+1]]="0"
   continue
  if _T(au) is not _L:ad[s]=[au]
  lm=bk;bk-=ST;s0=bk|s;d[s]=s0;h=[lm];it=s0
  while True:
   u=it&mk
   if it is d[u]:
    pd=None
    for de in ad[u]:
     nd=it+de;v=nd&mk
     if nd<d[v]:
      d[v]=nd;av=ad[v]
      if _T(av) is _L:
       if pd is None:pd=nd
       else:heappush(h,nd)
      elif av is not None:
       nd+=av;v=nd&mk
       if nd<d[v]:
        d[v]=nd;av=ad[v]
        if _T(av) is _L:
         if pd is None:pd=nd
         else:heappush(h,nd)
        elif av is not None:
         st=15
         while True:
          nd+=av;v=nd&mk
          if nd>=d[v]:break
          d[v]=nd;av=ad[v]
          if _T(av) is _L:
           if pd is None:pd=nd
           else:heappush(h,nd)
           break
          if av is None:break
          st-=1
          if st==0:
           ad[v]=[av]
           if pd is None:pd=nd
           else:heappush(h,nd)
           break
    if pd is not None:it=heappushpop(h,pd);continue
   it=heappop(h)
   if it is lm:break
  for k in range(0,len(g),2):
   dt=d[g[k]]
   if dt<lm:ans[g[k+1]]=_s((dt-bk)>>sh)
 f=_p.open(op,577,420)
 for i in range(0,q,2048):
  out=("\n".join(ans[i:i+2048])+"\n").encode("latin1");k=_p.write(f,out)
  if k<len(out):
   mv=memoryview(out)
   while k<len(out):k+=_p.write(f,mv[k:])
 _p.close(f);_p._exit(0)
"""
_PL=r"""
def _r(fd,c0,nl,n,m,q,op,_p,_DI,_SP):
 sh=(n-1).bit_length() or 1;mk=(1<<sh)-1;_sc=_S;_t=_tr;qs=3*m;rd=_p.read;rem=c0[nl+1:];c0=None
 while(j:=rem.rfind(b"\n"))<=0:
  c=rd(fd,32768)
  if not c:break
  rem+=c
 if j>0:cn=_sc(f"[{rem[:j].translate(_t).decode('latin1')}]",0)[0];rem=rem[j+1:]
 else:
  if rem and rem[-1]==10:rem=rem[:-1]
  cn=_sc(f"[{rem.translate(_t).decode('latin1')}]",0)[0] if rem else[];rem=b""
 fe=min(len(cn),qs);sm=max(cn[2:min(fe,194):3]) if fe>=3 else 0;di_fb=None
 if sm<=64 and m>=1000:
  ns={};exec(_DI,ns);di_fb=ns["_r"](cn,rem,fd,n,m,q,qs,op,_sc,_t,_p)
 if di_fb is not None:
  had,qn,us=di_fb;di_fb=None;ad=[[a] if type(a) is int else (a if a is not None else []) for a in had];had=None
 else:
  ad=[[] for _ in range(n)];qn=[];qe=qn.extend;re=qs
  while True:
   if cn:
    if re>0:
     lc=len(cn)
     if re>=lc:ec=cn;re-=lc
     else:ec=cn[:re];qe(cn[re:]);re=0
     it=iter(ec)
     for u,v,w in zip(it,it,it):ad[u].append((w<<sh)+(v-u))
     ec=None
    else:qe(cn)
   cn=None;c=rd(fd,32768)
   if not c:
    if rem:
     if rem[-1]==10:rem=rem[:-1]
     if rem:cn=_sc(f"[{rem.translate(_t).decode('latin1')}]",0)[0];rem=b"";continue
    break
   if rem:c=rem+c
   j=c.rfind(b"\n")
   if j>0:cn=_sc(f"[{c[:j].translate(_t).decode('latin1')}]",0)[0];rem=c[j+1:]
   elif j==0:rem=c[1:]
   else:rem=c
  us=set(qn[0::2])
 IK=(1<<56)<<sh;ns0=len(us)
 if ns0>8:
  ad2=[a if a else None for a in ad];ad=None;ns={};exec(_SP,ns);ns["_r"](qn,n,q,sh,mk,IK,ad2,op,_p);return
 from _heapq import heappop,heappush,heappushpop
 ds={};nz=all(ad)
 for s in us:
  d=[IK]*n;d[s]=s;ds[s]=d
  if not ad[s]:continue
  h=[IK];it=s
  if nz:
   while True:
    u=it&mk
    if it is d[u]:
     pd=IK
     for de in ad[u]:
      nd=it+de;v=nd&mk
      if nd<d[v]:
       d[v]=nd
       if nd<pd:
        if pd is not IK:heappush(h,pd)
        pd=nd
       else:heappush(h,nd)
     if pd is not IK:it=heappushpop(h,pd);continue
    it=heappop(h)
    if it is IK:break
  else:
   while True:
    u=it&mk
    if it is d[u]:
     pd=IK
     for de in ad[u]:
      nd=it+de;v=nd&mk
      if nd<d[v]:
       d[v]=nd
       if ad[v]:
        if nd<pd:
         if pd is not IK:heappush(h,pd)
         pd=nd
        else:heappush(h,nd)
     if pd is not IK:it=heappushpop(h,pd);continue
    it=heappop(h)
    if it is IK:break
 _s=str;f=_p.open(op,577,420);nq=len(qn);d0=ds[next(iter(us))] if ns0==1 else None
 for i in range(0,nq,4096):
  if d0 is not None:out=("\n".join(["-1" if(x:=d0[t]) is IK else _s(x>>sh) for t in qn[i+1:i+4096:2]])+"\n").encode("latin1")
  else:itq=iter(qn[i:i+4096]);out=("\n".join(["-1" if(x:=ds[s][t]) is IK else _s(x>>sh) for s,t in zip(itq,itq)])+"\n").encode("latin1")
  k=_p.write(f,out)
  if k<len(out):
   mv=memoryview(out)
   while k<len(out):k+=_p.write(f,mv[k:])
 _p.close(f);_p._exit(0)
"""
_CO=r"""
def _r(fd,c0,nl,n,m,q,op,_p,rb):
 nums=None;di_fb=None
 if rb is not None:
  bd=rb[nl+1:];rb=None
  if bd[-1]==10:nums=_S(f"[{bd.translate(_tr).decode('latin1')}0]",0)[0];nums.pop()
  else:nums=_S(f"[{bd.translate(_tr).decode('latin1')}]",0)[0]
  bd=None
 sh=(n-1).bit_length() or 1;mk=(1<<sh)-1;_T=type;_L=list;_sc=_S;_t=_tr;qs=3*m
 if nums is None:
  rd=_p.read;rem=c0[nl+1:];c0=None
  while(j:=rem.rfind(b"\n"))<=0:
   c=rd(fd,32768)
   if not c:break
   rem+=c
  if j>0:cn=_sc(f"[{rem[:j].translate(_t).decode('latin1')}]",0)[0];rem=rem[j+1:]
  else:
   if rem and rem[-1]==10:rem=rem[:-1]
   cn=_sc(f"[{rem.translate(_t).decode('latin1')}]",0)[0] if rem else[];rem=b""
  fe=min(len(cn),qs);sm=max(cn[2:min(fe,194):3]) if fe>=3 else 0
  if sm<=64 and m>=1000:
   ns={};exec(_DI,ns);di_fb=ns["_r"](cn,rem,fd,n,m,q,qs,op,_sc,_t,_p)
  else:
   ad=[None]*n;qn=[];qe=qn.extend;re=qs
   while True:
    if cn:
     if re>0:
      lc=len(cn)
      if re>=lc:ec=cn;re-=lc
      else:ec=cn[:re];qe(cn[re:]);re=0
      it=iter(ec)
      for u,v,w in zip(it,it,it):
       de=(w<<sh)+(v-u);cu=ad[u]
       if _T(cu) is _L:cu.append(de)
       elif cu is None:ad[u]=de
       else:ad[u]=[cu,de]
      ec=None
     else:qe(cn)
    cn=None;c=rd(fd,32768)
    if not c:
     if rem:
      if rem[-1]==10:rem=rem[:-1]
      if rem:cn=_sc(f"[{rem.translate(_t).decode('latin1')}]",0)[0];rem=b"";continue
     break
    if rem:c=rem+c
    j=c.rfind(b"\n")
    if j>0:cn=_sc(f"[{c[:j].translate(_t).decode('latin1')}]",0)[0];rem=c[j+1:]
    elif j==0:rem=c[1:]
    else:rem=c
   us=set(qn[0::2])
 if di_fb is not None:ad,qn,us=di_fb;di_fb=None
 elif nums is not None:
  qn=nums[qs:qs+2*q];us=set(qn[0::2]);mw=max(nums[2:qs:3])
  if mw<=64 and m>=1000 and len(us)<=12:
   ns={};exec(_DI,ns);ns["_r"](nums,b"",None,n,m,q,qs,op,_sc,_t,_p);return
  ad=[None]*n;it=iter(nums[:qs])
  for u,v,w in zip(it,it,it):
   de=(w<<sh)+(v-u);cu=ad[u]
   if _T(cu) is _L:cu.append(de)
   elif cu is None:ad[u]=de
   else:ad[u]=[cu,de]
  nums=None
 from _heapq import heappop,heappush,heappushpop
 IK=(1<<56)<<sh;ns0=len(us)
 if ns0>8:
  ns={};exec(_SP,ns);ns["_r"](qn,n,q,sh,mk,IK,ad,op,_p);return
 ds={}
 for s in us:
  d=[IK]*n;d[s]=s;ds[s]=d;au=ad[s]
  if au is None:continue
  if _T(au) is not _L:ad[s]=[au]
  h=[IK];it=s
  while True:
   u=it&mk
   if it is d[u]:
    pd=None
    for de in ad[u]:
     nd=it+de;v=nd&mk
     if nd<d[v]:
      d[v]=nd;av=ad[v]
      if _T(av) is _L:
       if pd is None:pd=nd
       else:heappush(h,nd)
      elif av is not None:
       nd+=av;v=nd&mk
       if nd<d[v]:
        d[v]=nd;av=ad[v]
        if _T(av) is _L:
         if pd is None:pd=nd
         else:heappush(h,nd)
        elif av is not None:
         st=15
         while True:
          nd+=av;v=nd&mk
          if nd>=d[v]:break
          d[v]=nd;av=ad[v]
          if _T(av) is _L:
           if pd is None:pd=nd
           else:heappush(h,nd)
           break
          if av is None:break
          st-=1
          if st==0:
           ad[v]=[av]
           if pd is None:pd=nd
           else:heappush(h,nd)
           break
    if pd is not None:it=heappushpop(h,pd);continue
   it=heappop(h)
   if it is IK:break
 _s=str;f=_p.open(op,577,420);nq=len(qn);d0=ds[next(iter(us))] if ns0==1 else None
 for i in range(0,nq,4096):
  if d0 is not None:out=("\n".join(["-1" if(x:=d0[t]) is IK else _s(x>>sh) for t in qn[i+1:i+4096:2]])+"\n").encode("latin1")
  else:itq=iter(qn[i:i+4096]);out=("\n".join(["-1" if(x:=ds[s][t]) is IK else _s(x>>sh) for s,t in zip(itq,itq)])+"\n").encode("latin1")
  k=_p.write(f,out)
  if k<len(out):
   mv=memoryview(out)
   while k<len(out):k+=_p.write(f,mv[k:])
 _p.close(f);_p._exit(0)
"""

def _we(p,d):
 f=_p.open(p,577,420);k=_p.write(f,d)
 if k<len(d):
  mv=memoryview(d)
  while k<len(d):k+=_p.write(f,mv[k:])
 _p.close(f);_p._exit(0)

fn=_p.listdir("/input")[0];op="/output/"+fn[:-3]+".out";fd=_p.open("/input/"+fn,0);sz=_p.fstat(fd).st_size
if sz>=4096:
 c0=_p.read(fd,32768)
 while(nl:=c0.find(b"\n"))<0:
  c=_p.read(fd,32768)
  if not c:break
  c0+=c
 n,m,q=map(int,c0[:nl].split())
 if m==0:ns={};exec(_M0,ns);ns["_r"](fd,c0,nl,op,_p,_we)
 rb=None
 if q>=4000 and n>=500:
  tl=_p.pread(fd,2048,max(0,sz-2048)).splitlines()[1:][-64:]
  if len(tl)>=32 and len(set(tl))*2<len(tl):ns={};exec(_SC+_BI,ns);rb=ns["_r"](fd,c0,nl,n,m,op,_p)
 if rb is None and m>=3*n and n>=500:ns={};exec(_SC+_PL,ns);ns["_r"](fd,c0,nl,n,m,q,op,_p,_DI,_SP)
 ns={"_DI":_DI,"_SP":_SP};exec(_SC+_CO,ns);ns["_r"](fd,c0,nl,n,m,q,op,_p,rb)

b=_p.read(fd,sz)
while len(b)<sz:
 c=_p.read(fd,sz-len(b))
 if not c:break
 b+=c
nl=b.find(b"\n");n,m,q=map(int,b[:nl].split())
if m==0:
 t=b[nl+1:].split()
 _we(op,b"\n".join([b"0" if t[i]==t[i+1] else b"-1" for i in range(0,len(t),2)])+b"\n")
a=list(map(int,b[nl+1:].split()));qs=3*m;g=[[] for _ in range(n)]
for i in range(0,qs,3):g[a[i]].append((a[i+1],a[i+2]))
INF=1<<60;ch={};r=[]
for i in range(qs,qs+2*q,2):
 s,dst=a[i],a[i+1];ds=ch.get(s)
 if ds is None:
  ds=[INF]*n;ds[s]=0;ac={s} if g[s] else()
  while ac:
   u=min(ac,key=ds.__getitem__);ac.remove(u);du=ds[u]
   for v,w in g[u]:
    nd=du+w
    if nd<ds[v]:
     ds[v]=nd
     if g[v]:ac.add(v)
  ch[s]=ds
 d=ds[dst];r.append("-1" if d is INF else str(d))
r.append("");_we(op,"\n".join(r).encode("latin1"))
