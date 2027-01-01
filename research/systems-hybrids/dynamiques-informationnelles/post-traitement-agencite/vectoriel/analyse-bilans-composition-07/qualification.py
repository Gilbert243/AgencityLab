"""Composition mécanique : calcul canonique intact, état conjoint de points matériels."""
import csv, json, math, importlib.util, argparse
from pathlib import Path
import numpy as np
def load(path):
    sp=importlib.util.spec_from_file_location("stable",path)
    s=importlib.util.module_from_spec(sp);sp.loader.exec_module(s);return s
def test(s):
    rows=[]; e=math.e
    phi=math.pi/2
    for h in (.125,.0625,.025):
      n=round(s.W/h); j=2*n+1; t=(np.arange(j+2)-j)*h
      for N in (2,3,4):
       for d in (.7,.9,1.,1.1,math.sqrt(N)):
        speed=d*s.AREF/(s.TAU*math.sqrt(N))
        for mode in ("identiques","heterogenes"):
          ks=np.zeros(N,dtype=int) if mode=="identiques" else np.arange(N)
          w=(phi+2*math.pi*ks)/s.W
          if max(w*h)>=math.pi:continue
          # At each rate fix the centered speeds exactly, not the physical speeds.
          radii=speed*h/np.sin(w*h)
          pts=[R*np.column_stack([np.cos(f*t),np.sin(f*t)]) for f,R in zip(w,radii)]
          def calc(x):
            I,scale=s.integer_positions(x); return s.pipeline(I,scale,h)
          indiv=[complex(calc(x)['b'][j]) for x in pts]
          expected_ind=1j*s.PC*math.log((e+s.TAU*speed/s.AREF)/(e+1))
          agg=calc(np.column_stack(pts))
          B=complex(agg['b'][j])
          # Centered window variance W_i, and exact discrete angular-speed factor.
          weights=np.array([np.sum((x[j-n+1:j+1]-x[j-n+1:j+1].mean(0))**2) for x in pts])
          g=np.sin(w*h)/h
          rho=float(np.dot(weights,g)/math.sqrt(weights.sum()*np.dot(weights,g*g)))
          expected=1j*s.PC*math.log((e+d)/(e+rho))
          # The corresponding continuous family has physical speeds exactly equal.
          vweights=(speed/w)**2*(1-np.sinc(w*s.W/(2*np.pi))**2)
          rhoc=float(np.dot(vweights,w)/math.sqrt(vweights.sum()*np.dot(vweights,w*w)))
          Bc=1j*s.PC*math.log((e+d)/(e+rhoc))
          lower=2*math.sqrt(g.min()*g.max())/(g.min()+g.max())
          assert rho>=lower-1e-12
          assert abs(B-expected)<1e-9
          assert max(abs(z-expected_ind) for z in indiv)<1e-9
          rows.append(dict(h=h,N=N,Djoint=d,mode=mode,individual_b_im=expected_ind.imag,
            joint_b_re=B.real,joint_b_im=B.imag,expected_joint_im=expected.imag,
            continuous_joint_im=Bc.imag,rho=rho,rho_cont=rhoc,rho_lower=lower,
            K_centered_J=N*.5*s.MU*speed**2,K_physical_discrete_J=.5*s.MU*sum((radii*w)**2),
            K_physical_cont_J=N*.5*s.MU*speed**2,Fmax_cont_N=s.MU*speed*max(w),
            error=abs(B-expected)))
    # Match the first two force moments exactly in the continuous mechanical model:
    # {0,3,3} versus {1,1,4} have equal sums and sums of squares.
    matched=[]
    for h in (.125,.05,.025,.0125):
      n=round(s.W/h); j=2*n+1; t=(np.arange(j+2)-j)*h
      for ks in ([0,3,3],[1,1,4]):
        w=(phi+2*math.pi*np.array(ks))/s.W
        d=.7; v=d*s.AREF/(s.TAU*math.sqrt(3))
        radii=v/w
        pts=[R*np.column_stack([np.cos(f*t),np.sin(f*t)]) for f,R in zip(w,radii)]
        ind=[complex(calc(x)['b'][j]) for x in pts]; B=complex(calc(np.column_stack(pts))['b'][j])
        Wc=radii**2*(1-np.sinc(w*s.W/(2*np.pi))**2)
        rho=float(np.dot(Wc,w)/math.sqrt(Wc.sum()*np.dot(Wc,w*w)))
        expected=1j*s.PC*math.log((e+d)/(e+rho))
        assert B.imag*expected.imag>0
        matched.append(dict(h=h,ks=str(ks),K_J=1.5*s.MU*v*v,E_p_J=1.5*s.MU*v*v,
            sum_force_N=s.MU*v*w.sum(),sum_force_squared_N2=(s.MU*v)**2*np.dot(w,w),
            rho=rho,b_joint_im=B.imag,b_cont_im=expected.imag,
            b_individual_cont_im=s.PC*math.log((e+d/math.sqrt(3))/(e+1)),
            max_individual_discrete_error=max(abs(z-1j*s.PC*math.log((e+d/math.sqrt(3))/(e+1))) for z in ind),
            joint_cont_error=abs(B-expected)))
    # Coarse graining: same independent free particles, different common motion.
    com=[]
    for h in (.125,.0625,.025):
      t=np.arange(0,10+h/2,h)
      for v in (.2,.7,1.2,2.0):
        for sign in (1,-1):
          idx=np.arange(len(t),dtype=object); scale=10**6
          step=round(v*h*scale)
          r1=np.column_stack((idx*step,idx*0,idx*0))
          r2=np.column_stack((sign*idx*step,idx*0+5*scale,idx*0))
          b1=s.pipeline(r1,scale,h)['b'][-2]; b2=s.pipeline(r2,scale,h)['b'][-2]
          bc=s.pipeline(r1+r2,2*scale,h)['b'][-2]
          # Exact analytical expectations in infinite precision.
          expected=s.PC*math.log((e+s.TAU*v/s.AREF)/(e+1))
          assert abs(b1-expected)<1e-9 and abs(b2-expected)<1e-9
          assert abs(bc-(expected if sign==1 else 0))<1e-9
          com.append(dict(h=h,v=v,sign=sign,individual_b=float(expected),b_com_re=float(bc.real),b_com_im=float(bc.imag),K_total_J=s.MU*v*v,K_com_J=s.MU*v*v if sign==1 else 0))
    for fn,values in [('composition.csv',rows),('centre_masse.csv',com),('forces_appariees.csv',matched)]:
      with open(fn,'w',newline='') as f:
        wr=csv.DictWriter(f,fieldnames=values[0]);wr.writeheader();wr.writerows(values)
    pairs=[]
    for i in range(0,len(rows)-1,2):
      a,b=rows[i:i+2]
      if (a['h'],a['N'],a['Djoint'])==(b['h'],b['N'],b['Djoint']):
        pairs.append((a,b))
    reversals=sum(a['joint_b_im']< -1e-9 and b['joint_b_im']>1e-9 for a,b in pairs)
    out=dict(composition_cases=len(rows),paired_cases=len(pairs),strict_sign_reversals=reversals,
       max_error=max(r['error'] for r in rows),com_cases=len(com),matched_cases=len(matched),matched_example=[r for r in matched if r['h']==.0125],
       example=[r for r in rows if r['h']==.025 and r['N']==2 and r['Djoint']==.9])
    Path('qualification.json').write_text(json.dumps(out,indent=2))
    print(json.dumps(out,indent=2))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--pipeline',default='../vectoriel/stabilisation/calcul_stable.py')
    test(load(p.parse_args().pipeline))
