"""Cross-expertise Campagne 17: exact rational checks of positive reweighting.
No physical magnitudes or b computed. Uses only standard Python library.
"""
from fractions import Fraction as Q
from random import Random
import json
from controle_filtration import identity, matmul, transpose, add, sub, rank

def scale(A,k): return [[k*x for x in row] for row in A]
def inv(A):
    n=len(A); M=[[Q(x) for x in row]+[Q(i==j) for j in range(n)] for i,row in enumerate(A)]
    for i in range(n):
        k=next(k for k in range(i,n) if M[k][i]); M[i],M[k]=M[k],M[i]
        d=M[i][i]; M[i]=[x/d for x in M[i]]
        for j in range(n):
            if j!=i and M[j][i]:
                d=M[j][i]; M[j]=[x-d*y for x,y in zip(M[j],M[i])]
    return [row[n:] for row in M]
def bracket(A,C): return sub(matmul(A,C),matmul(C,A))

def check():
    rng=Random(1702); tested=0; histogram={}; weights=[(Q(1),Q(1),Q(1)),(Q(1,2),Q(3),Q(7,5)),(Q(5),Q(2),Q(1)),(Q(1,100),Q(7),Q(300))]
    for n in range(2,7):
        for trial in range(15):
            Gs=[]
            for j in range(3):
                L=[[rng.randint(-2,2) for _ in range(n)] for _ in range(n)]
                Gs.append(matmul(transpose(L),L))
            Gs[2]=add(Gs[2],identity(n)); G=add(add(Gs[0],Gs[1]),Gs[2]); Gi=inv(G)
            P=[matmul(Gi,g) for g in Gs]; K=bracket(P[0],P[1]); S=matmul(G,K)
            assert S==scale(transpose(S),-1)
            r=rank(S,n); histogram[str(n)+':'+str(r)]=histogram.get(str(n)+':'+str(r),0)+1
            for w in weights:
                H=add(add(scale(P[0],w[0]),scale(P[1],w[1])),scale(P[2],w[2])); Hi=inv(H)
                Gprime=matmul(G,H); newP=[scale(matmul(Hi,p),weight) for p,weight in zip(P,w)]
                Kprime=bracket(newP[0],newP[1]); Snew=matmul(Gprime,Kprime)
                factor=w[0]*w[1]*w[2]
                assert Snew==scale(matmul(matmul(transpose(Hi),S),Hi),factor)
                assert rank(Snew,n)==r
                tested+=1
    return dict(status='Exact algebraic PSD test; not physical calibration',families=75,positive_reweightings=tested,rank_histogram=histogram)
if __name__=='__main__': print(json.dumps(check(),indent=2))
