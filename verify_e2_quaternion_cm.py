import numpy as np
import math

def eisenstein_norm(a, b):
    return a * a - a * b + b * b

def eisenstein_conj(z):
    a, b = z
    return (a - b, -b)

def find_curve_and_endomorphism(p):
    pts = []
    for x in range(p):
        rhs = (x * x * x + 7) % p
        for y in range(p):
            if (y * y) % p == rhs:
                pts.append((x, y))
    ell = len(pts) + 1
    betas = [b for b in range(2, p) if pow(b, 3, p) == 1]
    return pts, ell, betas

def ec_mul(k, P, p):
    def ec_add(A, B):
        if A is None: return B
        if B is None: return A
        x1, y1 = A
        x2, y2 = B
        if x1 == x2 and (y1 + y2) % p == 0:
            return None
        if A == B:
            lam = (3 * x1 * x1 * pow(2 * y1, -1, p)) % p
        else:
            lam = ((y2 - y1) * pow(x2 - x1, -1, p)) % p
        x3 = (lam * lam - x1 - x2) % p
        y3 = (lam * (x1 - x3) - y1) % p
        return (x3, y3)

    R, A, k_abs = None, P, abs(k)
    while k_abs > 0:
        if k_abs & 1:
            R = ec_add(R, A)
        A = ec_add(A, A)
        k_abs >>= 1
    if k < 0 and R is not None:
        R = (R[0], (-R[1]) % p)
    return R

omega = np.exp(2j * np.pi / 3)

def log_theta_char_reduced(a, b, w, tau, N=14):
    w = np.asarray(w, dtype=np.complex128)
    im_tau = np.imag(tau)
    m2 = np.round(np.imag(w) / im_tau)
    w_rem = w - m2 * tau
    m1 = np.round(np.real(w_rem))
    w0 = w_rem - m1
    log_pref = -1j * np.pi * (m2 ** 2) * tau - 2j * np.pi * m2 * (w0 + b) + 2j * np.pi * a * m1
    ns = np.arange(-N, N + 1, dtype=np.float64) + a
    n_grid = ns.reshape((-1,) + (1,) * w0.ndim)
    exps = 1j * np.pi * tau * (n_grid ** 2) + 2j * np.pi * n_grid * (w0 + b)
    max_re = np.max(np.real(exps), axis=0)
    sum_shifted = np.sum(np.exp(exps - max_re), axis=0)
    return log_pref + max_re + np.log(sum_shifted)

def log_level2_E(z, tau=omega):
    lt0 = log_theta_char_reduced(0.0, 0.0, 2 * z, 2 * tau)
    lt1 = log_theta_char_reduced(0.5, 0.0, 2 * z, 2 * tau)
    return lt0, lt1

def level2_E2_normalized(z1, z2, tau=omega):
    u0, u1 = log_level2_E(z1, tau)
    v0, v1 = log_level2_E(z2, tau)
    logs = np.stack([u0 + v0, u0 + v1, u1 + v0, u1 + v1], axis=0)
    max_re = np.max(np.real(logs), axis=0, keepdims=True)
    return np.exp(logs - max_re), max_re[0]

def sum_level2_E2_heisenberg(z1, z2, h1, h2, tau=omega):
    im_tau = np.imag(tau)
    b1 = np.imag(h1) / im_tau
    a1 = np.real(h1) - b1 * np.real(tau)
    b2 = np.imag(h2) / im_tau
    a2 = np.real(h2) - b2 * np.real(tau)
    # Exact level-2 Heisenberg translation cocycle on E^2
    log_heis = (2j * np.pi * (b1 ** 2 + b2 ** 2) * tau
                + 4j * np.pi * (b1 * z1 + b2 * z2)
                + 2j * np.pi * (a1 * b1 + a2 * b2))
    w1 = z1 + h1
    w2 = z2 + h2
    u0, u1 = log_level2_E(w1, tau)
    v0, v1 = log_level2_E(w2, tau)
    logs = np.stack([u0 + v0, u0 + v1, u1 + v0, u1 + v1], axis=0) + log_heis[None, :]
    max_re = np.max(np.real(logs))
    return np.sum(np.exp(logs - max_re), axis=1), max_re

for p in [67, 163]:
    pts, ell, betas = find_curve_and_endomorphism(p)
    P = pts[0]
    beta_fp = betas[0]
    phi_P = ((beta_fp * P[0]) % p, P[1])
    lam = next(k for k in range(1, ell) if ec_mul(k, P, p) == phi_P)

    pi_ell = None
    lim = int(math.isqrt(2 * ell)) + 2
    for a in range(-lim, lim + 1):
        for b in range(-lim, lim + 1):
            if eisenstein_norm(a, b) == ell and (a + b * lam) % ell == 0:
                pi_ell = (a, b)
                break
        if pi_ell: break
    pi_c = pi_ell[0] + pi_ell[1] * omega

    x = 17
    bound = int(math.isqrt(2 * ell)) + 1
    small_eisen = [(u, v) for u in range(-bound, bound + 1)
                          for v in range(-bound, bound + 1)
                          if eisenstein_norm(u, v) <= ell]
    found = None
    for alpha in small_eisen:
        na = eisenstein_norm(*alpha)
        if na >= ell: continue
        a_val = (alpha[0] + alpha[1] * lam) % ell
        if a_val == 0: continue
        for beta in small_eisen:
            if na + eisenstein_norm(*beta) != ell: continue
            b_val = (beta[0] + beta[1] * lam) % ell
            if (b_val - x * a_val) % ell != 0: continue
            ca, cb = eisenstein_conj(alpha), eisenstein_conj(beta)
            if ((ca[0] + ca[1] * lam) + x * (cb[0] + cb[1] * lam)) % ell == 0:
                found = (alpha, beta)
                break
        if found: break

    alpha, beta = found
    ac = alpha[0] + alpha[1] * omega
    bc = beta[0] + beta[1] * omega
    Phi = np.array([[bc, -ac], [np.conj(ac), np.conj(bc)]], dtype=np.complex128)

    # Full kernel ker(Phi) = (1/ell) * Phi^dagger * Lambda^2 (size ell^2)
    us = np.arange(ell, dtype=np.float64)
    vs = np.arange(ell, dtype=np.float64)
    UU, VV = np.meshgrid(us, vs, indexing='ij')
    UU, VV = UU.ravel(), VV.ravel()
    g1 = np.array([np.conj(bc), -np.conj(ac)]) / ell
    g2 = np.array([ac, bc]) / ell
    h1_full = UU * g1[0] + VV * g2[0]
    h2_full = UU * g1[1] + VV * g2[1]

    tors3 = [(r + s * omega) / 3.0 for r in range(3) for s in range(3)]
    grid_Z = [(z1, z2) for z1 in tors3 for z2 in tors3]

    ratios_full = []
    for (z1, z2) in grid_Z:
        s_vec, _ = sum_level2_E2_heisenberg(z1, z2, h1_full, h2_full)
        PZ = Phi @ np.array([z1, z2])
        th_PZ, _ = level2_E2_normalized(PZ[0], PZ[1])
        if np.min(np.abs(s_vec)) > 1e-4 and np.min(np.abs(th_PZ)) > 1e-4:
            r_vec = s_vec / th_PZ
            ratios_full.append(r_vec / r_vec[0])
    ratios_full = np.array(ratios_full)
    spread_full = np.max(np.abs(ratios_full - ratios_full[0]))

    # Rank-1 Gamma_x coset invariance under shift by 3 * generator
    h1_g = us / pi_c
    h2_g = (x * us) / pi_c
    inv_errs = []
    shift1, shift2 = 3.0 / pi_c, (3.0 * x) / pi_c
    for (z1, z2) in grid_Z[:15]:
        s0, _ = sum_level2_E2_heisenberg(z1, z2, h1_g, h2_g)
        s1, _ = sum_level2_E2_heisenberg(z1 + shift1, z2 + shift2, h1_g, h2_g)
        r_vec = s1 / s0
        inv_errs.append(np.max(np.abs(r_vec / r_vec[0] - 1.0)))

    print(f"p={p}, ell={ell}: full_ker_proj_spread={spread_full:.4e}, gamma_x_coset_inv={max(inv_errs):.4e}")
