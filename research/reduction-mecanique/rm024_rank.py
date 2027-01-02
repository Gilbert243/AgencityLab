"""Exact finite-field certificate of local output-jet rank for RM-022 polynomial ODE."""
import numpy as np,json
from fractions import Fraction as F
P=1000003;N=10;K=10
def mod(x):
 x=F(x); return (x.numerator*pow(x.denominator,-1,P))%P
def const(x):
 z=np.zeros(N+1,dtype=np.int64);z[0]=mod(x);return z
def mul(a,b):
 z=np.empty(N+1,dtype=np.int64);z[0]=a[0]*b[0]%P;z[1:]=(a[1:]*b[0]+b[1:]*a[0])%P;return z
def prod(a,b,k):
 return sum((mul(a[j],b[k-j]) for j in range(k+1)),np.zeros(N+1,dtype=np.int64))%P
def scale(a,c):return (a*mod(c))%P
def rank_rows(rows):
 a=np.array(rows,dtype=np.int64).copy(); piv=[];ind=list(range(len(a)));r=0;det=1
 for j in range(N):
  ix=next((i for i in range(r,len(a)) if a[i,j]),None)
  if ix is None:continue
  if ix!=r:a[[r,ix]]=a[[ix,r]];ind[r],ind[ix]=ind[ix],ind[r]
  v=int(a[r,j]);det=det*v%P;a[r]=a[r]*pow(v,-1,P)%P
  for i in range(r+1,len(a)):a[i]=(a[i]-a[i,j]*a[r])%P
  piv.append((ind[r],j));r+=1
 return r,piv
def determinant(mat):
 a=np.array(mat,dtype=np.int64).copy();d=1
 for j in range(len(a)):
  ix=next((i for i in range(j,len(a)) if a[i,j]),None)
  if ix is None:return 0
  if ix!=j:a[[j,ix]]=a[[ix,j]];d=-d
  v=int(a[j,j]);d=d*v%P;a[j]=a[j]*pow(v,-1,P)%P
  for i in range(j+1,len(a)):a[i]=(a[i]-a[i,j]*a[j])%P
 return d%P
def cert(alpha,x0):
 # matching RM022: m=2, L=1, R0=.8, g=.7, C=2, h=.15, gamma=.2,k=1
 m=F(2);L=F(1);R0=F(4,5);g=F(7,10);C=F(2);h=F(3,20);gam=F(1,5);k0=F(1)
 x=np.zeros((N,K+1,N+1),dtype=np.int64)
 for j,z in enumerate(x0):x[j,0]=const(z);x[j,0,j+1]=1
 def resistance(i):
  R=scale(x[i+6],R0*alpha);R[0]=(R[0]+const(R0))%P;return R
 def power(i,k):
  I2=np.stack([prod(x[2+i],x[2+i],j) for j in range(k+1)])
  return prod(resistance(i),I2,k)
 for k in range(K):
  f=np.empty((N,N+1),dtype=np.int64);f[0]=x[1,k]
  f[1]=(scale(x[0,k],-k0/m)+scale(x[1,k],-gam/m)+scale(x[2:6,k].sum(0)%P,g/m))%P
  for i in range(4):
   f[2+i]=(scale(prod(resistance(i),x[2+i],k),-1/L)+scale(x[1,k],-g/L))%P
   f[6+i]=(scale(power(i,k),1/C)+scale(x[6+i,k],-h/C))%P
  x[:,k+1]=(f*pow(k+1,-1,P))%P
 rows=[];names=[];ranks=[]
 for k in range(K+1):
  ys=[scale(prod(x[1],x[1],k),m/2),sum(power(i,k) for i in range(4))%P,scale(x[6:10,k].sum(0)%P,h)]
  rows.extend(y[1:] for y in ys);names.extend([(k,z) for z in ['Ekin','Pjoule','Pcool']])
  rank,piv=rank_rows(rows);ranks.append(rank)
 rank,piv=rank_rows(rows);sel=[i for i,j in piv];cols=[j for i,j in piv]; minor=np.array(rows)[np.ix_(sel,cols)]
 two=[row for row,name in zip(rows,names) if name[1]!="Pcool"];rank2,piv2=rank_rows(two);sel2=[i for i,j in piv2];cols2=[j for i,j in piv2];minor2=np.array(two)[np.ix_(sel2,cols2)]
 return dict(rank_Ekin_Pjoule=rank2,minor_Ekin_Pjoule_det=determinant(minor2),minor_Ekin_Pjoule=minor2.tolist(),selected_rows_Ekin_Pjoule=[[(k,z) for k,z in names if z!="Pcool"][i] for i in sel2],selected_columns_Ekin_Pjoule=cols2,alpha=str(alpha),state=[str(z) for z in x0],ranks=ranks,rank=rank,selected_rows=[names[i] for i in sel],selected_columns=cols,det_mod_prime=determinant(minor),minor=minor.tolist())
generic=[F(1,10),F(1,5),F(-3,4),F(-1,4),F(1,4),F(3,4),10,17,23,31]
rest=[0,0,*generic[2:]]
out=dict(prime=P,order=K,results=[cert(a,x) for a in [F(0),F(1,250)] for x in [generic,rest]])
json.dump(out,open('rm024_rank.json','w'),indent=2);print([(r['alpha'],r['state'][:2],r['ranks'],r['det_mod_prime']) for r in out['results']])
