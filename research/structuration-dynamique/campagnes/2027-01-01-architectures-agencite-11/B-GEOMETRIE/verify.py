from fractions import Fraction as F
import itertools,json,math
# exact closed polygon integral x dy; z' adds exact endpoint f
def phase(points,k):
    return k*sum((x+X)*(Y-y)/2 for (x,y),(X,Y) in zip(points,points[1:]))
def polygon(a,d,orient):
    pts=[(F(0),F(0)),(a,F(0)),(a,d),(F(0),d),(F(0),F(0))]
    return pts if orient==1 else pts[::-1]
def f(p): x,y=p;return x*x+y*y+x*y
checked=0
for a,d,k,ori in itertools.product(map(F,range(1,8)),map(F,range(1,7)),map(F,range(-3,4)),[-1,1]):
    p=polygon(a,d,ori); delta=phase(p,k)
    assert delta==ori*k*a*d
    assert delta+sum(f(q)-f(r) for r,q in zip(p,p[1:]))==delta
    assert phase(p[::-1],k)==-delta
    assert abs(float(delta))<=abs(float(k))*float(2*(a+d))**2/(4*math.pi)+1e-12
    checked+=1
print(json.dumps({'rectangular_exact_phase_checks':checked,'section_invariance':True,'orientation_reversal':True,'observed_loop_same_k0_k1':[str(phase(polygon(F(1),F(1),1),k)) for k in [F(0),F(1)]],'physical_experiments':0},indent=2))
