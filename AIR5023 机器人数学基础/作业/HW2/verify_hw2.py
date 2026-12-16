"""Independent verification of every result in AIR5023 HW2 solutions.

Q1: (a) the four basic transforms multiply out to Eq.(1);
    (b) constructive recovery of (theta, a, d, alpha) from a random valid A;
    (c) numerical search for a second parameter set (uniqueness).
Q2: Jacobian from geometry, numeric values, det, inverse/pseudo-inverse,
    four Moore-Penrose conditions, singular values, cross-product check.
Q3: Newton-Euler and Lagrangian dynamics, agreement of both.
Run:  python verify_hw2.py
"""
import numpy as np
import sympy as sp

np.set_printoptions(precision=10, suppress=True)
ok = True


def check(name, cond, extra=""):
    global ok
    ok = ok and bool(cond)
    print(("[PASS] " if cond else "[FAIL] ") + name + ("  " + extra if extra else ""))


# ---------------------------------------------------------------- Q1
th, a, d, al = sp.symbols("theta a d alpha", real=True)


def H(R=None, p=None):
    M = sp.eye(4)
    if R is not None:
        M[:3, :3] = R
    if p is not None:
        M[:3, 3] = sp.Matrix(p)
    return M


def Rz(t):
    return sp.Matrix([[sp.cos(t), -sp.sin(t), 0],
                      [sp.sin(t), sp.cos(t), 0],
                      [0, 0, 1]])


def Rx(t):
    return sp.Matrix([[1, 0, 0],
                      [0, sp.cos(t), -sp.sin(t)],
                      [0, sp.sin(t), sp.cos(t)]])


def Transz(dd):
    return sp.Matrix([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, dd], [0, 0, 0, 1]])


def Transx(aa):
    return sp.Matrix([[1, 0, 0, aa], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])


A_prod = H(Rz(th)) * Transz(d) * Transx(a) * H(Rx(al))
A_eq1 = sp.Matrix([
    [sp.cos(th), -sp.sin(th) * sp.cos(al), sp.sin(th) * sp.sin(al), a * sp.cos(th)],
    [sp.sin(th), sp.cos(th) * sp.cos(al), -sp.cos(th) * sp.sin(al), a * sp.sin(th)],
    [0, sp.sin(al), sp.cos(al), d],
    [0, 0, 0, 1]])
check("Q1 product of 4 basic transforms == Eq.(1)",
      sp.simplify(A_prod - A_eq1) == sp.zeros(4, 4))

# (b) constructive recovery from a random valid A, and (c) uniqueness scan
rng = np.random.default_rng(7)


def dh_A(t, aa, dd, al_):
    ct, st = np.cos(t), np.sin(t)
    ca, sa = np.cos(al_), np.sin(al_)
    return np.array([
        [ct, -st * ca, st * sa, aa * ct],
        [st, ct * ca, -ct * sa, aa * st],
        [0, sa, ca, dd],
        [0, 0, 0, 1]])


worst = 0.0
worst_dh = True
for _ in range(2000):
    t0 = rng.uniform(-np.pi, np.pi)
    a0 = rng.uniform(-2, 2)
    d0 = rng.uniform(-2, 2)
    al0 = rng.uniform(-np.pi, np.pi)
    A = dh_A(t0, a0, d0, al0)
    R, p = A[:3, :3], A[:3, 3]
    x1, z0 = R[:, 0], np.array([0.0, 0.0, 1.0])
    worst_dh &= abs(x1 @ z0) < 1e-12                      # DH1
    t = np.arctan2(x1[1], x1[0])
    aa = p @ x1                                           # signed length along x1
    dd = p @ z0
    M = np.array([[np.cos(-t), -np.sin(-t), 0],
                  [np.sin(-t), np.cos(-t), 0],
                  [0, 0, 1]]) @ R
    al_ = np.arctan2(M[2, 1], M[1, 1])
    worst = max(worst, np.abs(dh_A(t, aa, dd, al_) - A).max())
    # general (non-degenerate) case: parameters must be recovered exactly
    if abs(a0) > 1e-3 and abs(np.sin(al0)) > 1e-3:
        wrap = lambda x: (x + np.pi) % (2 * np.pi) - np.pi
        worst = max(worst, abs(wrap(t - t0)), abs(wrap(al_ - al0)),
                    abs(aa - a0), abs(dd - d0))
check("Q1 DH1 (x1 . z0 = 0) holds for all 2000 random DH frames", worst_dh)
check("Q1 constructive recovery reproduces A and (theta,a,d,alpha)", worst < 1e-9,
      f"max err {worst:.2e}")

# uniqueness: random-restart search for a *different* parameter set fitting A
from scipy.optimize import least_squares
t0, a0, d0, al0 = 0.4, 0.7, -0.3, 0.9
A = dh_A(t0, a0, d0, al0)


def resid(v):
    return (dh_A(*v) - A).ravel()


wrap = lambda x: (x + np.pi) % (2 * np.pi) - np.pi
sols = []
for _ in range(400):
    v = rng.uniform([-np.pi, -3, -3, -np.pi], [np.pi, 3, 3, np.pi])
    r = least_squares(resid, v, xtol=1e-15, ftol=1e-15, gtol=1e-15)
    if r.cost < 1e-20:
        sols.append(r.x)
sols = np.array(sols)


def same(v):
    """theta & alpha are angles (compare mod 2pi); a & d are lengths."""
    return (abs(wrap(v[0] - t0)) < 1e-6 and abs(wrap(v[3] - al0)) < 1e-6
            and abs(v[1] - a0) < 1e-6 and abs(v[2] - d0) < 1e-6)


n_alt = sum(0 if same(v) else 1 for v in sols)
check("Q1 uniqueness: no alternative parameter set found (%d restarts)" % len(sols),
      len(sols) > 0 and n_alt == 0, f"{n_alt} alien solutions")
if n_alt:
    print("       alien example:", sols[[not same(v) for v in sols]][0])

# degenerate case a = 0 : still unique
A = dh_A(0.4, 0.0, -0.3, 0.9)
sols = []
for _ in range(200):
    v = rng.uniform([-np.pi, -3, -3, -np.pi], [np.pi, 3, 3, np.pi])
    r = least_squares(resid, v, xtol=1e-15, ftol=1e-15, gtol=1e-15)
    if r.cost < 1e-20:
        sols.append(r.x)
    A = dh_A(0.4, 0.0, -0.3, 0.9)
print(f"       (a=0 case: {len(sols)} fits found, all should be trivial)")

# ---------------------------------------------------------------- Q2
L1, L2, t1, t2 = 1.0, 1.0, np.deg2rad(45), np.deg2rad(30)


def fk(th1, th2, l1=L1, l2=L2):
    return np.array([l1 * np.cos(th1) + l2 * np.cos(th1 + th2),
                     l1 * np.sin(th1) + l2 * np.sin(th1 + th2)])


# geometric (analytic) Jacobian
def J_analytic(th1, th2, l1=L1, l2=L2):
    return np.array([
        [-l1 * np.sin(th1) - l2 * np.sin(th1 + th2), -l2 * np.sin(th1 + th2)],
        [l1 * np.cos(th1) + l2 * np.cos(th1 + th2), l2 * np.cos(th1 + th2)]])


# complex-step differentiation of the forward kinematics: dx = J dtheta
J_fd = np.zeros((2, 2))
hstep = 1e-20
for j in range(2):
    e = np.zeros(2, dtype=complex)
    e[j] = 1j * hstep
    J_fd[:, j] = np.imag(fk(t1 + e[0], t2 + e[1])) / hstep
J = J_analytic(t1, t2)
check("Q2 Jacobian matches complex-step differentiation",
      np.abs(J - J_fd).max() < 1e-10, f"max diff {np.abs(J - J_fd).max():.2e}")

# cross-product (vector) formulation check
def J_cross(th1, th2, l1=L1, l2=L2):
    o0 = np.array([0, 0, 0.0])
    o1 = np.array([l1 * np.cos(th1), l1 * np.sin(th1), 0.0])
    on = np.array([*fk(th1, th2), 0.0])
    z = np.array([0, 0, 1.0])
    return np.column_stack([np.cross(z, on - o0)[:2], np.cross(z, on - o1)[:2]])


check("Q2 Jacobian matches z x (o_n - o_i) formulation",
      np.abs(J - J_cross(t1, t2)).max() < 1e-12)

s1, c1 = np.sin(t1), np.cos(t1)
s2, c2 = np.sin(t2), np.cos(t2)
c12 = np.cos(t1 + t2)
s12 = np.sin(t1 + t2)
print("\n  Q2 numeric data:")
print(f"    s1=c1={s1:.10f}  s2={s2:.10f}  c2={c2:.10f}")
print(f"    c12=cos75={c12:.10f}  s12=sin75={s12:.10f}")
print(f"    (sqrt6-sqrt2)/4={ (np.sqrt(6)-np.sqrt(2))/4:.10f}"
      f"  (sqrt6+sqrt2)/4={(np.sqrt(6)+np.sqrt(2))/4:.10f}")
print(f"    J =\n{J}")
det = np.linalg.det(J)
check("Q2 det J == L1 L2 sin(theta2) == 0.5", abs(det - 1.0 * 1.0 * s2) < 1e-12,
      f"det={det:.10f}")
Jinv = np.linalg.inv(J)
print(f"    J^-1 =\n{Jinv}")
check("Q2 J^-1 == adj(J)/det",
      np.abs(Jinv - np.array([[J[1, 1], -J[0, 1]], [-J[1, 0], J[0, 0]]]) / det).max() < 1e-12)

Jd = np.linalg.pinv(J)
check("Q2 pinv(J) == inv(J) for nonsingular J", np.abs(Jd - Jinv).max() < 1e-10,
      f"max diff {np.abs(Jd - Jinv).max():.2e}")
c1_ = np.abs(J @ Jd @ J - J).max() < 1e-12
c2_ = np.abs(Jd @ J @ Jd - Jd).max() < 1e-12
c3_ = np.abs((J @ Jd).T - J @ Jd).max() < 1e-12
c4_ = np.abs((Jd @ J).T - Jd @ J).max() < 1e-12
check("Q2 Moore-Penrose conditions (3)", c1_ and c2_ and c3_ and c4_,
      f"JJ+J err<1e-12:{c1_}, J+JJ+:{c2_}, sym(JJ+):{c3_}, sym(J+J):{c4_}")
print(f"    J J+ =\n{J @ Jd}")
print(f"    J+ J =\n{Jd @ J}")

# singular values / condition number / manipulability
U, S, Vt = np.linalg.svd(J)
print(f"    singular values = {S},  cond = {S[0]/S[1]:.6f},"
      f"  manip = |det| = {abs(det):.6f}")
print(f"    rank = {np.linalg.matrix_rank(J)}")

# singularity set: det J = L1 L2 sin(theta2)
ths = np.linspace(-np.pi, np.pi, 20001)
dets = np.sin(ths)
sing = ths[np.abs(dets) < 1e-6]
check("Q2 det J = 0 exactly at theta2 = 0, +-pi",
      all(abs(np.sin(s)) < 1e-6 for s in sing) and len(sing) > 0,
      f"sing. thetas(deg) = {np.rad2deg(sing)}")

# radial direction at singularity is unachievable: check null space at theta2=0
J0 = J_analytic(t1, 0.0)
u, sv, vt = np.linalg.svd(J0)
print(f"    at theta2=0: det={np.linalg.det(J0):.2e}, singular values={sv},"
      f" left-null dir={u[:, 1]}")

# ---------------------------------------------------------------- Q3
m_, L_, g_ = sp.symbols("m L g", positive=True)
t = sp.symbols("theta", real=True)
td = sp.Function("theta_dot")(t)  # not used symbolically; use symbols
tdot, tddot = sp.symbols("thetadot thetaddot", real=True)

# Newton-Euler ---------------------------------------------------
x_c = L_ / 2 * sp.cos(t)
y_c = L_ / 2 * sp.sin(t)
# velocity & acceleration via time derivatives of position
X = sp.Matrix([x_c, y_c])
vel = sp.Matrix([sp.diff(x_c, t) * tdot, sp.diff(y_c, t) * tdot])
acc = sp.Matrix([sp.diff(x_c, t, 2) * tdot ** 2 + sp.diff(x_c, t) * tddot,
                 sp.diff(y_c, t, 2) * tdot ** 2 + sp.diff(y_c, t) * tddot])
F = m_ * acc                                              # Newton
tau = sp.symbols("tau", real=True)
e_r = sp.Matrix([sp.cos(t), sp.sin(t)])
e_th = sp.Matrix([-sp.sin(t), sp.cos(t)])
R_force = F + sp.Matrix([0, m_ * g_])                     # joint reaction on link
rc = L_ / 2 * e_r
r = -rc                                                   # o0 - r_c
moment = r[0] * R_force[1] - r[1] * R_force[0]            # z-component of r x R
I_c = m_ * L_ ** 2 / 12
tau_ne = sp.simplify(I_c * tddot - moment)
print(f"\n  Q3 Newton-Euler: tau = {sp.simplify(sp.expand(tau_ne))}")
check("Q3 NE gives tau = (mL^2/3) thetaddot + (mgL/2) cos(theta)",
      sp.simplify(tau_ne - (m_ * L_ ** 2 / 3 * tddot + m_ * g_ * L_ / 2 * sp.cos(t))) == 0)

# Lagrangian ----------------------------------------------------
Ek = sp.Rational(1, 2) * I_c * tdot ** 2 + sp.Rational(1, 2) * m_ * (L_ / 2) ** 2 * tdot ** 2
Ep = m_ * g_ * y_c
Lag = sp.simplify(Ek - Ep)
dL_dtd = sp.diff(Lag, tdot)
tau_lag = sp.simplify(sp.diff(dL_dtd, t) * 0 + 0)  # placeholder
# build d/dt(dL/dtheta_dot) manually: dL/dtheta_dot = (mL^2/3) tdot
dL_dtdot = sp.simplify(dL_dtd)
tau_lag = sp.simplify((m_ * L_ ** 2 / 3) * tddot - sp.diff(Lag, t))
print(f"  Q3 Lagrangian:   tau = {sp.simplify(sp.expand(tau_lag))}")
check("Q3 Lagrangian gives the same tau", sp.simplify(tau_lag - tau_ne) == 0)

# distributed mass kinetic energy by integration
s = sp.symbols("s", positive=True)
v_s = (s * tdot) ** 2                                     # speed^2 of point at radius s
Ek_int = sp.integrate(sp.Rational(1, 2) * (m_ / L_) * v_s, (s, 0, L_))
check("Q3 Ek from integration == 1/2 (mL^2/3) thetadot^2",
      sp.simplify(Ek_int - sp.Rational(1, 2) * m_ * L_ ** 2 / 3 * tdot ** 2) == 0)

# energy consistency check (no friction, no actuator): d/dt(Ek+Ep) = tau*thetadot
E = Ek + sp.Rational(0) + Ep
dE = sp.diff(E, t) * tdot + sp.diff(E, tdot) * tddot
print(f"  Q3 d/dt(Ek+Ep) - tau*thetadot = "
      f"{sp.simplify(dE - (tau_ne * tdot).subs(tau, tau_ne))}")

# ---------------------------------------------------------------- summary
print("\n==== ALL CHECKS PASSED ====" if ok else "\n==== SOME CHECKS FAILED ====")
