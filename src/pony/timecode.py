"""Shared optical protocol; no hardware dependencies."""
import math
def bits_for(n):
    if type(n) is not int or not 0 <= n <= 255:
        raise ValueError("token must be one byte")
    v=n<<4
    for k in range(11,3,-1):
        if v & (1<<k): v ^= 0x13<<(k-4)
    return [((n<<4 | v)>>k)&1 for k in range(11,-1,-1)]
def plan(n):
    p=[(0,1.5),(1,2.2),(0,.8)]
    for b in bits_for(n): p.extend([(1,1.25 if b else .65),(0,.8)])
    return p+[(1,2.2),(0,1.5)]
def decode(samples):
    # samples are monotonic nanoseconds, optical scalar; no command timestamps.
    if len(samples)<30: return {'valid':False,'reason':'insufficient frames'}
    if any(not math.isfinite(v) or type(t) is not int for t, v in samples):
        return {'valid': False, 'reason': 'invalid samples'}
    if any(b[0] <= a[0] for a, b in zip(samples, samples[1:])):
        return {'valid': False, 'reason': 'timestamps must increase'}
    vals=sorted(v for _,v in samples)
    low=vals[len(vals)//10]; high=vals[len(vals)*9//10]
    span=high-low
    if span<3: return {'valid':False,'reason':'insufficient contrast','contrast':span}
    on=False; start=None; pulses=[]; prior=samples[0][0]
    for t,v in samples:
        if not on and v>=low+.65*span: on=True;start=[prior,t]
        elif on and v<=low+.35*span:
            if (t-start[1])/1e9>=.25:
                pulses.append({'rise_ns':start,'fall_ns':[prior,t],
                    'width_s':(prior+t-sum(start))/2e9})
            on=False
        prior=t
    result={'valid':False,'contrast':span,'pulses':pulses}
    if len(pulses)!=14: return dict(result,reason='expected 14 complete pulses')
    w=[p['width_s'] for p in pulses]
    if not all(1.75<x<2.65 for x in (w[0],w[-1])): return dict(result,reason='sync width')
    if not all(.4<x<.9 or 1.05<x<1.5 for x in w[1:-1]): return dict(result,reason='ambiguous data width')
    b=[int(x>1) for x in w[1:-1]]
    value=sum(v<<(7-i) for i,v in enumerate(b[:8]))
    if b!=bits_for(value): return dict(result,reason='CRC mismatch',decoded=value)
    return dict(result,valid=True,decoded=value)
