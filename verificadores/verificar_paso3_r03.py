#!/usr/bin/env python3
"""CRIPTIDO-S26 r03 (Gemini): verificador de preimagenes de T = 3*2^K para K = 0..500.
Biblioteca estandar, solo enteros. Ejecutar: python3 -I verificar_paso3_r03.py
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
    """Todas las Q >= 2 con f(Q) = T usando las ecuaciones exactas de ambas ramas."""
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

def preimagenes_teorema(K):
    """Preimagenes de 3*2^K segun el teorema."""
    T = 3 << K
    res = []
    if K == 1:
        res.append(3)
    vs = []
    if K >= 4 and K % 4 == 0:
        vs.append(1)
    if K >= 3 and K % 2 == 1:
        vs.append(2)
    if K % 8 == 5:
        vs.append(3)
    for v in vs:
        num = 2 * T + 1 - 2 * v
        den = (1 << (v + 1)) + 1
        assert num % den == 0
        o = num // den
        assert o >= 5 and (o & 1) == 1
        res.append(o << v)
    return sorted(res)

print("CRIPTIDO-S26 r03 — Verificacion de preimagenes de T = 3*2^K (Gemini)")
print("=" * 72)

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
print(f"[1] Monotonia y preimagenes_exactas == fuerza bruta para T < {LIM}: OK")

# [2] Rama o = 3: 3*2^v + v + 3 = 3*2^K solo tiene solucion v = 0 (K = 1, Q = 3)
for v in range(0, 501):
    val = 3 * (1 << v) + v + 3
    if v == 0:
        assert val == 6
    else:
        assert 3 * (1 << v) > v + 3
        assert not (val % 3 == 0 and ((val // 3) & ((val // 3) - 1)) == 0)
print("[2] Rama o = 3: solo v=0 (Q=3, f(3)=6=3*2^1) para v = 0..500: OK")

# [3] Cota estricta |S| < 2d y lemas de desigualdad para v = 0..500
for v in range(0, 501):
    d = (1 << (v + 1)) + 1
    assert abs(3 * (1 << v) + 1 - 2 * v) < 2 * d
    assert abs(-3 * (1 << v) + 1 - 2 * v) < 2 * d
    if v >= 3:
        assert (1 << v) > 2 * v
    if v >= 4:
        assert (1 << v) > 4 * v - 4
print("[3] Cota |S| < 2d y desigualdades auxiliares verificadas para v = 0..500: OK")

# [4] Verificacion del teorema para todo K = 0..500
cuentas = {
    "v=1 (K=0 mod 4, K>=4)": 0,
    "v=2 (K impar, K>=3)": 0,
    "v=3 (K=5 mod 8)": 0,
    "o=3 (Q=3, K=1)": 0,
    "sin preimagen": 0,
    "dos preimagenes (K=5 mod 8)": 0,
}
for K in range(0, 501):
    T = 3 << K
    reales = preimagenes_exactas(T)
    esperadas = preimagenes_teorema(K)
    assert reales == esperadas, f"Desajuste en K={K}: {reales} != {esperadas}"
    if not reales:
        cuentas["sin preimagen"] += 1
        assert K == 0 or K % 4 == 2
    if len(reales) == 2:
        cuentas["dos preimagenes (K=5 mod 8)"] += 1
        assert K % 8 == 5
    for Q in reales:
        v = v2(Q)
        o = Q >> v
        assert Q >= 2 and (o & 1) == 1 and f(Q) == T
        if o == 3:
            assert Q == 3 and K == 1
            cuentas["o=3 (Q=3, K=1)"] += 1
        else:
            assert o >= 5
            if v == 1:
                cuentas["v=1 (K=0 mod 4, K>=4)"] += 1
            elif v == 2:
                cuentas["v=2 (K impar, K>=3)"] += 1
            elif v == 3:
                cuentas["v=3 (K=5 mod 8)"] += 1
            else:
                raise AssertionError(f"v inesperado: {v} en K={K}")

print("[4] Teorema verificado para todo K = 0..500 (501 valores): OK")
for k, cnt in cuentas.items():
    print(f"    {k:30s}: {cnt:3d}")

# [5] Resumen explicito para K = 0..10 y fronteras excluidas por o < 5
assert (3 * (1 << 1) + 1 - 2 * 1) == 1 * ((1 << 2) + 1)  # K=0, v=1 -> o=1
assert (3 * (1 << 2) + 1 - 2 * 2) == 1 * ((1 << 3) + 1)  # K=1, v=2 -> o=1
print("[5] Resumen explicito para K = 0..10:")
for K in range(0, 11):
    T = 3 << K
    p = preimagenes_exactas(T)
    if not p:
        print(f"    K={K:2d} (3*2^K={T:4d}): ninguna")
    else:
        desc = ", ".join(f"Q={Q} (v={v2(Q)}, o={Q>>v2(Q)})" for Q in p)
        print(f"    K={K:2d} (3*2^K={T:4d}): {desc}")

print("=" * 72)
print("FIN verificacion r03")
