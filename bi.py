def _r(fd,c0,nl,n,m,sz,op,_p,_S,_tr):
 from _heapq import heappop,heappush
 cs=[c0];got=len(c0)
 while c:=_p.read(fd,max(65536,sz-got)):cs.append(c);got+=len(c)
 raw=cs[0] if len(cs)==1 else (cs[0]+cs[1] if len(cs)==2 else b"".join(cs));cs=None;c0=None
 lo,hi=nl+1,len(raw)
 while lo<hi:
  mid=(lo+hi)>>1
  if raw.count(b"\n",nl+1,mid)<m:lo=mid+1
  else:hi=mid
 rl=len(raw)
 while rl>lo and raw[rl-1]==10:rl-=1
 id_of={};uq=[];g_id=id_of.__getitem__;qcs=[];qp=lo
 while qp<rl:
  qe=qp+32768
  if qe<rl:
   qj=raw.rfind(b"\n",qp,qe)
   if qj<=qp:qj=raw.find(b"\n",qe)
   if qj<0:qj=rl
  else:qj=rl
  if qj>qp:
   ls=raw[qp:qj].split(b"\n")
   try:qcs.append(bytes(map(g_id,ls)))
   except KeyError:
    ck=bytearray()
    for x in ls:
     k=id_of.get(x)
     if k is None:
      k=len(uq)
      if k==64:return
      id_of[x]=k;uq.append(x)
     ck.append(k)
    qcs.append(bytes(ck))
  qp=qj+1
 sh=(n-1).bit_length() or 1;mk=(1<<sh)-1;_I=int
 fa=[[] for _ in range(n)];ra=[[] for _ in range(n)];ep=nl+1;el=lo-1
 while ep<el:
  ee=ep+24576
  if ee<el:
   ej=raw.rfind(b"\n",ep,ee)
   if ej<=ep:ej=raw.find(b"\n",ee)
   if ej<0:ej=el
  else:ej=el
  if ej>ep:
   en=_S(f"[{raw[ep:ej].translate(_tr).decode()}]",0)[0];it=iter(en)
   for u,v,w in zip(it,it,it):
    if u!=v:ws=w<<sh;fa[u].append(ws|v);ra[v].append(ws|u)
   en=None
  ep=ej+1
 raw=None;IK=(1<<56)<<sh;df=[IK]*n;dr=[IK]*n;av=[]
 for x in uq:
  sp=x.find(b" ");s=_I(x[:sp]);t=_I(x[sp+1:])
  if s==t:av.append(b"0");continue
  if not fa[s] or not ra[t]:av.append(b"-1");continue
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
  av.append(b"-1" if bs is IK else str(bs>>sh).encode())
  for u in tf:df[u]=IK
  for u in tr:dr[u]=IK
 f=_p.open(op,577,420);g=av.__getitem__
 for ck in qcs:
  out=b"\n".join(map(g,ck))+b"\n";k=_p.write(f,out)
  while k<len(out):k+=_p.write(f,out[k:])
 _p.close(f);_p._exit(0)
