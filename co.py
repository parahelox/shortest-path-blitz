def _r(fd,c0,nl,n,m,q,op,_p,bp,_S,_tr):
 sh=(n-1).bit_length() or 1;mk=(1<<sh)-1;_T=type;_L=list;_sc=_S;_t=_tr;qs=3*m;rd=_p.read;rem=c0[nl+1:];c0=None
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
 if di_fb is not None:ad,qn,us=di_fb;di_fb=None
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
 from _heapq import heappop,heappush,heappushpop
 IK=(1<<56)<<sh;ns0=len(us)
 if ns0>8:
  f=_p.open(bp+"sp.py",0);s=b""
  while c:=_p.read(f,65536):s+=c
  _p.close(f);ns={};exec(s,ns);ns["_r"](qn,n,q,sh,mk,IK,ad,op,_p);return
 ds={}
 for s in us:
  d=[IK]*n;d[s]=s;ds[s]=d;au=ad[s]
  if au is None:continue
  if _T(au) is not _L:ad[s]=[au]
  h=[];it=s
  try:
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
          st=64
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
  except IndexError:pass
 _s=str;f=_p.open(op,577,420);nq=len(qn);d0=ds[next(iter(us))] if ns0==1 else None
 for i in range(0,nq,4096):
  if d0 is not None:out=("\n".join(["-1" if(x:=d0[t]) is IK else _s(x>>sh) for t in qn[i+1:i+4096:2]])+"\n").encode()
  else:itq=iter(qn[i:i+4096]);out=("\n".join(["-1" if(x:=ds[s][t]) is IK else _s(x>>sh) for s,t in zip(itq,itq)])+"\n").encode()
  k=_p.write(f,out)
  while k<len(out):k+=_p.write(f,out[k:])
 _p.close(f);_p._exit(0)
