def _r(fd,c0,nl,n,m,q,op,_p,bp,_S,_tr):
 sh=(n-1).bit_length() or 1;mk=(1<<sh)-1;_sc=_S;_t=_tr;qs=3*m;rd=_p.read;rem=c0[nl+1:];c0=None
 while(j:=rem.rfind(b"\n"))<=0:
  c=rd(fd,24576)
  if not c:break
  rem+=c
 if j>0:cn=_sc(f"[{rem[:j].translate(_t).decode('latin1')}]",0)[0];rem=rem[j+1:]
 else:
  if rem and rem[-1]==10:rem=rem[:-1]
  cn=_sc(f"[{rem.translate(_t).decode('latin1')}]",0)[0] if rem else[];rem=b""
 fe=min(len(cn),qs);sm=max(cn[2:min(fe,194):3]) if fe>=3 else 0;di_fb=None
 if sm<=64 and m>=1000:
  f=_p.open(bp+"di.py",0);s=b""
  while c:=_p.read(f,65536):s+=c
  _p.close(f);ns={};exec(s,ns);di_fb=ns["_r"](cn,rem,fd,n,m,q,qs,op,_sc,_t,_p)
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
   cn=None;c=rd(fd,24576)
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
  ad2=[a if a else None for a in ad];ad=None;f=_p.open(bp+"sp.py",0);s=b""
  while c:=_p.read(f,65536):s+=c
  _p.close(f);ns={};exec(s,ns);ns["_r"](qn,n,q,sh,mk,IK,ad2,op,_p);return
 from _heapq import heappop,heappush,heappushpop
 ds={};nz=all(ad)
 for s in us:
  d=[IK]*n;d[s]=s;ds[s]=d
  if not ad[s]:continue
  h=[];it=s
  try:
   if nz:
    while True:
     u=it&mk
     if it is d[u]:
      pd=None
      for de in ad[u]:
       nd=it+de;v=nd&mk
       if nd<d[v]:
        d[v]=nd
        if pd is None:pd=nd
        else:heappush(h,nd)
      if pd is not None:it=heappushpop(h,pd);continue
     it=heappop(h)
   else:
    while True:
     u=it&mk
     if it is d[u]:
      pd=None
      for de in ad[u]:
       nd=it+de;v=nd&mk
       if nd<d[v]:
        d[v]=nd
        if ad[v]:
         if pd is None:pd=nd
         else:heappush(h,nd)
      if pd is not None:it=heappushpop(h,pd);continue
     it=heappop(h)
  except IndexError:pass
 _s=str;f=_p.open(op,577,420);nq=len(qn);d0=ds[next(iter(us))] if ns0==1 else None
 for i in range(0,nq,4096):
  if d0 is not None:out=("\n".join(["-1" if(x:=d0[t]) is IK else _s(x>>sh) for t in qn[i+1:i+4096:2]])+"\n").encode()
  else:itq=iter(qn[i:i+4096]);out=("\n".join(["-1" if(x:=ds[s][t]) is IK else _s(x>>sh) for s,t in zip(itq,itq)])+"\n").encode()
  k=_p.write(f,out)
  while k<len(out):k+=_p.write(f,out[k:])
 _p.close(f);_p._exit(0)
