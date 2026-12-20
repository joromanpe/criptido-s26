#!/usr/bin/env python3
"""CRIPTIDO-S26 r01 (Gemini): verificador del Lema de las puertas para K = 0..500.
Biblioteca estandar, solo enteros. Ejecutar: python3 -I verificar_lema_puertas_r01.py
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
    """Devuelve todas las Q >= 2 con f(Q) = T usando las ecuaciones exactas de ambas ramas."""
    res = set()
    v = 0
    while (1 << v) <= T:
        # Rama o >= 5 impar: o*(2^(v+1) + 1) = 2T + 1 - 2v
        num = 2 * T + 1 - 2 * v
        den = (1 << (v + 1)) + 1
        if num > 0 and num % den == 0:
            o = num // den
            if o >= 5 and (o & 1) == 1:
                res.add(o << v)
        # Rama o = 3: 3*2^v + v + 3 = T
        if 3 * (1 << v) + v + 3 == T:
            res.add(3 << v)
        v += 1
    return sorted(res)

def puerta_lema(K):
    if K >= 4 and K % 2 == 0:
        return [((1 << (K + 1)) + 1) // 3]
    if K >= 7 and K % 4 == 3:
        return [2 * (((1 << (K + 1)) - 1) // 5)]
    return []

print("CRIPTIDO-S26 r01 — Verificacion del Lema de las puertas (Gemini)")
print("=" * 68)

# [1] Validacion por fuerza bruta de monotonia y preimagenes_exactas para Q, T < 2^16
LIM = 1 << 16
inv_bruta = {}
for Q in range(2, LIM):
    y = f(Q)
    if y is not None:
        assert y > Q, f"Fallo de monotonia en Q={Q}"
        if y < LIM:
            inv_bruta.setdefault(y, []).append(Q)

for T in range(2, LIM):
    assert preimagenes_exactas(T) == sorted(inv_bruta.get(T, [])), f"Desajuste en T={T}"
print(f"[1] Monotonia y preimagenes_exactas == fuerza bruta para todo T < {LIM}: OK")

# [2] Comprobacion de la rama o = 3 para v = 0..500: nunca da una potencia de 2
for v in range(0, 501):
    val = 3 * (1 << v) + v + 3
    assert (val & (val - 1)) != 0, f"Contraejemplo en rama o=3 con v={v}"
print("[2] Rama o = 3: 3*2^v + v + 3 no es potencia de 2 para v = 0..500: OK")

# [3] Comprobacion de la cota |+-2^j + 1 - 2v| < 2^(v+1) + 1 para v = 0..500
for v in range(0, 501):
    d = (1 << (v + 1)) + 1
    # Extremos posibles: +2^v + 1 - 2v y -2^v + 1 - 2v
    assert abs((1 << v) + 1 - 2 * v) < d
    assert abs(-(1 << v) + 1 - 2 * v) < d
print("[3] Cota estricta |+-2^j + 1 - 2v| < 2^(v+1) + 1 para v = 0..500: OK")

# [4] Comprobacion del Lema de las puertas para K = 0..500
cuentas = {"par>=4": 0, "3mod4>=7": 0, "vacio": 0}
for K in range(0, 501):
    T = 1 << K
    esperadas = puerta_lema(K)
    reales = preimagenes_exactas(T)
    assert reales == esperadas, f"Desajuste en K={K}: reales={reales}, esperadas={esperadas}"
    if not esperadas:
        cuentas["vacio"] += 1
    else:
        Q = esperadas[0]
        v = v2(Q)
        o = Q >> v
        assert Q >= 2 and (o & 1) == 1 and o >= 5 and f(Q) == T, f"Fallo en K={K}, Q={Q}"
        if K % 2 == 0:
            assert v == 0
            cuentas["par>=4"] += 1
        else:
            assert K % 4 == 3 and v == 1
            cuentas["3mod4>=7"] += 1

print("[4] Lema de las puertas verificado para K = 0..500: OK")
print(f"    K par >= 4 (v=0): {cuentas['par>=4']} | K = 3 mod 4 >= 7 (v=1): {cuentas['3mod4>=7']} | sin puerta: {cuentas['vacio']}")

# [5] Inspeccion explicita de K pequenos (K = 0..10)
print("[5] Resumen explicito para K = 0..10:")
for K in range(0, 11):
    p = preimagenes_exactas(1 << K)
    if p:
        Q = p[0]
        v = v2(Q)
        o = Q >> v
        print(f"    K={K:2d} (2^K={1<<K:4d}): Q={Q:4d} (v={v}, o={o}, f(Q)={f(Q)})")
    else:
        print(f"    K={K:2d} (2^K={1<<K:4d}): ninguna")

print("=" * 68)
print("FIN verificacion r01")
