import posix as _p

_BIDIR = r'''
def _run_bidir(raw, n, m, out_path, _SCAN, _write_all):
    from _heapq import heappop, heappush
    lines = raw.splitlines()
    qlines = lines[1 + m:]
    uniq_q = list(set(qlines))
    if len(uniq_q) > 64:
        return False
    edge_bytes = b",".join(lines[1 : 1 + m]).replace(b" ", b",")
    enums = _SCAN("[" + edge_bytes.decode("ascii") + "]", 0)[0]
    shift = (n - 1).bit_length() or 1
    mask = (1 << shift) - 1
    fadj = [[] for _ in range(n)]
    radj = [[] for _ in range(n)]
    it = iter(enums)
    for u, v, w in zip(it, it, it):
        wsh = w << shift
        fadj[u].append(wsh + v - u)
        radj[v].append(wsh + u - v)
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
        ans_map[ql] = b"-1" if best is INF_K else str(best >> shift).encode("ascii")
        for u in tf:
            df[u] = INF_K
        for u in tr:
            dr[u] = INF_K
    _write_all(out_path, b"\n".join(map(ans_map.__getitem__, qlines)) + b"\n")
    return True
'''

_DIAL = r'''
def _run_dial(nums, n, m, q, qs, max_w, uniq_srcs, out_path, _write_all):
    from itertools import islice
    adj = [[] for _ in range(n)]
    it = iter(nums)
    next(it); next(it); next(it)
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
    qend = qs + 2 * q
    out = "\n".join([
        "-1" if (d := dists[s][t]) is INF else _str(d)
        for s, t in zip(nums[qs:qend:2], nums[qs + 1:qend:2])
    ]) + "\n"
    _write_all(out_path, out.encode("ascii"))
'''

_SPARSE = r'''
def _run_sparse(nums, n, q, qs, shift, mask, INF_K, adj, out_path, _write_all):
    from _heapq import heappop, heappush
    from itertools import islice
    by_src = {}
    qi = 0
    it_q = islice(nums, qs, qs + 2 * q)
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
        h = [s0]
        while h:
            item = heappop(h)
            u = item & mask
            if item != dist[u]:
                continue
            for de in adj[u]:
                nd = item + de
                v = nd & mask
                if nd < dist[v]:
                    dist[v] = nd
                    av = adj[v]
                    if av is not None:
                        if _type(av) is _list:
                            heappush(h, nd)
                        else:
                            nd += av
                            v = nd & mask
                            if nd < dist[v]:
                                dist[v] = nd
                                av = adj[v]
                                if av is not None:
                                    if _type(av) is _list:
                                        heappush(h, nd)
                                    else:
                                        steps = 23
                                        while True:
                                            nd += av
                                            v = nd & mask
                                            if nd >= dist[v]:
                                                break
                                            dist[v] = nd
                                            av = adj[v]
                                            if av is None:
                                                break
                                            if _type(av) is _list:
                                                heappush(h, nd)
                                                break
                                            steps -= 1
                                            if steps == 0:
                                                adj[v] = [av]
                                                heappush(h, nd)
                                                break
        for k in range(0, len(g), 2):
            dt = dist[g[k]]
            if dt < limit:
                ans[g[k + 1]] = _str((dt - base_k) >> shift)
    _write_all(out_path, ("\n".join(ans) + "\n").encode("ascii"))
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

def _solve_core(raw, n, m, q, out_path, _write_all):
    if q >= 4000 and n >= 500:
        tail = raw[-4096:].splitlines()[-64:]
        if len(tail) >= 32 and len(set(tail)) * 2 < len(tail):
            ns = {}
            exec(_BIDIR, ns)
            if ns["_run_bidir"](raw, n, m, out_path, _SCAN, _write_all):
                return

    if raw[-1] == 10:
        s_json = "[" + raw.translate(_TR).decode("ascii") + "0]"
    else:
        s_json = "[" + raw.translate(_TR).decode("ascii") + "]"
    nums = _SCAN(s_json, 0)[0]

    qs = 3 + 3 * m
    qend = qs + 2 * q
    uniq_srcs = set(islice(nums, qs, qend, 2))
    n_srcs = len(uniq_srcs)

    sample_max = max(islice(nums, 5, min(qs, 197), 3))
    if sample_max <= 1000000000:
        max_w = max(islice(nums, 5, qs, 3))
        if max_w <= 64 and m >= 1000 and n_srcs <= 12:
            ns = {}
            exec(_DIAL, ns)
            ns["_run_dial"](nums, n, m, q, qs, max_w, uniq_srcs, out_path, _write_all)
            return
        INF_D = (n - 1) * max_w + 1
    else:
        INF_D = 1 << 56

    from _heapq import heappop, heappush

    shift = (n - 1).bit_length() or 1
    mask = (1 << shift) - 1
    INF_K = INF_D << shift

    adj = [None] * n
    _type = type
    _list = list
    it = iter(nums)
    next(it); next(it); next(it)
    for u, v, w in islice(zip(it, it, it), m):
        de = (w << shift) + v - u
        cur = adj[u]
        if cur is None:
            adj[u] = de
        elif _type(cur) is _list:
            cur.append(de)
        else:
            adj[u] = [cur, de]

    if n_srcs > 8:
        ns = {}
        exec(_SPARSE, ns)
        ns["_run_sparse"](nums, n, q, qs, shift, mask, INF_K, adj, out_path, _write_all)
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
        h = [s]
        while h:
            item = heappop(h)
            u = item & mask
            if item != dist[u]:
                continue
            for de in adj[u]:
                nd = item + de
                v = nd & mask
                if nd < dist[v]:
                    dist[v] = nd
                    av = adj[v]
                    if av is not None:
                        if _type(av) is _list:
                            heappush(h, nd)
                        else:
                            nd += av
                            v = nd & mask
                            if nd < dist[v]:
                                dist[v] = nd
                                av = adj[v]
                                if av is not None:
                                    if _type(av) is _list:
                                        heappush(h, nd)
                                    else:
                                        steps = 23
                                        while True:
                                            nd += av
                                            v = nd & mask
                                            if nd >= dist[v]:
                                                break
                                            dist[v] = nd
                                            av = adj[v]
                                            if av is None:
                                                break
                                            if _type(av) is _list:
                                                heappush(h, nd)
                                                break
                                            steps -= 1
                                            if steps == 0:
                                                adj[v] = [av]
                                                heappush(h, nd)
                                                break

    _str = str
    out = "\n".join([
        "-1" if (d := dists[s][t]) is INF_K else _str(d >> shift)
        for s, t in zip(nums[qs:qend:2], nums[qs + 1:qend:2])
    ]) + "\n"
    _write_all(out_path, out.encode("ascii"))
'''


def _write_all(path: str, data: bytes) -> None:
    fd = _p.open(path, _p.O_WRONLY | _p.O_CREAT | _p.O_TRUNC, 0o644)
    mv = memoryview(data)
    off = 0
    total = len(data)
    while off < total:
        off += _p.write(fd, mv[off:])
    _p.close(fd)


def _run() -> None:
    in_name = _p.listdir("/input")[0]
    out_path = "/output/" + in_name[:-3] + ".out"
    fd = _p.open("/input/" + in_name, 0)
    b = _p.read(fd, 65536)
    c = _p.read(fd, 65536)
    if c:
        chunks = [b, c]
        while c := _p.read(fd, 65536):
            chunks.append(c)
        raw = b"".join(chunks)
    else:
        raw = b
    _p.close(fd)

    nl = raw.find(b"\n")
    n, m, q = map(int, raw[:nl].split())
    if m == 0:
        toks = raw[nl + 1:].split()
        out = "\n".join(
            ["0" if toks[i] == toks[i + 1] else "-1" for i in range(0, len(toks), 2)]
        ) + "\n"
        _write_all(out_path, out.encode("ascii"))
        return

    if len(raw) < 4096:
        nums = list(map(int, raw[nl + 1:].split()))
        qs = 3 * m
        adj = [[] for _ in range(n)]
        for i in range(0, qs, 3):
            u = nums[i]
            v = nums[i + 1]
            if u != v:
                adj[u].append((v, nums[i + 2]))
        by_src = {}
        qi = 0
        for i in range(qs, qs + 2 * q, 2):
            s = nums[i]
            t = nums[i + 1]
            g = by_src.get(s)
            if g is None:
                by_src[s] = [t, qi]
            else:
                g.append(t)
                g.append(qi)
            qi += 1
        ans = ["-1"] * q
        INF = 1 << 60
        for s, g in by_src.items():
            if not adj[s]:
                for k in range(0, len(g), 2):
                    if g[k] == s:
                        ans[g[k + 1]] = "0"
                continue
            dist = [INF] * n
            dist[s] = 0
            active = {s}
            while active:
                u = min(active, key=dist.__getitem__)
                active.remove(u)
                du = dist[u]
                for v, w in adj[u]:
                    nd = du + w
                    if nd < dist[v]:
                        dist[v] = nd
                        if adj[v]:
                            active.add(v)
            for k in range(0, len(g), 2):
                dt = dist[g[k]]
                if dt != INF:
                    ans[g[k + 1]] = str(dt)
        _write_all(out_path, ("\n".join(ans) + "\n").encode("ascii"))
        return

    ns = {"_BIDIR": _BIDIR, "_DIAL": _DIAL, "_SPARSE": _SPARSE}
    exec(_CORE, ns)
    ns["_solve_core"](raw, n, m, q, out_path, _write_all)


if __name__ == "__main__":
    _run()
