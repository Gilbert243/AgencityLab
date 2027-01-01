import math,json
def moment(alpha,T,N):
    dz=2/N
    weights=[math.exp(-alpha*(1-(-1+i*dz)**2)**2/T)*(0.5 if i in (0,N) else 1) for i in range(N+1)]
    x=[-1+i*dz for i in range(N+1)]
    Z=sum(weights)*dz
    mean=lambda y:sum(w*f for w,f in zip(weights,y))/sum(weights)
    q2=mean([v*v for v in x]); d=mean([(1-v*v)**2 for v in x]); cross=mean([v*v*(1-v*v)**2 for v in x])
    return [q2,-(cross-q2*d)/T,-T*math.log(Z)]
data=[]
for T in (.1,.5,1.,5.):
    a=moment(1,T,20000); c=moment(4,T,20000)
    a2=moment(1,T,40000); c2=moment(4,T,40000)
    assert c[0]>a[0] and a[1]>0 and c[1]>0
    data.append(dict(T=T,alpha1=a,alpha4=c,mesh_change=max(abs(x-y) for x,y in zip(a+c,a2+c2))))
print(json.dumps(data,indent=2))
