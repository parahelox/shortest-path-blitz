op="/output/"+fn[:-3]+".out";bp=__file__[:-7];c0=b;b=None
while(nl:=c0.find(b"\n"))<0 and(c:=_p.read(fd,32768)):c0+=c
n,m,q=map(int,c0[:nl].split())
if m==0:
 cs=[c0[nl+1:]]
 while c:=_p.read(fd,65536):cs.append(c)
 t=b"".join(cs).split();d=b"\n".join([b"0" if t[i]==t[i+1] else b"-1" for i in range(0,len(t),2)])+b"\n"
 f=_p.open(op,577,420);k=0
 while k<len(d):k+=_p.write(f,d[k:])
 _p.close(f);_p._exit(0)
import gc,_json
gc.disable()
class _C:
 strict=False;object_hook=None;object_pairs_hook=None;parse_float=float;parse_int=int
 parse_constant=None;parse_string=_json.scanstring;parse_array=None;parse_object=None;memo={}
_S=_json.make_scanner(_C());_tr=bytes.maketrans(b" \n",b",,")
if q>=4000 and n>=500:
 sz=_p.lseek(fd,0,2);_p.lseek(fd,len(c0),0);tl=_p.pread(fd,2048,max(0,sz-2048)).splitlines()[1:][-64:]
 if len(tl)>=32 and len(set(tl))*2<len(tl):
  f=_p.open(bp+"bi.py",0);s=b""
  while c:=_p.read(f,65536):s+=c
  _p.close(f);ns={};exec(s,ns);ns["_r"](fd,c0,nl,n,m,sz,op,_p,_S,_tr);_p.lseek(fd,len(c0),0)
nm="pl.py" if m>=3*n and n>=500 else "co.py"
f=_p.open(bp+nm,0);s=b""
while c:=_p.read(f,65536):s+=c
_p.close(f);ns={};exec(s,ns);ns["_r"](fd,c0,nl,n,m,q,op,_p,bp,_S,_tr)
