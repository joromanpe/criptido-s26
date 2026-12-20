#!/usr/bin/env python3
"""CRIPTIDO-S26 r07 (Gemini): verificador del Teorema de ley promediada de
preimagenes y valoraciones (Lemas 1, 2 y 3, cotas exactas de lambda y contraste
directo hasta X = 200000).
Biblioteca estandar, solo enteros y Fraction (sin float).
Ejecutar: python3 -I verificar_paso7_r07.py
"""
import itertools
import math
from fractions import Fraction

def v2(x):
    return (x & -x).bit_length() - 1

def g(x):
    """Aplicacion afin pura de la rama principal, definida para todo x >= 1."""
    v = v2(x)
    o = x >> v
    return x + v + (o - 1) // 2

def f(Q):
    """Aplicacion del criptido para Q >= 2 (None si Q es potencia de 2)."""
    v = v2(Q)
    o = Q >> v
    if o == 1:
        return None
    if o == 3:
        return Q + v + 3
    return Q + v + (o - 1) // 2

def parametros_cilindro(vs):
    """Calcula (S, D, r, E) del Lema 1 para una tupla vs = (v_0, ..., v_{n-1})."""
    S, D, r, E = 0, 1, 1, 1
    for v in vs:
        mod = 1 << (v + 1)
        m0 = (((1 << v) - E) * pow(D, -1, mod)) % mod
        r_n = (m0 << S) + r
        val = D * m0 + E
        assert v2(val) == v
        E_n = g(val)
        S += v + 1
        D *= (1 << (v + 1)) + 1
        r, E = r_n, E_n
        assert 1 <= r <= (1 << S) and E >= 1
    return S, D, r, E

def dec_trunc(frac, digitos=8):
    """Expansion decimal truncada con aritmetica entera exacta (sin float)."""
    ent = frac.numerator // frac.denominator
    rem = frac.numerator % frac.denominator
    dec = (rem * (10 ** digitos)) // frac.denominator
    return f"{ent}.{dec:0{digitos}d}"

print("CRIPTIDO-S26 r07 — Verificacion del Teorema de ley promediada (Gemini)")
print("=" * 84)

# [1] Cotas exactas en Fraction para lambda = sum_{v>=0} 1/(2^(v+1)+1) y 1/(1-lambda)
K_SUM = 60
lam_lo = sum(Fraction(1, (1 << (v + 1)) + 1) for v in range(K_SUM))
lam_hi = lam_lo + Fraction(1, 1 << K_SUM)
assert lam_hi < Fraction(47, 60) < 1
assert dec_trunc(lam_lo, 12) == dec_trunc(lam_hi, 12)
inv_lo = Fraction(1, 1) / (1 - lam_lo)
inv_hi = Fraction(1, 1) / (1 - lam_hi)
assert dec_trunc(inv_lo, 12) == dec_trunc(inv_hi, 12)
print("[1] Constante lambda = sum_{v>=0} 1/(2^(v+1)+1) acotada en Fraction (K=60):")
print(f"    lambda       = {dec_trunc(lam_lo, 12)}...  (cota elemental: lambda < 47/60 < 1)")
print(f"    1/(1-lambda) = {dec_trunc(inv_lo, 12)}...")

# [2] Comprobacion exhaustiva del Lema 1 (cilindros exactos de g y f)
casos_l1 = 0
for n in range(1, 5):
    for vs in itertools.product(range(4), repeat=n):
        S, D, r, E = parametros_cilindro(vs)
        for m in range(6):
            Q = (m << S) + r
            x = Q
            for i, vi in enumerate(vs):
                assert v2(x) == vi
                if m >= 2:
                    assert (x >> vi) >= 5
                x = g(x)
            assert x == D * m + E
            if m >= 2:
                y = Q
                for _ in range(n):
                    y = f(y)
                    assert y is not None
                assert y == D * m + E
            casos_l1 += 1
print(f"[2] Lema 1 (cilindros afines de g y f): {casos_l1} casos (n=1..4, v_i<=3, m<=5): OK")

# [3] Medicion directa en [2, X] con X = 200000: N_n(X), B_3(X,n), R(X,n,L),
#     proporciones por valoracion v, imagen f^n(N) y tamano medio de B_f(T).
X = 200_000
N_MAX = 6
log2_X = X.bit_length() - 1  # floor(log2(X))

N_n = [0] * (N_MAX + 1)
B3_n = [0] * (N_MAX + 1)
N_nv = [[0] * 4 for _ in range(N_MAX + 1)]  # N_n^{(0, v)}(X) para v = 0..3
img_n = [set() for _ in range(N_MAX + 1)]
L_TEST = 12
R_nL = [0] * (N_MAX + 1)
total_pares_arbol = 0

for Q in range(2, X + 1):
    x = Q
    n = 0
    v_Q = v2(Q)
    toco_o3 = False
    S_acum = 0
    while x is not None and x <= X:
        total_pares_arbol += 1
        if n <= N_MAX:
            N_n[n] += 1
            img_n[n].add(x)
            if n >= 1:
                if toco_o3:
                    B3_n[n] += 1
                elif S_acum > L_TEST:
                    R_nL[n] += 1
                if v_Q < 4:
                    N_nv[n][v_Q] += 1
        if n < N_MAX:
            vx = v2(x)
            ox = x >> vx
            if ox == 3:
                toco_o3 = True
            S_acum += vx + 1
        x = f(x)
        n += 1

print(f"[3] Comprobacion directa sobre todo Q en [2, {X}] (floor(log2 X) = {log2_X}):")
print("    n |  N_n(X) | N_n(X)/X | lambda^n | |f^n(N)n[2,X]|/X | B3(X,n) <= cota_L2  | R(X,n,12) <= cota_L3")
print("    " + "-" * 97)
for n in range(1, N_MAX + 1):
    cota_l2 = sum((log2_X + 1) ** (i + 1) for i in range(n))
    cota_l3 = (X // (1 << L_TEST) + 1) * sum(math.comb(L_TEST, j) for j in range(n))
    assert B3_n[n] <= cota_l2
    assert R_nL[n] <= cota_l3
    assert len(img_n[n]) <= N_n[n]
    frac_N = Fraction(N_n[n], X)
    frac_img = Fraction(len(img_n[n]), X)
    lam_n = lam_lo ** n
    print(
        f"    {n} | {N_n[n]:7d} | {dec_trunc(frac_N, 6)} | {dec_trunc(lam_n, 6)} "
        f"|         {dec_trunc(frac_img, 6)} | {B3_n[n]:7d} <= {cota_l2:<8d} | {R_nL[n]:9d} <= {cota_l3:<7d}"
    )

print()
print(f"[4] Ley de valoraciones N_n^(0,v)(X) / N_{{n-1}}(X) frente a 1/(2^(v+1)+1) en X = {X}:")
print("    n | v=0 (1/3=0.333333) | v=1 (1/5=0.200000) | v=2 (1/9=0.111111) | v=3 (1/17=0.058823)")
print("    " + "-" * 86)
for n in range(1, N_MAX + 1):
    vals = [dec_trunc(Fraction(N_nv[n][v], N_n[n - 1]), 6) for v in range(4)]
    print(f"    {n} |           {vals[0]} |           {vals[1]} |           {vals[2]} |            {vals[3]}")

# [5] Tamano medio empirico del arbol inverso B_f(T) sobre T in [2, X] frente a 1/(1-lambda)
media_arbol = Fraction(total_pares_arbol, X)
print()
print(f"[5] Tamano medio empirico de |B_f(T)| en [2, {X}]:")
print(
    f"    (1/X) * sum_{{T=2}}^X |B_f(T)| = {total_pares_arbol}/{X} = {dec_trunc(media_arbol, 6)} "
    f"(cota inferior asintotica 1/(1-lambda) = {dec_trunc(inv_lo, 6)})"
)

# [6] Comprobacion de la ley forward Geom(1/2): f^n(Q) definido para Q in [2, X]
cnt_fwd = [{} for _ in range(4)]
for Q in range(2, X + 1):
    x = Q
    vs = []
    for step in range(3):
        x_next = f(x)
        if x_next is None:
            break
        vs.append(v2(x))
        t = tuple(vs)
        if all(u <= 1 for u in t):
            cnt_fwd[step + 1][t] = cnt_fwd[step + 1].get(t, 0) + 1
        x = x_next

print()
print(f"[6] Ley forward Geom(1/2) en Q in [2, {X}] (f^n(Q) definido, v_i in {{0,1}}):")
for t in [(0,), (1,), (0, 0), (0, 1), (1, 0), (1, 1), (0, 0, 0), (0, 1, 0)]:
    n = len(t)
    S = sum(u + 1 for u in t)
    obs = Fraction(cnt_fwd[n].get(t, 0), X)
    teo = Fraction(1, 1 << S)
    print(f"    v={str(t):9s}: obs = {dec_trunc(obs, 6)} | teo = 1/{1 << S:<2d} = {dec_trunc(teo, 6)}")

print("=" * 84)
print("FIN verificacion r07")
