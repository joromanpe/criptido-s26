#!/usr/bin/env python3
"""CRIPTIDO-S26 r02 (Gemini): verificador de preimagenes de las puertas D_K para K <= 500.
Biblioteca estandar, solo enteros. Ejecutar: python3 -I verificar_paso2_r02.py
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

def puerta(K):
    if K >= 4 and K % 2 == 0:
        return ((1 << (K + 1)) + 1) // 3
    if K >= 7 and K % 4 == 3:
        return 2 * (((1 << (K + 1)) - 1) // 5)
    return None

def preimagenes_teorema(K):
    """Preimagenes de D_K segun los 7 casos del teorema."""
    D = puerta(K)
    if D is None:
        return []
    vs = []
    if K % 2 == 0:
        if K >= 6 and K % 6 == 0:
            vs.append(0)
        if K >= 6 and K % 4 == 2:
            vs.append(1)
        if K % 18 == 14:
            vs.append(2)
        if K >= 12 and K % 8 == 4:
            vs.append(3)
    else:
        if K % 20 == 11:
            vs.append(1)
        if K >= 15 and K % 12 == 3:
            vs.append(2)
        if K >= 67 and K % 60 == 7:
            vs.append(5)
    res = []
    for v in vs:
        num = 2 * D + 1 - 2 * v
        den = (1 << (v + 1)) + 1
        assert num % den == 0
        o = num // den
        assert o >= 5 and (o & 1) == 1
        res.append(o << v)
    return sorted(res)

print("CRIPTIDO-S26 r02 — Verificacion de preimagenes de puertas D_K (Gemini)")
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

# [2] Rama o = 3: comprobacion de las desigualdades y no existencia de solucion
for v in range(0, 501):
    val1 = 9 * (1 << v) + 3 * v + 8
    assert (val1 & (val1 - 1)) != 0
    if v >= 5:
        assert (1 << v) > 3 * v + 8
    val2 = 15 * (1 << v) + 5 * v + 17
    if v == 0:
        assert val2 == 32
    else:
        assert (val2 & (val2 - 1)) != 0
    if v >= 6:
        assert (1 << v) > 5 * v + 17
print("[2] Rama o = 3: ninguna solucion para puertas D_K (v = 0..500): OK")

# [3] Cotas estrictas |S_1| < d (v >= 5) y |S_2| < d (v = 0 y v >= 6)
for v in range(5, 501):
    d = (1 << (v + 1)) + 1
    assert abs((1 << v) + 5 - 6 * v) < d
    assert abs(-(1 << v) + 5 - 6 * v) < d
for v in [0] + list(range(6, 501)):
    d = (1 << (v + 1)) + 1
    assert abs((1 << v) + 1 - 10 * v) < d
    assert abs(-(1 << v) + 1 - 10 * v) < d
print("[3] Cotas |S_1| < d (v=5..500) y |S_2| < d (v=0, 6..500): OK")

# [4] Verificacion del teorema para todas las puertas D_K con K <= 500
etiquetas = [
    ("par, v=0 (K=0 mod 6, K>=6)",       lambda K, v: K % 2 == 0 and v == 0),
    ("par, v=1 (K=2 mod 4, K>=6)",       lambda K, v: K % 2 == 0 and v == 1),
    ("par, v=2 (K=14 mod 18)",           lambda K, v: K % 2 == 0 and v == 2),
    ("par, v=3 (K=4 mod 8, K>=12)",      lambda K, v: K % 2 == 0 and v == 3),
    ("3mod4, v=1 (K=11 mod 20)",         lambda K, v: K % 4 == 3 and v == 1),
    ("3mod4, v=2 (K=3 mod 12, K>=15)",   lambda K, v: K % 4 == 3 and v == 2),
    ("3mod4, v=5 (K=7 mod 60, K>=67)",   lambda K, v: K % 4 == 3 and v == 5),
]
cuentas = {name: 0 for name, _ in etiquetas}
primero = {}
puertas_total = 0
max_deg = 0

for K in range(0, 501):
    D = puerta(K)
    if D is None:
        continue
    puertas_total += 1
    assert f(D) == (1 << K)
    reales = preimagenes_exactas(D)
    esperadas = preimagenes_teorema(K)
    assert reales == esperadas, f"Desajuste en K={K}: {reales} != {esperadas}"
    max_deg = max(max_deg, len(reales))
    for Q in reales:
        v = v2(Q)
        o = Q >> v
        assert Q >= 2 and o >= 5 and (o & 1) == 1 and f(Q) == D
        for name, pred in etiquetas:
            if pred(K, v):
                cuentas[name] += 1
                if name not in primero:
                    primero[name] = (K, v, o)

print(f"[4] Teorema verificado en las {puertas_total} puertas D_K con K <= 500 (grado max = {max_deg}): OK")
for name, _ in etiquetas:
    K0, v0, o0 = primero[name]
    print(f"    {name:32s}: {cuentas[name]:3d} casos | primero: K={K0:2d}, v={v0}, o={o0}")

# [5] Comprobacion explicita de los dos casos frontera excluidos por o < 5
D4 = puerta(4)
assert (2 * D4 + 1 - 2 * 3) == 1 * ((1 << 4) + 1)
D7 = puerta(7)
assert (2 * D7 + 1 - 2 * 5) == 3 * ((1 << 6) + 1)
assert preimagenes_exactas(D4) == [] and preimagenes_exactas(D7) == []
print("[5] Fronteras excluidas: K=4,v=3 -> o=1 (sin preimagen); K=7,v=5 -> o=3 (f(96)=104!=102): OK")
print("=" * 72)
print("FIN verificacion r02")
