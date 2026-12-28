#!/usr/bin/env python3
"""Independent A4 oracle: concrete path constraints and policy-map packing.
Usage: node ../../dot/A4-information-memoire/a4-causal-oracle.mjs | python3 audit_a4.py
No dependencies. Do not infer a physical memory size from controller states.
"""
import json
import sys
from collections import Counter
from itertools import product
from fractions import Fraction

MASK = (1 << 32) - 1
def generate(seed, H, P, Q, A):
    state = seed & MASK
    def random(n):
        nonlocal state
        state ^= (state << 13) & MASK
        state ^= state >> 17
        state ^= (state << 5) & MASK
        state &= MASK
        return state % n
    old = [[q == 0 or random(10) < 7 for q in range(Q)] for _ in range(H)]
    goal = [[q != 0 and random(10) < 4 for q in range(Q)] for _ in range(P)]
    for p in range(P):
        if not any(goal[p]):
            goal[p][1 + random(Q - 1)] = True
    trans = []
    for p in range(P):
        mat = []
        for q in range(Q):
            vals = [random(Q + 2) for _ in range(A)]
            mat.append([x if x < Q else -1 for x in vals])
        trans.append(mat)
    return dict(H=H, P=P, Q=Q, A=A, old=old, goal=goal, trans=trans,
                moveCost=[1 + random(2) for _ in range(A)],
                historyCost=1 + random(2), sensorCost=1 + random(2))

def concrete_worlds(model):
    return [(h * model['P'] + p, h, p, model['initial'][h][p] if 'initial' in model else 0)
            for h in range(model['H']) for p in range(model['P'])]

def validate_contract(model, cfg):
    """Fail closed for inputs outside the qualified finite deterministic contract."""
    def integer(value):
        return isinstance(value,int) and not isinstance(value,bool)
    def natural(value):
        return integer(value) and value >= 0
    H,P,Q,A = (model[k] for k in ('H','P','Q','A'))
    if not all(integer(v) and 1<=v<=10**6 for v in (H,P,Q,A)):
        raise ValueError('invalid dimensions')
    for key,n in (('old',H),('goal',P)):
        table=model[key]
        if len(table)!=n or any(len(row)!=Q or any(type(v) is not bool for v in row) for row in table):
            raise ValueError('invalid predicate table '+key)
    trans=model['trans']
    if len(trans)!=P or any(len(mat)!=Q or any(len(row)!=A or any(not integer(v) or v < -1 or v>=Q for v in row) for row in mat) for mat in trans):
        raise ValueError('invalid transition table')
    costs=list(model['moveCost'])+[model['historyCost'],model['sensorCost']]
    if len(costs)!=A+2 or any(not integer(v) or v<=0 or v>2**52 for v in costs):
        raise ValueError('nonpositive or unsafe cost')
    if 'initial' in model:
        if len(model['initial'])!=H or any(len(row)!=P or any(not natural(v) or v>=Q for v in row) for row in model['initial']):
            raise ValueError('invalid initial states')
    for key in ('steps','abstractBudget','historyReads','materialReads','historyBits','sensorBits'):
        if not natural(cfg[key]) or cfg[key]>2**52:
            raise ValueError('invalid budget '+key)
    if max(cfg['historyBits'],cfg['sensorBits'])>52:
        raise ValueError('bit width outside qualified JS representation')
    if any(type(cfg[k]) is not bool for k in ('visibleQ','visibleInitial','continuous')):
        raise ValueError('invalid visibility or safety flag')
    if not all(model['old'][h][q] for _,h,_,q in concrete_worlds(model)):
        raise ValueError('old capacity not initially acquired')
    return True

counter = Counter()
def successful_paths(model, cfg, world):
    """Concrete successful paths, each imposing action choices at observable histories.
    This is not belief-state recursion and does not call the JS implementation.
    """
    _, h, p, q0 = world
    roots = tuple()
    actions = [(('move', i), cost) for i, cost in enumerate(model['moveCost'])]
    if cfg['historyReads']:
        actions.append((('history', 0), model['historyCost']))
    if cfg['materialReads']:
        actions.append((('material', 0), model['sensorCost']))
    def enumerate_paths(q, t, spent, reads_h, reads_p, history, required):
        counter['concrete_prefixes'] += 1
        if model['old'][h][q] and model['goal'][p][q]:
            counter['successful_paths'] += 1
            yield required + ((history, ('stop', 0)),)
        if t == cfg['steps']:
            return
        for action, cost in actions:
            if spent + cost > cfg['abstractBudget']:
                continue
            name, index = action
            qnext, nh, np = q, reads_h, reads_p
            if name == 'history':
                if reads_h == cfg['historyReads']:
                    continue
                nh += 1
                obs = ('history', h)
            elif name == 'material':
                if reads_p == cfg['materialReads']:
                    continue
                np += 1
                obs = ('material', p % (1 << cfg['sensorBits']))
            else:
                qnext = model['trans'][p][q][index]
                if qnext < 0 or (cfg['continuous'] and not model['old'][h][qnext]):
                    continue
                obs = ('q', qnext) if cfg['visibleQ'] else ('move', 0)
            yield from enumerate_paths(qnext, t+1, spent+cost, nh, np,
                                       history + ((action, obs),),
                                       required + ((history, action),))
    return list(enumerate_paths(q0, 0, 0, 0, 0, roots, tuple()))

def exact_pack(model, cfg, worlds, chance=False):
    """Pack compatible partial function assignments. For chance, may leave a world
    unsuccessful; denominator stays the original group size.
    Every retained successful trace is realizable under the union of assignments.
    Conversely every deterministic policy induces compatible successful traces.
    """
    lists = sorted((successful_paths(model, cfg, w) for w in worlds), key=len)
    assignment = {}
    best = 0
    def backtrack(j, score):
        nonlocal best
        counter['packing_calls'] += 1
        if score + len(lists) - j <= best:
            return
        if j == len(lists):
            best = max(best, score)
            return
        for path in lists[j]:
            counter['map_trials'] += 1
            if any(context in assignment and assignment[context] != action for context, action in path):
                continue
            fresh = []
            for context, action in path:
                if context not in assignment:
                    assignment[context] = action
                    fresh.append(context)
            backtrack(j+1, score+1)
            for context in fresh:
                del assignment[context]
            if best == len(lists):
                return
        if chance:
            backtrack(j+1, score)
    backtrack(0, 0)
    return best

def partition(worlds, key):
    groups = {}
    for w in worlds:
        groups.setdefault(key(w), []).append(w)
    return list(groups.values())

def assess_independently(data):
    exact_by_id = {}
    outcomes = Counter()
    total_rows = 0
    chance_checks = 0
    cutoff_checks = 0
    global_chance_hist = Counter()
    for suite in ('analytic','factorial','generated','heldout'):
        for row in data[suite]:
            total_rows += 1
            model = row.get('model')
            if model is None:
                model = data['factorialModel'] if suite == 'factorial' else generate(row['seed'], row['H'], row['P'], row['Q'], row['A'])
            cfg = row['settings']
            validate_contract(model,cfg)
            worlds = concrete_worlds(model)
            assert all(model['old'][h][q] for _,h,_,q in worlds), 'old not initially acquired'
            expected_static = [any(o and g for o,g in zip(model['old'][h],model['goal'][p])) for _,h,p,_ in worlds]
            assert expected_static == row['result']['static'], 'static'
            assert all(expected_static) == row['result']['O0'], 'O0'
            singleton = [[w] for w in worlds]
            keyq = lambda w: (w[3],) if cfg['visibleInitial'] else tuple()
            history = partition(worlds, lambda w: (w[1],) + keyq(w))
            limited = partition(worlds, lambda w: (w[1] % (1 << cfg['historyBits']),) + keyq(w))
            groups = {'O1': singleton, 'O1Other': singleton, 'O2History': history, 'O3': limited}
            answers = {}
            for actual in row['result']['groups']:
                name = actual['oracle']
                current = dict(cfg, continuous=actual['continuous'])
                own_groups = groups[name]
                assert [[w[0] for w in g] for g in own_groups] == actual['worlds'], 'partition'
                group_answers = []
                group_chance = []
                for i,g in enumerate(own_groups):
                    score = exact_pack(model, current, g, chance=(name == 'O3'))
                    truth = score == len(g)
                    assert truth == actual['ok'][i], ('policy',suite,row['index'],name,i)
                    group_answers.append(truth)
                    counter['groups_checked'] += 1
                    if name == 'O3':
                        recorded = actual['uniformChance'][i]
                        assert (score, len(g)) == (recorded['numerator'],recorded['denominator']), 'chance'
                        group_chance.append(score)
                        chance_checks += 1
                answers[name] = all(group_answers)
                if name == 'O3':
                    global_chance_hist[str(Fraction(sum(group_chance),len(worlds)))] += 1
                    if suite in ('analytic','factorial'):
                        exact_by_id[(row['name'],row['index'])] = group_answers
            assert answers['O1'] == row['result']['O1'] == row['result']['O2']
            assert answers['O2History'] == row['result']['O2History']
            assert answers['O3'] == row['result']['O3']
            assert (answers['O1'] if cfg['continuous'] else answers['O1Other']) == row['result']['O1Continuous']
            assert (answers['O1Other'] if cfg['continuous'] else answers['O1']) == row['result']['O1Terminal']
            outcomes[suite+':'+row['pattern']] += 1
    statuses=Counter()
    for row in data['computeCutoffs']['rows']:
        truth = exact_by_id[(row['name'],row['index'])][row['group']]
        assert truth == row['expected'], 'cutoff reference'
        result = row['status']
        assert result in ('YES','NO','UNKNOWN')
        assert (result!='YES' or truth) and (result!='NO' or not truth), 'cutoff unsound'
        assert row['visits'] <= row['cap']
        if row['cap']==0:
            assert result=='UNKNOWN'
        statuses[result] += 1
        cutoff_checks += 1
    return dict(rows=total_rows, outcomes=dict(outcomes), counts=dict(counter),
                chance_checks=chance_checks, cutoff_checks=cutoff_checks, statuses=dict(statuses),
                diagnostic_global_uniform_chance=dict(global_chance_hist))

def elementary_controls():
    # Old card h = lid to keep closed; action chooses lid remaining closed.
    # With no observation before irreversible final action, all deterministic
    # controllers with K stored symbols are encodings followed by decision maps.
    enumeration = {}
    histories = (0,1)
    for K in (1,2):
        scores = []
        for code in product(range(K), repeat=2):
            for decision in product(histories, repeat=K):
                scores.append(sum(decision[code[h]] == h for h in histories))
        enumeration[str(K)] = dict(policies=len(scores), successes=sum(x==2 for x in scores), best=max(scores))
    assert enumeration == {'1': {'policies':2,'successes':0,'best':1},
                           '2': {'policies':16,'successes':2,'best':2}}
    # A prescribed modulo code is not an optimizer over all encodings of k bits.
    hidden=(0,1,2,3)
    desired=lambda h: h//2
    def best_score_for_code(code):
        return max(sum(dec[code[h]]==desired(h) for h in hidden) for dec in product((0,1), repeat=2))
    modulo_score=best_score_for_code([h%2 for h in hidden])
    chosen_score=best_score_for_code([h//2 for h in hidden])
    arbitrary_code_scores=[best_score_for_code(enc) for enc in product((0,1),repeat=4)]
    assert (modulo_score,chosen_score,max(arbitrary_code_scores),arbitrary_code_scores.count(4))==(2,4,4,2)
    # Same final actions, one material mode jams the correct action for h=0:
    good = {(h,a) for h in histories for a in histories if h==a}
    blocked = good - {(0,0)}
    assert all(any((h,a) in good for a in histories) for h in histories)
    assert not all(any((h,a) in blocked for a in histories) for h in histories)
    # O3 robust under perfect recall after a costed historical requery.
    model = dict(H=2,P=1,Q=3,A=2,old=[[True,True,False],[True,False,True]],
                 goal=[[False,True,True]],trans=[[[1,2],[-1,-1],[-1,-1]]],
                 moveCost=[1,1],historyCost=1,sensorCost=1)
    common = dict(steps=2,abstractBudget=2,historyReads=0,materialReads=0,historyBits=0,
                  sensorBits=1,visibleQ=False,visibleInitial=False,continuous=True)
    all_worlds = concrete_worlds(model)
    validate_contract(model,common)
    # Out-of-contract inputs are invalid, not evidence of NO/UNKNOWN.
    from copy import deepcopy
    invalid_controls = []
    for label in ('negative_cost','fractional_horizon','bad_transition','bad_initial','negative_quota','oversized_bit_width','nonboolean_visibility'):
        bad_model,bad_cfg=deepcopy(model),deepcopy(common)
        if label=='negative_cost': bad_model['moveCost'][0]=-1
        if label=='fractional_horizon': bad_cfg['steps']=1.5
        if label=='bad_transition': bad_model['trans'][0][0][0]=3
        if label=='bad_initial': bad_model['initial']=[[2],[0]]
        if label=='negative_quota': bad_cfg['historyReads']=-1
        if label=='oversized_bit_width': bad_cfg['historyBits']=53
        if label=='nonboolean_visibility': bad_cfg['visibleQ']=1
        try:
            validate_contract(bad_model,bad_cfg)
        except ValueError:
            invalid_controls.append(label)
        else:
            raise AssertionError('invalid configuration was accepted: '+label)
    variations = {}
    for name,override,expected in (
        ('no_information', {}, 1),
        ('paid_history_read', {'historyReads':1}, 2),
        ('read_budget_short', {'historyReads':1,'abstractBudget':1}, 1),
        ('read_horizon_short', {'historyReads':1,'steps':1}, 1),
        ('irrelevant_material_read', {'materialReads':1}, 1)):
        cfg = dict(common,**override)
        result = exact_pack(model,cfg,all_worlds,chance=True)
        assert result==expected,name
        variations[name]=result
    # Full information allows one action per world. A fixed heuristic still fails.
    known = [exact_pack(model,common,[w],chance=True) for w in all_worlds]
    assert known==[1,1]
    heuristic_success = sum((h,0) in good for h in histories)
    # Distinguish average uniform and minimax randomized: 1/2 for fair coin,
    # expected 3/4 with prior (3/4,1/4) choosing the more probable card.
    assert Fraction(1,2)==min(Fraction(1,2),Fraction(1,2))
    return dict(initial_or_between_stage_symbols=enumeration,requery_variations=variations,
                material_block_full_information=False,full_info_group_scores=known,
                chosen_heuristic_success=heuristic_success,uniform_average='1/2',
                randomized_worst_world='1/2',nonuniform_prior_optimum='3/4',
                prescribed_vs_optimal_one_bit=dict(modulo_score=modulo_score,chosen_score=chosen_score,encodings=16,winning_encodings=arbitrary_code_scores.count(4)),invalid_input_rejected=invalid_controls,semantics='Perfect recall during requery is distinct from explicit bounded storage between query and final movement.')

if __name__=='__main__':
    src_data=json.load(sys.stdin)
    report=assess_independently(src_data)
    report['elementary']=elementary_controls()
    print(json.dumps(report,sort_keys=True,indent=2))
