"""Exact finite verification of support and observation claims, no physical simulation."""
from itertools import product

def subsets(n):
    return tuple(range(1 << n))

def sub(mask, allowed):
    return mask & allowed == mask

def antichain(supports):
    return {s for s in supports if not any(t != s and sub(t,s) for t in supports)}

def all_families(items):
    return ([x for i,x in enumerate(items) if family & (1<<i)] for family in range(1<<len(items)))

def adequate(context_partition, protocols, allowed):
    return all(any(sub(support,allowed) and sub(block,success)
                   for support,success in protocols) for block in context_partition)

def policies(context_partition, protocols):
    for choices in product(protocols, repeat=len(context_partition)):
        if all(sub(block,p[1]) for block,p in zip(context_partition,choices)):
            support=0
            for p in choices:support |= p[0]
            yield support

def origin_check():
    n=3; universe=(1 << n)-1
    count=0
    for family in all_families(subsets(n)):
        minimal=antichain(family)
        up=lambda allowed:any(sub(s,allowed) for s in family)
        recovered={s for s in subsets(n) if up(s) and not any(t!=s and sub(t,s) and up(t) for t in subsets(n))}
        assert recovered==minimal
        for boundary in subsets(n):
            other=universe ^ boundary
            internal=up(boundary); external=up(other)
            if family and 0 not in minimal:
                necessary=not internal and not external
                assert necessary==all(s&boundary and s&other for s in minimal)
            if not family:assert not internal and not external
            count+=1
    return count

def observation_check():
    partitions=((3,), (1,2))
    # Three protocols with distinct support: internal, internal, mixed.
    supports=(1,1,3)
    assessments=0
    for successes in product(range(4),repeat=3):
        protocols=list(zip(supports,successes))
        for partition in partitions:
            minimal=antichain(list(policies(partition,protocols)))
            for allowed in range(4):
                ok=adequate(partition,protocols,allowed)
                assert ok==any(sub(s,allowed) for s in minimal)
                # Finer observation and expanded boundary preserve attainable
                # guarantees only because success sets/support/cost are fixed.
                if ok:assert adequate(partitions[1],protocols,allowed)
                for sup in range(4):
                    if ok and sub(allowed,sup):assert adequate(partition,protocols,sup)
                assessments+=1
    example=list(zip(supports,(1,2,3)))
    return assessments, {str(part):sorted(antichain(list(policies(part,example)))) for part in partitions}

if __name__=='__main__':
    import json
    count=origin_check()
    obs,example=observation_check()
    print(json.dumps({'origin_assessments':count,'observation_assessments':obs,'example_minimal_support_masks':example},sort_keys=True))
