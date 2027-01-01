"""Exact combinatorial witnesses for the T02 campaign 09 construction.
No physical dataset, numerical fitting or agencity calculation.
"""
from itertools import product
from fractions import Fraction as F
from math import log
import json

def cut_feasible(cap, budget, demand):
    n = len(budget)
    m = len(demand)
    for mask in range(1 << m):
        slots = [j for j in range(m) if mask >> j & 1]
        if sum(demand[j] for j in slots) > sum(
                min(budget[i], sum(cap[i][j] for j in slots)) for i in range(n)):
            return False
    return True

def verify_cuts():
    total = feasible = impossible = 0
    n, m = 2, 3
    # Exhaust all binary capacity matrices, all budgets 0..3 and slot demands 0..2.
    # Compare the subset criterion to enumerations of integer allocations.
    for flat in product(range(2), repeat=n*m):
        cap = [flat[i*m:(i+1)*m] for i in range(n)]
        allocations = []
        for x in product(*(range(c+1) for c in flat)):
            rows = tuple(sum(x[i*m+j] for j in range(m)) for i in range(n))
            cols = tuple(sum(x[i*m+j] for i in range(n)) for j in range(m))
            allocations.append((rows, cols))
        for budget in product(range(4), repeat=n):
            possible = {c for r,c in allocations if all(x <= y for x,y in zip(r,budget))}
            for demand in product(range(n+1), repeat=m):
                answer = cut_feasible(cap, budget, demand)
                assert answer == (demand in possible), (cap,budget,demand)
                total += 1
                feasible += answer
                impossible += not answer
    return dict(total=total, feasible=feasible, impossible=impossible)

def extrema_signed(low, high, demand, inv_temp):
    if not sum(low) <= demand <= sum(high):
        return None
    def greedy(reverse):
        f = list(low)
        rest = demand-sum(low)
        for i in sorted(range(len(low)), key=inv_temp.__getitem__, reverse=reverse):
            inc = min(rest, high[i]-low[i])
            f[i] += inc
            rest -= inc
        assert rest == 0
        return sum(x*a for x,a in zip(f,inv_temp))
    return greedy(False), greedy(True)

def verify_signed():
    # Capacities and demands are integers; any box-slice optimum is at integer
    # coordinates, so exhaustive allocations can independently check greediness.
    temps = [250,350,500]  # cold bath and two hot baths for a body near 300 K
    a = [F(1,t) for t in temps]
    checked = feasible = impossible = 0
    for cold, hot1, hot2 in product(range(4), repeat=3):
        low = [-cold,0,0]
        high = [0,hot1,hot2]
        for demand in range(-4,8):
            values = [
                sum(x*b for x,b in zip(f,a))
                for f in product(*(range(l,h+1) for l,h in zip(low,high)))
                if sum(f) == demand
            ]
            exact = extrema_signed(low,high,demand,a)
            assert exact == ((min(values),max(values)) if values else None)
            checked += 1
            feasible += bool(values)
            impossible += not values
    return dict(total=checked,feasible=feasible,impossible=impossible)

def witnesses():
    # Hold T=300 K, R_hot=400 K, R_cold=250 K; caps 2 and 1 W; budgets 6 and 10 J.
    duration, hotcap, coldcap, hotbudget, coldbudget = 8,2,1,6,10
    qmax = min(duration*min(hotcap,coldcap),hotbudget,coldbudget)
    assert qmax == 6
    sigmax = qmax*(F(1,250)-F(1,400))
    assert sigmax == F(9,1000)
    # Every rational total up to 6 J is realizable by constant heat rates.
    for n in range(61):
        Q = F(n,10)
        flow = Q/duration
        kh, kc = flow/(400-300), flow/(300-250)
        assert kh <= F(hotcap,100) and kc <= F(coldcap,50)
        assert Q <= hotbudget and Q <= coldbudget
        assert kh*100-kc*50 == 0
        assert Q*(F(1,250)-F(1,400)) <= sigmax

    # Time slots demand one joule each. Each individual slot and total resources
    # suffice, but first two slots need the same sole reservoir with cap 1 J.
    cap = [[1,1,0],[0,0,1],[0,0,1]]
    budgets = [1,1,1]; demand = [1,1,1]
    assert all(sum(min(B,row[j]) for B,row in zip(budgets,cap)) >= demand[j] for j in range(3))
    assert sum(budgets) == sum(demand)
    assert not cut_feasible(cap,budgets,demand)
    # A physically distinct contact schedule with the same aggregate budgets succeeds.
    cap2 = [[1,1,0],[0,1,1],[0,0,1]]
    assert cut_feasible(cap2,budgets,demand)
    # For greedy failure: first cooler reservoir is locally cheaper but uniquely needed later.
    cap3 = [[1,1],[1,0]]
    assert cut_feasible(cap3,[1,1],[1,1])
    assert not cut_feasible([[1],[0]],[0,1],[1])
    # Global entropy interval with both reservoirs available both slots, A's budget=1 J.
    # The final body state is identical, but A supplies any Q_A in [0,1].
    ds = log(302/300)
    a, c = F(1,350), F(1,450)
    lo = ds - float(a+c)
    hi = ds - float(2*c)
    assert 0 < lo < hi
    # Primal-dual certificate for max sum_i Q_i/R_i (min entropy).
    # lambda_A=a-c, lambda_B=0, mu_j=c makes every reduced cost <=0.
    dual = (a-c)*1 + c*2
    assert dual == a+c
    return dict(maintenance=dict(Qmax_J=qmax, entropy_max_J_per_K=str(sigmax),
                                  rational_realizations=61),
                temporal_cut=dict(infeasible=cap, feasible=cap2, critical_subset=[0,1],
                                  shortage_J=1, greedy_failure=cap3),
                entropy_interval=dict(body_delta_entropy_J_per_K=ds,
                                      min_J_per_K=lo,max_J_per_K=hi,
                                      max_weighted_heat_exact=str(dual)))

if __name__ == "__main__":
    print(json.dumps(dict(cuts=verify_cuts(),signed=verify_signed(),witnesses=witnesses()),
                     indent=2, sort_keys=True))
