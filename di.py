def _r(cn,rem,fd,n,m,q,qs,op,_S,_tr,_p):
 sh=(n-1).bit_length() or 1;bs=1<<sh;mk=bs-1;ad=[[] for _ in range(n)];qn=[];qe=qn.extend;re=qs;mw=0;ok=True;rd=_p.read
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
  cn=None;c=rd(fd,24576)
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
  if d0 is not None:out=("\n".join(["-1" if(x:=d0[t]) is INF else _s(x) for t in qn[i+1:i+4096:2]])+"\n").encode()
  else:itq=iter(qn[i:i+4096]);out=("\n".join(["-1" if(x:=ds[s][t]) is INF else _s(x) for s,t in zip(itq,itq)])+"\n").encode()
  k=_p.write(f,out)
  while k<len(out):k+=_p.write(f,out[k:])
 _p.close(f);_p._exit(0)
