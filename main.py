import posix as _p

_M0 = r'''
def _run_m0(fd, c0, nl, op, _p, _we):
    cs = [c0[nl + 1:]]
    while c := _p.read(fd, 65536):
        cs.append(c)
    t = b"".join(cs).split()
    r = [b"0" if t[i] == t[i + 1] else b"-1" for i in range(0, len(t), 2)]
    r.append(b"")
    _we(op, b"\n".join(r))
'''

_BIDIR = r'''
def _run_bidir(fd, c0, n, m, op, _SCAN, _p, _we):
    from _heapq import heappop, heappush
    cs = [c0]
    while c := _p.read(fd, 65536):
        cs.append(c)
    raw = b"".join(cs)
    lines = raw.splitlines()
    qlines = lines[1 + m:]
    uniq_q = list(set(qlines))
    if len(uniq_q) > 64:
        return raw
    edge_bytes = b",".join(lines[1 : 1 + m]).replace(b" ", b",")
    enums = _SCAN(f"[{edge_bytes.decode('latin1')}]", 0)[0]
    shift = (n - 1).bit_length() or 1
    mask = (1 << shift) - 1
    fadj = [[] for _ in range(n)]
    radj = [[] for _ in range(n)]
    it = iter(enums)
    for u, v, w in zip(it, it, it):
        wsh = w << shift
        fadj[u].append(wsh + (v - u))
        radj[v].append(wsh + (u - v))
    INF_K = (1 << 56) << shift
    df = [INF_K] * n
    dr = [INF_K] * n
    ans_map = {}
    for ql in uniq_q:
        sp = ql.find(b" ")
        s = int(ql[:sp])
        t = int(ql[sp + 1:])
        if s == t:
            ans_map[ql] = b"0"
            continue
        if not fadj[s] or not radj[t]:
            ans_map[ql] = b"-1"
            continue
        df[s] = s
        dr[t] = t
        tf = [s]
        tr = [t]
        tf_app = tf.append
        tr_app = tr.append
        hf = [s]
        hr = [t]
        best = INF_K
        while hf and hr:
            f0 = hf[0]
            r0 = hr[0]
            if (f0 - (f0 & mask)) + (r0 - (r0 & mask)) >= best:
                break
            if len(hf) <= len(hr):
                item = heappop(hf)
                u = item & mask
                if item != df[u]:
                    continue
                for de in fadj[u]:
                    nd = item + de
                    v = nd & mask
                    dv = df[v]
                    if nd < dv:
                        if dv is INF_K:
                            tf_app(v)
                        df[v] = nd
                        if fadj[v]:
                            heappush(hf, nd)
                        rv = dr[v]
                        if rv is not INF_K:
                            cand = (nd - v) + (rv - v)
                            if cand < best:
                                best = cand
            else:
                item = heappop(hr)
                u = item & mask
                if item != dr[u]:
                    continue
                for de in radj[u]:
                    nd = item + de
                    v = nd & mask
                    dv = dr[v]
                    if nd < dv:
                        if dv is INF_K:
                            tr_app(v)
                        dr[v] = nd
                        if radj[v]:
                            heappush(hr, nd)
                        fv = df[v]
                        if fv is not INF_K:
                            cand = (fv - v) + (nd - v)
                            if cand < best:
                                best = cand
        ans_map[ql] = b"-1" if best is INF_K else str(best >> shift).encode("latin1")
        for u in tf:
            df[u] = INF_K
        for u in tr:
            dr[u] = INF_K
    _we(op, b"\n".join(map(ans_map.__getitem__, qlines)) + b"\n")
'''

_DIAL = r'''
def _run_dial_collect(cn, rem, fd, n, m, q, qs, op, _scan, _tr, _p, _we):
    from itertools import islice
    nums = cn
    if fd is not None:
        ext = nums.extend
        _read = _p.read
        while True:
            c = _read(fd, 65536)
            if not c:
                break
            if rem:
                c = rem + c
            j = c.rfind(b"\n")
            if j > 0:
                ext(_scan(f"[{c[:j].translate(_tr).decode('latin1')}]", 0)[0])
                rem = c[j + 1:]
            elif j == 0:
                rem = c[1:]
            else:
                rem = c
        if rem:
            if rem[-1] == 10:
                rem = rem[:-1]
            if rem:
                ext(_scan(f"[{rem.translate(_tr).decode('latin1')}]", 0)[0])
    qend = qs + 2 * q
    uniq_srcs = set(islice(nums, qs, qend, 2))
    max_w = max(islice(nums, 2, qs, 3))
    if max_w > 64 or len(uniq_srcs) > 12:
        return nums
    adj = [[] for _ in range(n)]
    it = iter(nums)
    for u, v, w in islice(zip(it, it, it), m):
        adj[u].append((v, w))
    INF = (n - 1) * max_w + 1
    B = 1 << max_w.bit_length() if max_w > 0 else 1
    bmask = B - 1
    dists = [None] * n
    for s in uniq_srcs:
        dist = [INF] * n
        dist[s] = 0
        dists[s] = dist
        if not adj[s]:
            continue
        buckets = [[] for _ in range(B)]
        b_app = [b.append for b in buckets]
        buckets[0].append(s)
        in_b = 1
        cur_d = 0
        idx = 0
        while in_b:
            b = buckets[idx]
            while not b:
                cur_d += 1
                idx = (idx + 1) & bmask
                b = buckets[idx]
            in_b -= len(b)
            b_pop = b.pop
            cur_app = b.append
            while b:
                u = b_pop()
                if dist[u] != cur_d:
                    continue
                for v, w in adj[u]:
                    nd = cur_d + w
                    if nd < dist[v]:
                        dist[v] = nd
                        if adj[v]:
                            if w == 0:
                                cur_app(v)
                            else:
                                b_app[(idx + w) & bmask](v)
                                in_b += 1
    _str = str
    res = ["-1" if (d := dists[s][t]) is INF else _str(d) for s, t in zip(nums[qs:qend:2], nums[qs + 1:qend:2])]
    res.append("")
    _we(op, "\n".join(res).encode("latin1"))
'''

_SPARSE = r'''
def _run_sparse(qnums, n, q, shift, mask, INF_K, adj, op, _we):
    from _heapq import heappop, heappush, heappushpop
    by_src = {}
    qi = 0
    it_q = iter(qnums)
    for s, t in zip(it_q, it_q):
        g = by_src.get(s)
        if g is None:
            by_src[s] = [t, qi]
        else:
            g.append(t)
            g.append(qi)
        qi += 1
    _type = type
    _list = list
    _str = str
    ans = ["-1"] * q
    STRIDE = INF_K
    base_k = (len(by_src) + 2) * STRIDE
    dist = [base_k] * n
    for s, g in by_src.items():
        aus = adj[s]
        if aus is None:
            for k in range(0, len(g), 2):
                if g[k] == s:
                    ans[g[k + 1]] = "0"
            continue
        if _type(aus) is not _list:
            adj[s] = [aus]
        limit = base_k
        base_k -= STRIDE
        s0 = base_k | s
        dist[s] = s0
        h = []
        item = s0
        while True:
            u = item & mask
            if item == dist[u]:
                pend = None
                for de in adj[u]:
                    nd = item + de
                    v = nd & mask
                    if nd < dist[v]:
                        dist[v] = nd
                        av = adj[v]
                        if _type(av) is _list:
                            if pend is None:
                                pend = nd
                            else:
                                heappush(h, nd)
                        elif av is not None:
                            nd += av
                            v = nd & mask
                            if nd < dist[v]:
                                dist[v] = nd
                                av = adj[v]
                                if _type(av) is _list:
                                    if pend is None:
                                        pend = nd
                                    else:
                                        heappush(h, nd)
                                elif av is not None:
                                    steps = 15
                                    while True:
                                        nd += av
                                        v = nd & mask
                                        if nd >= dist[v]:
                                            break
                                        dist[v] = nd
                                        av = adj[v]
                                        if _type(av) is _list:
                                            if pend is None:
                                                pend = nd
                                            else:
                                                heappush(h, nd)
                                            break
                                        if av is None:
                                            break
                                        steps -= 1
                                        if steps == 0:
                                            adj[v] = [av]
                                            if pend is None:
                                                pend = nd
                                            else:
                                                heappush(h, nd)
                                            break
                if pend is not None:
                    item = heappushpop(h, pend) if h else pend
                    continue
            if not h:
                break
            item = heappop(h)
        for k in range(0, len(g), 2):
            dt = dist[g[k]]
            if dt < limit:
                ans[g[k + 1]] = _str((dt - base_k) >> shift)
    ans.append("")
    _we(op, "\n".join(ans).encode("latin1"))
'''

_CORE = r'''
import gc
import _json
from itertools import islice

gc.disable()

class _C:
    strict = False
    object_hook = None
    object_pairs_hook = None
    parse_float = float
    parse_int = int
    parse_constant = None
    parse_string = _json.scanstring
    parse_array = None
    parse_object = None
    memo = {}

_SCAN = _json.make_scanner(_C())
_TR = bytes.maketrans(b" \n", b",,")

def _solve_core(fd, sz, c0, nl, n, m, q, op, _p, _we):
    nums = None
    if q >= 4000 and n >= 500:
        tail = _p.pread(fd, 4096, max(0, sz - 4096)).splitlines()[1:][-64:]
        if len(tail) >= 32 and len(set(tail)) * 2 < len(tail):
            ns = {}
            exec(_BIDIR, ns)
            raw_fb = ns["_run_bidir"](fd, c0, n, m, op, _SCAN, _p, _we)
            body = raw_fb[nl + 1:]
            if body[-1] == 10:
                nums = _SCAN(f"[{body.translate(_TR).decode('latin1')}0]", 0)[0]
                nums.pop()
            else:
                nums = _SCAN(f"[{body.translate(_TR).decode('latin1')}]", 0)[0]

    shift = (n - 1).bit_length() or 1
    mask = (1 << shift) - 1
    _type = type
    _list = list
    _scan = _SCAN
    _tr = _TR
    qs = 3 * m
    adj = [None] * n

    if nums is None:
        _read = _p.read
        rem = c0[nl + 1:]
        while (j := rem.rfind(b"\n")) <= 0:
            c = _read(fd, 32768)
            if not c:
                break
            rem += c
        if j > 0:
            cn = _scan(f"[{rem[:j].translate(_tr).decode('latin1')}]", 0)[0]
            rem = rem[j + 1:]
        else:
            if rem and rem[-1] == 10:
                rem = rem[:-1]
            cn = _scan(f"[{rem.translate(_tr).decode('latin1')}]", 0)[0] if rem else []
            rem = b""

        first_e = min(len(cn), qs)
        sample_max = max(islice(cn, 2, min(first_e, 194), 3)) if first_e >= 3 else 0
        if sample_max <= 64 and m >= 1000:
            ns = {}
            exec(_DIAL, ns)
            nums = ns["_run_dial_collect"](cn, rem, fd, n, m, q, qs, op, _scan, _tr, _p, _we)
        else:
            qnums = []
            qext = qnums.extend
            rem_e = qs
            max_w = sample_max
            track_mw = sample_max <= 1000000000
            while True:
                if cn:
                    if rem_e > 0:
                        lc = len(cn)
                        it = iter(cn)
                        if rem_e >= lc:
                            if track_mw:
                                cmw = max(islice(cn, 2, lc, 3))
                                if cmw > max_w:
                                    max_w = cmw
                                    if max_w > 1000000000:
                                        track_mw = False
                            for u, v, w in zip(it, it, it):
                                de = (w << shift) + (v - u)
                                cur = adj[u]
                                if cur is None:
                                    adj[u] = de
                                elif _type(cur) is _list:
                                    cur.append(de)
                                else:
                                    adj[u] = [cur, de]
                            rem_e -= lc
                        else:
                            if track_mw:
                                cmw = max(islice(cn, 2, rem_e, 3))
                                if cmw > max_w:
                                    max_w = cmw
                                    if max_w > 1000000000:
                                        track_mw = False
                            for u, v, w in islice(zip(it, it, it), rem_e // 3):
                                de = (w << shift) + (v - u)
                                cur = adj[u]
                                if cur is None:
                                    adj[u] = de
                                elif _type(cur) is _list:
                                    cur.append(de)
                                else:
                                    adj[u] = [cur, de]
                            rem_e = 0
                            qext(it)
                    else:
                        qext(cn)
                c = _read(fd, 32768)
                if not c:
                    if rem:
                        if rem[-1] == 10:
                            rem = rem[:-1]
                        if rem:
                            cn = _scan(f"[{rem.translate(_tr).decode('latin1')}]", 0)[0]
                            rem = b""
                            continue
                    break
                if rem:
                    c = rem + c
                j = c.rfind(b"\n")
                if j > 0:
                    cn = _scan(f"[{c[:j].translate(_tr).decode('latin1')}]", 0)[0]
                    rem = c[j + 1:]
                elif j == 0:
                    cn = None
                    rem = c[1:]
                else:
                    cn = None
                    rem = c
            uniq_srcs = set(qnums[0::2])
            INF_D = (n - 1) * max_w + 1 if track_mw else (1 << 56)

    if nums is not None:
        qend = qs + 2 * q
        qnums = nums[qs:qend]
        uniq_srcs = set(qnums[0::2])
        max_w = max(islice(nums, 2, qs, 3))
        if max_w <= 64 and m >= 1000 and len(uniq_srcs) <= 12:
            ns = {}
            exec(_DIAL, ns)
            ns["_run_dial_collect"](nums, b"", None, n, m, q, qs, op, _scan, _tr, _p, _we)
            return
        INF_D = (n - 1) * max_w + 1 if max_w <= 1000000000 else (1 << 56)
        it = iter(nums)
        for u, v, w in islice(zip(it, it, it), m):
            de = (w << shift) + (v - u)
            cur = adj[u]
            if cur is None:
                adj[u] = de
            elif _type(cur) is _list:
                cur.append(de)
            else:
                adj[u] = [cur, de]

    from _heapq import heappop, heappush, heappushpop

    INF_K = INF_D << shift
    n_srcs = len(uniq_srcs)

    if n_srcs > 8:
        ns = {}
        exec(_SPARSE, ns)
        ns["_run_sparse"](qnums, n, q, shift, mask, INF_K, adj, op, _we)
        return

    dists = [None] * n
    for s in uniq_srcs:
        dist = [INF_K] * n
        dist[s] = s
        dists[s] = dist
        aus = adj[s]
        if aus is None:
            continue
        if _type(aus) is not _list:
            adj[s] = [aus]
        h = []
        item = s
        while True:
            u = item & mask
            if item == dist[u]:
                pend = None
                for de in adj[u]:
                    nd = item + de
                    v = nd & mask
                    if nd < dist[v]:
                        dist[v] = nd
                        av = adj[v]
                        if _type(av) is _list:
                            if pend is None:
                                pend = nd
                            else:
                                heappush(h, nd)
                        elif av is not None:
                            nd += av
                            v = nd & mask
                            if nd < dist[v]:
                                dist[v] = nd
                                av = adj[v]
                                if _type(av) is _list:
                                    if pend is None:
                                        pend = nd
                                    else:
                                        heappush(h, nd)
                                elif av is not None:
                                    steps = 15
                                    while True:
                                        nd += av
                                        v = nd & mask
                                        if nd >= dist[v]:
                                            break
                                        dist[v] = nd
                                        av = adj[v]
                                        if _type(av) is _list:
                                            if pend is None:
                                                pend = nd
                                            else:
                                                heappush(h, nd)
                                            break
                                        if av is None:
                                            break
                                        steps -= 1
                                        if steps == 0:
                                            adj[v] = [av]
                                            if pend is None:
                                                pend = nd
                                            else:
                                                heappush(h, nd)
                                            break
                if pend is not None:
                    item = heappushpop(h, pend) if h else pend
                    continue
            if not h:
                break
            item = heappop(h)

    _str = str
    if n_srcs == 1:
        d0 = dists[next(iter(uniq_srcs))]
        res = ["-1" if (d := d0[t]) is INF_K else _str(d >> shift) for t in qnums[1::2]]
    else:
        res = ["-1" if (d := dists[s][t]) is INF_K else _str(d >> shift) for s, t in zip(qnums[0::2], qnums[1::2])]
    res.append("")
    _we(op, "\n".join(res).encode("latin1"))
'''


def _we(p, d):
    f = _p.open(p, 577, 420)
    k = _p.write(f, d)
    if k < len(d):
        mv = memoryview(d)
        while k < len(d):
            k += _p.write(f, mv[k:])
    _p.close(f)
    # Skip Py_FinalizeEx teardown after closing output fd
    _p._exit(0)


fn = _p.listdir("/input")[0]
op = "/output/" + fn[:-3] + ".out"
fd = _p.open("/input/" + fn, 0)
sz = _p.fstat(fd).st_size
if sz >= 4096:
    c0 = _p.read(fd, 32768)
    while (nl := c0.find(b"\n")) < 0:
        c = _p.read(fd, 32768)
        if not c:
            break
        c0 += c
    n, m, q = map(int, c0[:nl].split())
    if m == 0:
        ns = {}
        exec(_M0, ns)
        ns["_run_m0"](fd, c0, nl, op, _p, _we)
    ns = {"_BIDIR": _BIDIR, "_DIAL": _DIAL, "_SPARSE": _SPARSE}
    exec(_CORE, ns)
    ns["_solve_core"](fd, sz, c0, nl, n, m, q, op, _p, _we)

b = _p.read(fd, sz)
while len(b) < sz:
    c = _p.read(fd, sz - len(b))
    if not c:
        break
    b += c
nl = b.find(b"\n")
n, m, q = map(int, b[:nl].split())
if m == 0:
    t = b[nl + 1:].split()
    _we(op, b"\n".join([b"0" if t[i] == t[i + 1] else b"-1" for i in range(0, len(t), 2)]) + b"\n")
a = list(map(int, b[nl + 1:].split()))
qs = 3 * m
g = [[] for _ in range(n)]
for i in range(0, qs, 3):
    g[a[i]].append((a[i + 1], a[i + 2]))
INF = 1 << 60
ch = {}
r = []
for i in range(qs, qs + 2 * q, 2):
    s, dst = a[i], a[i + 1]
    ds = ch.get(s)
    if ds is None:
        ds = [INF] * n
        ds[s] = 0
        ac = {s} if g[s] else ()
        while ac:
            u = min(ac, key=ds.__getitem__)
            ac.remove(u)
            du = ds[u]
            for v, w in g[u]:
                nd = du + w
                if nd < ds[v]:
                    ds[v] = nd
                    if g[v]:
                        ac.add(v)
        ch[s] = ds
    d = ds[dst]
    r.append("-1" if d is INF else str(d))
r.append("")
_we(op, "\n".join(r).encode("latin1"))
