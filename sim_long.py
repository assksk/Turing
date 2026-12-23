import numpy as np, sys, time, json
d2 = float(sys.argv[1]); tag = sys.argv[2]
k1,k2,k3,k4,k5,k6,d1 = 0.4,0.6,0.5,0.3,4/21,0.3,0.001
N=100; L=10.0; h=L/(N-1); dt=1e-3; T=2000.0
def lap(u):
    up=np.pad(u,1,mode='edge')
    return (up[2:,1:-1]+up[:-2,1:-1]+up[1:-1,2:]+up[1:-1,:-2]-4*u)/h**2
rng=np.random.default_rng(20261218)
m=0.6144078704+5e-3*(2*rng.random((N,N))-1)
p=3.330056155+5e-3*(2*rng.random((N,N))-1)
t0=time.time(); out={}
for n in range(int(T/dt)+1):
    if n % 200000 == 0:
        print(tag, n*dt, round(time.time()-t0,1), flush=True)
        Fm=np.abs(np.fft.rfft2(m-m.mean())); Fp=np.abs(np.fft.rfft2(p-p.mean()))
        out[str(int(n*dt))]={'m_top':[(float(Fm[a,b]),a,b) for a,b in [tuple(x) for x in np.dstack(np.unravel_index(np.argsort(Fm.ravel())[-6:],Fm.shape))[0][::-1]]]}
        out[str(int(n*dt))]['p_top']=[(float(Fp[a,b]),a,b) for a,b in [tuple(x) for x in np.dstack(np.unravel_index(np.argsort(Fp.ravel())[-6:],Fp.shape))[0][::-1]]]
        if n>0:
            np.save(f'sim_final_{tag}_m.npy', m); np.save(f'sim_final_{tag}_p.npy', p)
    if n==int(T/dt): break
    dm=d1*lap(m)+k1*m+m*(1-k2*m)-k3*m*p/(m+1)
    dp=d2*lap(p)+k4*p*(1-k5*p)+k3*m*p/(m+1)-k6*p
    m=m+dt*dm; p=p+dt*dp
np.save(f'sim_final_{tag}_m.npy', m); np.save(f'sim_final_{tag}_p.npy', p)
json.dump(out, open(f'sim_long_{tag}.json','w'), indent=1, default=str)
print('panel range', m.min(), m.max(), p.min(), p.max())
