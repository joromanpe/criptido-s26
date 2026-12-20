#!/usr/bin/env python3
"""CRIPTIDO-S26 r04 (Gemini): verificador del Lema general para 11 familias (K <= 200).
Biblioteca estandar, solo enteros. Ejecutar: python3 -I verificar_paso4_r04.py
"""

def v2(x):
    return (x & -x).bit_length() - 1

def f(Q):
    v = v2(Q)
    o = Q >> v
    if o == 1:
        return None
    if o == 3:
        return Q + v + 3
    return Q + v + (o - 1) // 2

def preimagenes_exactas(T):
    """Todas las Q >= 2 con f(Q) = T barriendo todo v con 2^v <= T (sin usar V)."""
    res = set()
    v = 0
    while (1 << v) <= T:
        num = 2 * T + 1 - 2 * v
        den = (1 << (v + 1)) + 1
        if num > 0 and num % den == 0:
            o = num // den
            if o >= 5 and (o & 1) == 1:
                res.add(o << v)
        if 3 * (1 << v) + v + 3 == T:
            res.add(3 << v)
        v += 1
    return sorted(res)

def siguiente_familia(a, b, c, v):
    """Parametros (a', b', c') del apartado (iii)."""
    d = (1 << (v + 1)) + 1
    return (a << (v + 1), (2 * b + c - 2 * c * v) << v, c * d)

def V_explicito(a, b, c):
    """Cota exacta V(a,b,c) = max(V1, V2) y cota cerrada V_cota(a,b,c) del Lema general."""
    A = abs(a)
    B = abs(2 * b + c)
    V1 = (B + A) // (2 * c)
    W = A * (A + B)
    U = 2 * A * c
    v = 0
    while (1 << v) <= W + U * v:
        v += 1
    V2 = v - 1
    V_cota = max(V1, W.bit_length(), 2 * U.bit_length() + 1)
    assert V2 <= V_cota
    return max(V1, V2), V_cota

def V_rama_o3(a, b, c):
    """Cota explicita sobre v para la rama o = 3 (caso a > 0)."""
    assert a > 0
    V_eq = abs(b - 3 * c) // c
    W = (a + 1) * abs(3 * c - b) + 1
    U = (a + 1) * c
    v = 0
    while (1 << v) <= W + U * v:
        v += 1
    return max(V_eq, v - 1)

print("CRIPTIDO-S26 r04 — Verificacion del Lema general (Gemini)")
print("=" * 78)

# [1] Validacion por fuerza bruta de monotonia y preimagenes_exactas para T < 2^15
LIM = 1 << 15
inv_bruta = {}
for Q in range(2, LIM):
    y = f(Q)
    if y is not None:
        assert y > Q
        if y < LIM:
            inv_bruta.setdefault(y, []).append(Q)
for T in range(2, LIM):
    assert preimagenes_exactas(T) == sorted(inv_bruta.get(T, [])), T
print(f"[1] Monotonia y preimagenes_exactas == fuerza bruta para todo T < {LIM}: OK")

# [2] Definicion de las 11 familias: 2^K, 2 puertas, 7 familias de paso 2, y 3*2^K
d1 = (2, 1, 3)     # D_K para K par, K >= 4
d2 = (4, -2, 5)    # D_K para K = 3 mod 4, K >= 7
familias = [
    ("2^K",                1,  0, 1,  0,  1,  0),
    ("Puerta I (par)",    *d1,        0,  2,  4),
    ("Puerta II (3m4)",   *d2,        3,  4,  7),
    ("P2 I  v=0 (0m6)",   *siguiente_familia(*d1, 0),  0,  6,  6),
    ("P2 I  v=1 (2m4)",   *siguiente_familia(*d1, 1),  2,  4,  6),
    ("P2 I  v=2 (14m18)", *siguiente_familia(*d1, 2), 14, 18, 14),
    ("P2 I  v=3 (4m8)",   *siguiente_familia(*d1, 3),  4,  8, 12),
    ("P2 II v=1 (11m20)", *siguiente_familia(*d2, 1), 11, 20, 11),
    ("P2 II v=2 (3m12)",  *siguiente_familia(*d2, 2),  3, 12, 15),
    ("P2 II v=5 (7m60)",  *siguiente_familia(*d2, 5),  7, 60, 67),
    ("3*2^K",              3,  0, 1,  0,  1,  0),
]

# [3] Comprobacion para K <= 200: v <= V, forma (iii) y rama o = 3
K_MAX = 200
print(f"[2] Comprobacion en las 11 familias para K <= {K_MAX} (preimagenes sin truncar v):")
print(f"    {'Familia':18s} | {'(a, b, c)':>16s} | {'V':>2s} {'Vc':>2s} | {'K_ev':>4s} {'pre':>4s} | {'max_v':>5s} | {'o=3':>5s}")
print("    " + "-" * 72)

total_K = 0
total_pre_o5 = 0
o3_hits = []

for nombre, a, b, c, r, M, K0 in familias:
    assert a != 0 and c > 0 and (c & 1) == 1
    V, Vc = V_explicito(a, b, c)
    Vo3 = V_rama_o3(a, b, c)
    A, B = abs(a), abs(2 * b + c)
    for vv in range(V + 1, 251):
        assert (1 << vv) > A * (A + B + 2 * c * vv)
        assert 2 * c * vv > B + A

    k_eval = 0
    pre_o5 = 0
    pre_o3 = 0
    max_v = -1

    for K in range(K0, K_MAX + 1):
        if K % M != r:
            continue
        k_eval += 1
        num = a * (1 << K) + b
        assert num % c == 0, f"No entero en {nombre}, K={K}"
        T = num // c
        pres = preimagenes_exactas(T)
        for Q in pres:
            assert f(Q) == T
            v = v2(Q)
            o = Q >> v
            if o == 3:
                assert v <= Vo3
                pre_o3 += 1
                o3_hits.append((nombre, K, Q))
            else:
                assert o >= 5 and (o & 1) == 1
                assert v <= V <= Vc, f"Fallo (i) en {nombre}, K={K}: v={v} > V={V}"
                if v > max_v:
                    max_v = v
                ap, bp, cp = siguiente_familia(a, b, c, v)
                assert ap != 0 and cp > 0 and (cp & 1) == 1
                assert ap * (1 << K) + bp == Q * cp, f"Fallo (iii) en {nombre}, K={K}, Q={Q}"
                pre_o5 += 1

    total_K += k_eval
    total_pre_o5 += pre_o5
    mv_str = str(max_v) if max_v >= 0 else "-"
    abc_str = f"({a},{b},{c})"
    print(f"    {nombre:18s} | {abc_str:>16s} | {V:2d} {Vc:2d} | {k_eval:4d} {pre_o5:4d} | {mv_str:>5s} | {pre_o3:5d}")

assert o3_hits == [("3*2^K", 1, 3)], o3_hits
print("    " + "-" * 72)
print(f"[3] Resumen: {total_K} valores de K evaluados; {total_pre_o5} preimagenes (o>=5) cumplen v<=V y (iii);")
print(f"    rama o=3: {o3_hits} (cumple v<=Vo3). TODO OK")
print("=" * 78)
print("FIN verificacion r04")
