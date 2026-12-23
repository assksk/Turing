import numpy as np, sys
seed=int(sys.argv[1]); amp=float(sys.argv[2])
k1,k2,k3,k4,k5,k6,d1,d2=0.4,0.6,0.5,0.3,4/21,0.3,0.001,1.4
N=100;L=10.0;h=L/(N-1);dt=1e-3;T=120.0
def lap(u):
    up=np.pad(u,1,mode='edge')
    return (up[2:,1:-1]+up[:-2,1:-1]+up[1:-1,2:]+up[1:-1,:-2]-4*u)/h**2
rng=np.random.default_rng(seed)
m=0.6144078704+amp*(2*rng.random((N,N))-1)
p=3.330056155+amp*(2*rng.random((N,N))-1)
rec=[]
for n in range(int(T/dt)+1):
    if n%10000==0:
        Fm=np.fft.rfft2(m-m.mean())
        rec.append((n*dt, float(np.abs(Fm).max()), float(m.max()-m.min())))
    dm=d1*lap(m)+k1*m+m*(1-k2*m)-k3*m*p/(m+1)
    dp=d2*lap(p)+k4*p*(1-k5*p)+k3*m*p/(m+1)-k6*p
    m=m+dt*dm; p=p+dt*dp
print('seed',seed,'amp',amp)
for r in rec[::3]:
    print(f"  t={r[0]:5.0f} max|F|= {r[1]:.5f} range={r[2]:.5f}")
print('  final range', m.max()-m.min(), 'std', m.std(), p.std())
