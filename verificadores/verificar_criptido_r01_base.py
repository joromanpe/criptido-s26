#!/usr/bin/env python3
"""CRIPTIDO-S26 r01 (base para Gemini): monotonia, preimagenes y arboles inversos de la parada.
Biblioteca estandar, solo enteros. Ejecutar: python3 -I verificar_criptido_r01_base.py
"""
def v2(x): return (x & -x).bit_length() - 1
def f(Q):
    v = v2(Q); o = Q >> v
    if o == 1: return None
    return Q + v + 3 if o == 3 else Q + v + (o - 1) // 2
def preimagenes(T):
    res = set(); v = 0
    while (1 << v) <= T:
        num = 2*T + 1 - 2*v; den = (1 << (v + 1)) + 1
        if num > 0 and num % den == 0 and (num // den) % 2 == 1 and num // den >= 5:
            res.add((num // den) << v)
        if 3 * (1 << v) + v + 3 == T: res.add(3 << v)
        v += 1
    return sorted(res)
print("CRIPTIDO-S26 r01 base")
print("=" * 70)
LIM = 1 << 18
assert all(f(Q) is None or f(Q) > Q for Q in range(2, LIM))
print("[1/Monotonia] f(Q) > Q para todo Q en [2, 2^18) que no es potencia de 2: OK")
pre = {}
for Q in range(2, LIM):
    y = f(Q)
    if y is not None: pre.setdefault(y, []).append(Q)
for T in range(2, LIM):
    assert preimagenes(T) == sorted(pre.get(T, [])), T
print("[2/Preimagenes] formula cerrada == fuerza bruta para todo T < 2^18: OK")
for K in range(4, 200, 2):
    p = ((1 << (K + 1)) + 1) // 3
    assert ((1 << (K + 1)) + 1) % 3 == 0 and f(p) == (1 << K)
print("[3/Puertas] para todo K par en [4, 198], (2^(K+1)+1)/3 es preimagen impar de 2^K: OK")
tam = []
for K in range(1, 61):
    nodos = 0; pila = [1 << K]
    while pila:
        x = pila.pop(); nodos += 1; pila.extend(preimagenes(x))
    tam.append(nodos)
print("[4/Arboles] nodos del arbol inverso de 2^K, K = 1..60:")
print("   ", tam)
print("    total de semillas que paran por debajo de 2^11 (deben ser 30, como en r00):", sum(tam[:11]))
assert sum(tam[:11]) == 30
# [5] Lema de las puertas: preimagenes de 2^K
def puerta(K):
    if K >= 4 and K % 2 == 0: return [((1 << (K + 1)) + 1) // 3]
    if K >= 7 and K % 4 == 3: return [2 * (((1 << (K + 1)) - 1) // 5)]
    return []
for K in range(1, 2001):
    assert preimagenes(1 << K) == puerta(K), K
print("[5/Lema de las puertas] para K = 1..2000, las preimagenes de 2^K son exactamente:")
print("    K par >= 4: (2^(K+1)+1)/3  |  K = 3 mod 4, K >= 7: 2(2^(K+1)-1)/5  |  K = 1 mod 4 (o K < 4, K = 3): ninguna. OK")
print("=" * 70)
print("FIN r01 base")
