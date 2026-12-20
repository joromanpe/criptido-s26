#!/usr/bin/env python3
"""CRIPTIDO-S26 · Arbol de parada completo por fuerza bruta (Claude).
Para cada K en [200, 600] cuenta TODOS los nodos del arbol inverso de 2^K (todos los niveles,
sin usar ningun lema: barrido completo de v en cada nodo, ramas o>=5 y o=3).
El arbol es finito porque f(Q) > Q. Solo enteros; medias como fraccion y decimal truncado.
Uso: python3 -I arbol_completo_claude.py
"""
from fractions import Fraction as F

def preim(T):
    res = []; v = 0
    while (1 << v) <= T:
        num = 2*T + 1 - 2*v; den = (1 << (v+1)) + 1
        if num > 0 and num % den == 0 and (num // den) % 2 == 1 and num // den >= 5:
            res.append((num // den) << v)
        if 3*(1 << v) + v + 3 == T:
            res.append(3 << v)
        v += 1
    return res

def dec(x, n=4):
    e = x.numerator * 10**n // x.denominator
    return "%d.%0*d" % (e // 10**n, n, e % 10**n)

K1, K2 = 200, 600
tot = 0; maxn = (0, 0); maxp = (0, 0); por_nivel = {}
for K in range(K1, K2 + 1):
    nivel = [1 << K]; n = 0; nodos = 1
    while nivel:
        por_nivel[n] = por_nivel.get(n, 0) + len(nivel)
        nivel = [q for x in nivel for q in preim(x)]
        if nivel:
            n += 1; nodos += len(nivel)
    tot += nodos
    if nodos > maxn[0]: maxn = (nodos, K)
    if n > maxp[0]: maxp = (n, K)
N = K2 - K1 + 1
print("CRIPTIDO-S26 · arbol completo de 2^K por fuerza bruta, K en [%d, %d]" % (K1, K2))
print("=" * 70)
print("media de nodos por arbol (raiz incluida) = %d/%d = %s" % (tot, N, dec(F(tot, N))))
print("arbol mayor: %d nodos (K = %d) | profundidad maxima: %d (K = %d)" % (maxn[0], maxn[1], maxp[0], maxp[1]))
s10 = sum(c for n, c in por_nivel.items() if n <= 10)
print("nodos en niveles 0..10: media %s | en niveles >= 11: media %s" % (dec(F(s10, N)), dec(F(tot - s10, N))))
print("media por nivel (0..14):", " ".join("%d:%s" % (n, dec(F(por_nivel.get(n, 0), N), 3)) for n in range(15)))
print("=" * 70)
print("FIN arbol completo")
