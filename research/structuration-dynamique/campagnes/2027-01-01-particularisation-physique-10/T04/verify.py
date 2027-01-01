import json, math
T0=300.0; C=15.0; k=1000.0; gamma=0.5
dK=2*T0*gamma**2/C
w=2.0; q0=0.01
rows=[]
for g in (3.75,15.,60.):
    lam=2*g/C
    K=k+dK*(1j*w)/(lam+1j*w)
    W=math.pi*q0*q0*K.imag
    # Integrate analytic harmonic response, independent of complex stiffness formula.
    n=40000; dt=2*math.pi/w/n
    dq0=q0*w
    # dot d + lambda d = -2*T0*gamma/C qdot
    gain=-2*T0*gamma/C*dq0/(lam*lam+w*w)
    work=loss=0.
    for i in range(n):
        t=(i+0.5)*dt
        q=q0*math.sin(w*t); dq=dq0*math.cos(w*t)
        d=gain*(lam*math.cos(w*t)+w*math.sin(w*t))
        F=k*q-gamma*d
        work+=F*dq*dt;loss+=g*d*d/T0*dt
    assert abs(W-work)<1e-12 and abs(work-loss)<1e-12
    rows.append(dict(g=g,lambda_rate=lam,K_real=K.real,K_imag=K.imag,W_cycle=W,integral_work=work,integral_exergy_loss=loss))
assert abs(rows[0]['K_imag']-rows[-1]['K_imag'])<1e-12
assert rows[0]['K_real']!=rows[-1]['K_real']
print(json.dumps(dict(parameters=dict(T0=T0,C=C,k=k,gamma=gamma,omega=w,q_amplitude=q0,delta_K=dK),records=rows),indent=2))
