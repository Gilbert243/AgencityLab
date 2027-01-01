import math, random, json
from fractions import Fraction as F
rng=random.Random(20270101)
# MT1: exact triangle line integrals
def work(points):
    return sum((p0+p1)*(v1-v0)/2 for ((v0,p0),(v1,p1)) in zip(points,points[1:]))
tri=[(F(1),F(2)),(F(2),F(5)),(F(3),F(2)),(F(1),F(2))]
assert work(tri)==3 and work(tri[::-1])==-3
# MT2: exact per-interval Gaussian channel, composition
def channel(a,D,lam,dt):
    R=math.exp(-a*dt)
    z=D/a*(-math.expm1(-2*a*dt)) if a else 2*D*dt
    return R,(1-R)*lam,z
def compose(first,second):
    r,c,z=first; R,C,Z=second
    return R*r,R*c+C,R*R*z+Z
def from_rates(a,D,lam=0,dt=.05):
    out=(1.,0.,0.)
    for v in a:out=compose(out,channel(v,D,lam,dt))
    return out
A=2.;T=1.;D=.7; dt=.05
max_err=0.; checks=0
for _ in range(2000):
    rates=[rng.random()*A for _ in range(20)]
    K=dt*sum(rates)
    d=K/A
    core=-math.expm1(-2*K)/(2*A)
    zl=2*D*((T-d)*math.exp(-2*K)+core)
    zu=2*D*((T-d)+core)
    R,c,z=from_rates(rates,D,lam=.8)
    assert zl-1e-12<=z<=zu+1e-12
    assert abs(R-math.exp(-K))<1e-12
    assert abs(c-.8*(1-R))<1e-12
    # explicit single burst at a random position
    t=rng.random()*(T-d)
    candidate=compose(compose(channel(0,D,.8,t),channel(A,D,.8,d)),channel(0,D,.8,T-d-t))
    target=zu-2*D*t*(1-math.exp(-2*K))
    max_err=max(max_err,abs(candidate[2]-target))
    assert abs(candidate[2]-target)<1e-12
    checks+=1
# zero-ramp and full-ramp faces
assert from_rates([0.]*20,D)[2]>0
# equal K, saturated common cap, by paired complementary sequences
shared_checks=0
minimum_product=((1-math.exp(-A*T))/A)**2
K=A*T/2; d=K/A; core=(1-math.exp(-2*K))/(2*A)
lower=(T-d)*math.exp(-2*K)+core; upper=(T-d)+core
for _ in range(2000):
    half=[rng.random()*A for _ in range(10)]
    rates=half+[A-v for v in half];rng.shuffle(rates)
    z1=from_rates(rates,D)[2]/(2*D);z2=from_rates([A-v for v in rates],D)[2]/(2*D)
    assert z1*z2>=minimum_product-1e-12 and z1+z2<=lower+upper+1e-12
    shared_checks+=1
equal=from_rates([A/2]*20,D)[2]/(2*D)
early=from_rates([A]*10+[0.]*10,D)[2]/(2*D);late=from_rates([0.]*10+[A]*10,D)[2]/(2*D)
assert abs(equal*equal-minimum_product)<1e-12 and abs(early+late-lower-upper)<1e-12
one=channel(.8,.5,0,.6);two=channel(1.2,.9,0,.4)
diff=compose(one,two)[2]-compose(two,one)[2]
pred=(1-one[0]**2)*(1-two[0]**2)*(.9/1.2-.5/.8)
assert abs(diff-pred)<1e-12
# MT3: finite pair channels on a 3-node graph; determinant from product.
def pair(i,j,integral):
    r=math.exp(-2*integral);M=[[float(a==c) for c in range(3)] for a in range(3)]
    M[i][i]=M[j][j]=(1+r)/2;M[i][j]=M[j][i]=(1-r)/2;return M
def mul(A,B):return [[sum(A[i][k]*B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
def det(M):
    return M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1])-M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])+M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0])
def norm(x):return math.sqrt(sum(v*v for v in x))
ncheck=0; det_error=0.;p=[.7,.2,.1];u=[1/3]*3
for _ in range(1000):
    M=[[float(i==j) for j in range(3)] for i in range(3)];budget=0.
    for __ in range(8):
        i,j=rng.choice([(0,1),(1,2)]);k=rng.random()*.4;budget+=k;M=mul(pair(i,j,k),M)
    q=[sum(M[i][j]*p[j] for j in range(3)) for i in range(3)]
    det_error=max(det_error,abs(det(M)-math.exp(-2*budget)))
    assert det(M)>0 and det_error<1e-12
    assert norm([q[i]-u[i] for i in range(3)])>=math.exp(-2*budget)*norm([p[i]-u[i] for i in range(3)])-1e-12
    assert all(sum(sorted(q,reverse=True)[:k])<=sum(sorted(p,reverse=True)[:k])+1e-12 for k in (1,2))
    ncheck+=1
print(json.dumps({'MT1_work_fraction':str(work(tri)),'MT2_single_checks':checks,'burst_max_abs_error':max_err,'shared_checks':shared_checks,'individual_extrema':[lower,upper],'shared_product_min':minimum_product,'shared_sum_max':lower+upper,'shared_equal':[equal,equal],'shared_early_late':[early,late],'noncommuting_bath_variances_difference':diff,'MT3_channel_compositions':ncheck,'determinant_max_abs_error':det_error},indent=2))
