"""Independent verification of the linear theory, thresholds, scale law and finite-domain spectra.

Model (dimensionless):
    m_t = d1 L m + k1 m + m(1 - k2 m) - k3 m p/(m+1)
    p_t = d2 L p + k4 p(1 - k5 p) + k3 m p/(m+1) - k6 p
Baseline: k1=0.4, k2=0.6, k3=0.5, k4=0.3, k5=4/21, k6=0.3, d1=0.001, d2=1.4
"""
import math

def equilibrium(k1, k2, k3, k4, k5, k6):
    def f(m):
        p = (k4 - k6 + k3 * m / (m + 1.0)) / (k4 * k5)
        return k1 + 1.0 - k2 * m - k3 * p / (m + 1.0)
    lo, hi = 1e-8, 50.0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if f(mid) > 0:
            lo = mid
        else:
            hi = mid
    m = 0.5 * (lo + hi)
    p = (k4 - k6 + k3 * m / (m + 1.0)) / (k4 * k5)
    return m, p

def coefficients(k1, k2, k3, k4, k5, k6, d1, d2):
    m, p = equilibrium(k1, k2, k3, k4, k5, k6)
    A = -k2 * m + k3 * p * m / (m + 1.0) ** 2
    B = -k3 * m / (m + 1.0)
    C = k3 * p / (m + 1.0) ** 2
    D0 = -k4 * k5 * p
    tr = A + D0
    det = A * D0 - B * C
    return dict(m=m, p=p, A=A, B=B, C=C, D0=D0, tr=tr, det=det, d1=d1, d2=d2)

def margin(par, d1, d2):
    """Positive iff a Turing-unstable band exists (A>0, tr<0, det>0, d2 A + d1 D0 > 2 sqrt(d1 d2 det))."""
    c = coefficients(*par, d1, d2)
    g = d2 * c['A'] + d1 * c['D0'] - 2.0 * math.sqrt(d1 * d2 * c['det'])
    return min(c['A'], g), c

def d2c(par, d1):
    c = coefficients(*par, d1, 1.0)
    return d1 * ((math.sqrt(c['det']) + math.sqrt(-c['B'] * c['C'])) / c['A']) ** 2

def band(c):
    """Roots q-, q+ of Delta(q)=0 and lambda_max on the unstable band."""
    d1, d2, A, D0, det = c['d1'], c['d2'], c['A'], c['D0'], c['det']
    a2, a1, a0 = d1 * d2, -(d2 * A + d1 * D0), det
    disc = a1 * a1 - 4 * a2 * a0
    qm = (-a1 - math.sqrt(disc)) / (2 * a2)
    qp = (-a1 + math.sqrt(disc)) / (2 * a2)
    return qm, qp

def lam(c, q):
    tau = c['tr'] - (c['d1'] + c['d2']) * q
    Delta = c['det'] - (c['d2'] * c['A'] + c['d1'] * c['D0']) * q + c['d1'] * c['d2'] * q * q
    return 0.5 * (tau + math.sqrt(max(tau * tau - 4 * Delta, 0.0)))

def argmax_lambda(c, qm=None, qp=None):
    if qm is None:
        qm, qp = band(c)
    a, b = qm, qp
    gr = (math.sqrt(5.0) - 1.0) / 2.0
    x1, x2 = b - gr * (b - a), a + gr * (b - a)
    f1, f2 = lam(c, x1), lam(c, x2)
    for _ in range(200):
        if f1 < f2:
            a, x1, f1 = x1, x2, f2
            x2 = a + gr * (b - a)
            f2 = lam(c, x2)
        else:
            b, x2, f2 = x2, x1, f1
            x1 = b - gr * (b - a)
            f1 = lam(c, x1)
    q = 0.5 * (a + b)
    return q, lam(c, q)

def s_star(rho, c):
    """Closed-form stationary point of lambda_+(s; rho), s = d1 q."""
    P = rho * c['A'] + c['D0']
    m1 = 1.0 + rho
    As = rho * (rho - 1.0) ** 2
    Bs = 2.0 * rho * (2.0 * P - m1 * c['tr'])
    Cs = m1 * c['tr'] * P - P ** 2 - m1 ** 2 * c['det']
    if abs(As) < 1e-14:
        return -Cs / Bs, [(-Cs / Bs, 1)]
    disc = Bs * Bs - 4 * As * Cs
    if disc < 0:
        return None, []
    r1 = (-Bs + math.sqrt(disc)) / (2 * As)
    r2 = (-Bs - math.sqrt(disc)) / (2 * As)
    return r1, [(r1, 1), (r2, 1)]

def format_row(name, c):
    print(f"  {name:8s} = {c:.10g}")

def main():
    k1, k2, k3, k4, k5, k6, d1, d2 = 0.4, 0.6, 0.5, 0.3, 4 / 21, 0.3, 0.001, 1.4
    par = (k1, k2, k3, k4, k5, k6)
    c = coefficients(*par, d1, d2)
    print("== 1. Baseline equilibrium and kinetic coefficients ==")
    for k, v in c.items():
        format_row(k, v)
    m, p = c['m'], c['p']
    print(f"  m/(m+1) = {m/(m+1):.10g};  k3 m/(m+1) = {k3*m/(m+1):.10g}")

    print("\n== 2. Thresholds ==")
    d2c_val = d2c(par, d1)
    print(f"  d2c = {d2c_val:.10g}  (baseline d2/d2c = {d2/d2c_val:.6g})")
    qm, qp = band(c)
    kcm, kcp = math.sqrt(qm), math.sqrt(qp)
    qstar, lstar = argmax_lambda(c)
    print(f"  q- = {qm:.10g}, q+ = {qp:.10g}; k- = {kcm:.10g}, k+ = {kcp:.10g}")
    print(f"  q_max = {qstar:.10g}, k_max = {math.sqrt(qstar):.10g}, lambda_max = {lstar:.10g}")
    print(f"  wavelength 2pi/k_max = {2*math.pi/math.sqrt(qstar):.10g} (in units of L)")

    print("\n== 3. k3_min from A>0 jointly with equilibrium ==")
    lo, hi = 0.3, 0.7
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        cc = coefficients(k1, k2, mid, k4, k5, k6, d1, d2)
        if cc['A'] > 0:
            hi = mid
        else:
            lo = mid
    k3min = 0.5 * (lo + hi)
    print(f"  A=0 boundary k3_A = {k3min:.10g} (absolute lower bound for A>0); at baseline d2=1.4 the instability boundary is k3 = 0.497025 (relative distance {(0.5-0.497025)/0.5*100:.4f}%)")

    print("\n== 4. Threshold distances for +-relative perturbations ==")
    spec = [("k1", 0), ("k2", 1), ("k3", 2), ("k4", 3), ("k5", 4), ("k6", 5)]
    for name, idx in spec:
        def margin_at(val):
            P = list(par)
            P[idx] = val
            M, _ = margin(tuple(P), d1, d2)
            return M
        v0 = par[idx]
        # search direction: try both sides
        for sgn in (1, -1):
            hi = v0 * (1 + sgn * 0.6)
            if hi <= 0:
                continue
            if margin_at(hi) < 0:
                lo = v0
                for _ in range(200):
                    mid = 0.5 * (lo + hi)
                    if margin_at(mid) > 0:
                        lo = mid
                    else:
                        hi = mid
                rel = (0.5 * (lo + hi) - v0) / v0 * 100
                print(f"  {name}: crosses at relative change {rel:+.4f}% (value {0.5*(lo+hi):.8g})")
        # d2 handled separately

    print("\n== 5. Spectral conventions on 100x100 grid, L=10 ==")
    N = 100
    h = 10.0 / (N - 1)
    modes = []
    for nx in range(0, 40):
        for ny in range(0, 40):
            if nx == 0 and ny == 0:
                continue
            mu = 4.0 / h ** 2 * (math.sin(nx * math.pi / (2 * (N - 1))) ** 2 + math.sin(ny * math.pi / (2 * (N - 1))) ** 2)
            s = d1 * mu  # s = d1 q
            coord = 0.5 * (c['tr'] - (1 + d2 / d1) * s)
            Delta = c['det'] - (d2 * c['A'] + d1 * c['D0']) * s + d1 * d2 * s * s / d1  # check below
            # s = d1*mu -> q = mu -> s = d1 q. use q=mu directly
            tau = c['tr'] - (d1 + d2) * mu
            Delta = c['det'] - (d2 * c['A'] + d1 * c['D0']) * mu + d1 * d2 * mu * mu
            disc = tau * tau - 4 * Delta
            lmax = 0.5 * (tau + math.sqrt(max(disc, 0.0)))
            modes.append((lmax, nx, ny, mu))
    modes.sort(reverse=True)
    print("  top finite-difference modes (lambda, nx, ny, mu):")
    for row in modes[:8]:
        print(f"    {row[0]:.8g}  ({row[1]},{row[2]})  mu={row[3]:.8g}")
    cont = []
    for nx in range(0, 40):
        for ny in range(0, 40):
            if nx == 0 and ny == 0:
                continue
            mu = math.pi ** 2 * (nx * nx + ny * ny) / 100.0
            tau = c['tr'] - (d1 + d2) * mu
            Delta = c['det'] - (d2 * c['A'] + d1 * c['D0']) * mu + d1 * d2 * mu * mu
            lmax = 0.5 * (tau + math.sqrt(max(tau * tau - 4 * Delta, 0.0)))
            cont.append((lmax, nx, ny, mu))
    cont.sort(reverse=True)
    print("  top continuous-Neumann modes:")
    for row in cont[:6]:
        print(f"    {row[0]:.8g}  ({row[1]},{row[2]})  mu={row[3]:.8g}")

    print("\n== 6. Scale law s*(rho) and wavelengths ==")
    print("   rho      s*           k_c        ell/L     numeric k     numeric ell/L")
    for rho in [1.68, 2.0, 5.0, 10.0, 50.0, 100.0, 500.0, 1400.0, 5000.0, 20000.0]:
        cc = dict(c)
        cc['d2'] = d1 * rho
        s, roots = s_star(rho, cc)
        # numerical maximiser
        M, _ = margin(par, d1, cc['d2'])
        if M > 0:
            qn, ln = argmax_lambda(cc)
            sn = d1 * qn
            kn, elln = math.sqrt(qn), 2 * math.pi / math.sqrt(qn)
        else:
            sn = kn = elln = float('nan')
        if s is not None and s > 0:
            kc, ell = math.sqrt(s / d1), 2 * math.pi * math.sqrt(d1 / s)
            print(f"  {rho:8.1f}  {s:.8g}  {kc:.8g}  {ell:.8g}   {kn:.8g}   {elln:.8g}")
        else:
            print(f"  {rho:8.1f}  no stationary root, numeric s={sn:.6g}, k={kn:.6g}, ell={elln:.6g}")
    # log derivatives and limits
    cc = dict(c)
    for rho in [2.0, 10.0, 100.0, 1400.0]:
        eps = 1e-4
        def kc(r):
            c2 = dict(c); c2['d2'] = d1 * r
            s, _ = s_star(r, c2)
            return math.sqrt(s / d1) if s and s > 0 else float('nan')
        d = (math.log(kc(rho * (1 + eps))) - math.log(kc(rho * (1 - eps)))) / (math.log(1 + eps) - math.log(1 - eps))
        print(f"  d ln k_c / d ln rho at rho={rho}: {d:.6g}")
    # limit near threshold
    rc = d2c_val / d1
    print(f"  rho_c = {rc:.8g}")
    for eps in [1e-2, 1e-3]:
        c2 = dict(c); c2['d2'] = d1 * rc * (1 + eps)
        qn, ln = argmax_lambda(c2)
        print(f"  rho = rho_c(1+{eps:g}): k_max = {math.sqrt(qn):.8g} (k- at threshold = {kcm:.8g})")

    print("\n== 7. Admissible-mode counting on LxL square (Neumann cosine basis, n_x,n_y >= 0) ==")
    for L in [5.0, 10.0, 15.0, 20.0]:
        cnt = 0
        nmax = int(2 * L * kcp / math.pi) + 2
        for nx in range(0, nmax + 1):
            for ny in range(0, nmax + 1):
                if nx == 0 and ny == 0:
                    continue
                k = math.pi * math.sqrt(nx * nx + ny * ny) / L
                if kcm < k < kcp:
                    cnt += 1
        asym = L * L * (kcp * kcp - kcm * kcm) / (4 * math.pi)
        print(f"  L={L:4.0f}: exact count={cnt:4d}, asymptotic={asym:8.2f}, N/L^2={cnt/(L*L):.4f}, "
              f"(k+^2-k-^2)/(4pi)={(kcp*kcp-kcm*kcm)/(4*math.pi):.4f}")

    print("\n== 8. CFL for explicit Euler (h=10/99), dt=1e-3 ==")
    for d2v in [1.0, 1.4, 2.3]:
        bound = h * h / (4 * d2v)
        print(f"  d2={d2v}: dt_max=h^2/(4 d2)={bound:.6g}, ratio dt/dt_max={1e-3/bound:.4f}")

    print("\n== 9. Consistency identities of the reported amplitude coefficients ==")
    g1, g2, S0, H0, tau0 = -59174.378, -210542.316, -4.802590e5, -52.196135, 84.504649
    print(f"  g1+2g2 = {g1+2*g2:.6f}  (reported S0 = {S0})")
    print(f"  g2/g1 = {g2/g1:.4f}  (>1 -> subcritical stripe branch)")
    print(f"  H0^2/(4|S0|) = {H0*H0/(4*abs(S0)):.6g}  (saddle-node scale check)")

if __name__ == "__main__":
    main()
