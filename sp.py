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
  lm=bk;bk-=ST;s0=bk|s;d[s]=s0;h=[];it=s0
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
  for k in range(0,len(g),2):
   dt=d[g[k]]
   if dt<lm:ans[g[k+1]]=_s((dt-bk)>>sh)
 f=_p.open(op,577,420)
 for i in range(0,q,2048):
  out=("\n".join(ans[i:i+2048])+"\n").encode();k=_p.write(f,out)
  while k<len(out):k+=_p.write(f,out[k:])
 _p.close(f);_p._exit(0)
