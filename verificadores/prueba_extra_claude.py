#!/usr/bin/env python3
"""CRIPTIDO-S26 · Prueba extra (Claude): familias del generador del paso 6 (niveles 1..8)
frente a fuerza bruta pura (barrido completo de v, sin usar ningun lema) en K fuera de [200, 400].
Uso: python3 -I prueba_extra_claude.py [ruta a verificar_paso6_r06.py]"""
import random, sys
RUTA = sys.argv[1] if len(sys.argv) > 1 else 'verificar_paso6_r06.py'
src = open(RUTA, encoding='utf-8').read()
g = {}; exec(src.split('print("CRIPTIDO-S26 r06')[0], g)
NIV = 8
lvl = [(1, 0, 1, {}, 0, 1, 1)]; fams = {}
for n in range(1, NIV + 1):
    lvl, *_ = g['expandir_nivel'](lvl, guardar_hijas=True, K_ini=1, K_fin=0)
    fams[n] = [(a, b, c, r, M, K0) for (a, b, c, _f, r, M, K0) in lvl]
def preim(T):
    res = []; v = 0
    while (1 << v) <= T:
        num = 2*T + 1 - 2*v; den = (1 << (v+1)) + 1
        if num > 0 and num % den == 0 and (num//den) % 2 == 1 and num//den >= 5: res.append((num//den) << v)
        if 3*(1 << v) + v + 3 == T: res.append(3 << v)
        v += 1
    return res
rng = random.Random(20261220)
especiales = sorted({K0 for n in range(3, NIV+1) for (_, _, _, _, _, K0) in fams[n] if 400 < K0 <= 6000})
aleatorios = sorted(rng.sample(range(401, 6001), 60))
pruebas = sorted(set(especiales + aleatorios))
print("K de prueba: %d (de ellos %d son primeras activaciones de familias de nivel >= 3)" % (len(pruebas), len(especiales)))
tot = {n: 0 for n in range(1, NIV+1)}; fallos = 0
for K in pruebas:
    actual = [1 << K]
    for n in range(1, NIV+1):
        bruto = sorted(q for x in actual for q in preim(x))
        pred = sorted((a*(1 << K) + b)//c for (a, b, c, r, M, K0) in fams[n] if K >= K0 and K % M == r)
        if pred != bruto:
            fallos += 1; print("DESAJUSTE K=%d nivel %d" % (K, n))
        tot[n] += len(bruto); actual = bruto
print("nodos comprobados por nivel:", tot)
print("desajustes:", fallos)
