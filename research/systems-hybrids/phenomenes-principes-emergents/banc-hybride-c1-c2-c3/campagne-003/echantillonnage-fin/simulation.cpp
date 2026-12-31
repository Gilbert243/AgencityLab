// Direct scalar translation of campagne_physique.py; no agentic term.
#include <array>
#include <cmath>
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <cassert>
using A=std::array<double,20>; using E=std::array<double,6>; using C=std::array<double,3>;
double pulse(double t,double a,double b,double ramp=3.) { double d=std::min({t-a,b-t,ramp})/ramp; return d<=0?0:.5*(1-std::cos(M_PI*d));}
E env(double t){return {1.2*pulse(t,30,57,5)-.8*pulse(t,60,90,5)+pulse(t,270,307,5)-.6*pulse(t,310,330,4),303.15+1.5*pulse(t,90,150,8)+pulse(t,270,330,5),6.+.6*pulse(t,150,190,5)+.4*pulse(t,270,330,5),-7*pulse(t,210,230)+5*pulse(t,260,270)-12*pulse(t,278,312),-12*pulse(t,230,250)+6*pulse(t,255,265)-20*pulse(t,275,317),.18*pulse(t,186,210)+.22*pulse(t,250,270)+.30*pulse(t,273,320)+.08*pulse(t,335,350)};}
double R(double T){return 1.2*(1+.0039*(T-293.15));}
C ctl(A y,E e,int p){if(p==0)return {0,15,0}; double gain=p==5?11:10;
double ir=std::clamp((18*(e[0]-y[0])-25*y[1])/3.6,-6.,6.);
return {std::clamp(1.8*y[1]+R(y[3])*ir,-12.,12.),std::clamp(1.5*(e[1]-293.15)+gain*(e[1]-y[3]),0.,45.),std::max(0.,std::min(3.,2*(e[2]-y[4])))};}
C allocate(C q,int p){double s=q[0]+q[1]+q[2];if(s<=40)return q;if(p==0||p==1||p==5){for(auto &v:q)v=v*40/s;return q;}int j=p-2;double a=std::min(q[j],40.),r=40-a,other=s-q[j];for(int k=0;k<3;k++)if(k!=j)q[k]=other?q[k]*std::min(1.,r/other):0.; q[j]=a;return q;}
A rhs(A y,E e,C c,int p){double v=y[1],i=y[2],T=y[3],V=y[4],rr=R(T),emf=1.8*v;
double icr=std::max(0.,std::min(c[2],(12-V)/.5)),pmr=2*c[0]*i,pcr=(V+.5*icr)*icr;
C a=allocate({std::max(0.,pmr),c[1],pcr},p);double u=pmr>0?c[0]*a[0]/pmr:c[0],ic=a[2]>0?2*a[2]/(V+std::sqrt(V*V+2*a[2])):0;
double pm=2*u*i,pc=(V+.5*ic)*ic,draw=std::max(0.,pm)+a[1]+pc,regen=std::max(0.,-pm),jm=2*rr*i*i,jc=.5*ic*ic,F=3.6*i,drag=1.1*v*v,heat=1.5*(T-293.15),il=e[5]*V,load=V*il;
return {v,(F+e[3]-1.1*v)/13.2,(u-rr*i-emf)/.05,(jm+jc+a[1]+e[4]-heat)/180.,(ic-il)/10.,draw,regen,e[3]*v,e[4],heat,drag,load,jm,jc,a[1],F*v,pm,pc,(jm+jc+a[1])/T,heat*(1/293.15-1/T)};}
A shift(A y,A k,double dt){for(int j=0;j<20;j++)y[j]+=dt*k[j];return y;}
int main(int argc,char**argv){assert(argc==4);int p=atoi(argv[1]);double dt=atof(argv[2]),obs=atof(argv[3]);int n=llround(420/dt),sc=llround(.1/dt),so=llround(obs/dt);assert(sc>0&&so>0&&std::abs(sc*dt-.1)<1e-10&&std::abs(so*dt-obs)<1e-10);A y{};y[3]=303.15;y[4]=6.;C c{};
printf("t_s,q_x_m,dq_x_m_s,motor_I_A,thermal_T_K,cap_V_V,p_kg_m_s,thermal_U_relative_J,thermal_entropy_relative_J_K,cap_Q_C,thermal_volume_m3,thermal_amount_mol,energy_balance_residual_J,power_balance_residual_W,power_source_draw_W,power_motor_electric_W,power_cap_source_W,power_heater_W,cum_source_draw_J,kinetic_total_J,motor_magnetic_energy_J,cap_energy_J\n");
for(int j=0;j<=n;j++){double t=j*dt;E e=env(t);if(j%sc==0)c=ctl(y,e,p);A k1=rhs(y,e,c,p);
if(j%so==0){double v=y[1],i=y[2],T=y[3],V=y[4],ke=.5*13.2*v*v,me=.05*i*i,ce=5*V*V,U=180*(T-293.15),net=y[5]-y[6]+y[7]+y[8]-y[9]-y[10]-y[11],bal=ke+me+180*(T-303.15)+ce-180-net,pbal=13.2*v*k1[1]+.1*i*k1[2]+180*k1[3]+10*V*k1[4]-(k1[5]-k1[6]+k1[7]+k1[8]-k1[9]-k1[10]-k1[11]);
double vals[]={t,y[0],v,i,T,V,12*v,U,180*log(T/293.15),10*V,.2/2700.,.2/.0269815385,bal,pbal,k1[5],k1[16],k1[17],k1[14],y[5],ke,me,ce};
for(int k=0;k<22;k++)printf(k?",%.17g":"%.17g",vals[k]);puts("");}
if(j==n)break; E mid=env(t+dt/2),fin=env(t+dt);
A k2=rhs(shift(y,k1,dt/2),mid,c,p),k3=rhs(shift(y,k2,dt/2),mid,c,p),k4=rhs(shift(y,k3,dt),fin,c,p);
for(int k=0;k<20;k++){y[k]+=dt*(k1[k]+2*k2[k]+2*k3[k]+k4[k])/6;assert(std::isfinite(y[k]));}
assert(y[3]>0&&y[4]>=-1e-8&&y[4]<=12+1e-8&&std::abs(y[2])<6.001);}
}
