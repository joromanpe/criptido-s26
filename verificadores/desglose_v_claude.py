#!/usr/bin/env python3
"""CRIPTIDO-S26 · Desglose por valoracion v (Claude).
Para los niveles 8, 9 y 10 del arbol de parada, reparte la densidad de cada nivel segun la
valoracion v de la transicion madre -> hija y la compara con 1/(2^(v+1)+1).
Reutiliza las funciones del generador verificado del paso 6 (no modifica su logica: solo
anade un contador por v). Solo enteros y Fraction en el calculo; los decimales impresos se
obtienen por division entera truncada, sin float.
Uso: python3 -I desglose_v_claude.py [ruta a verificar_paso6_r06.py]
"""
import sys
from fractions import Fraction as F

RUTA = sys.argv[1] if len(sys.argv) > 1 else 'verificar_paso6_r06.py'
src = open(RUTA, encoding='utf-8').read()
defs = src.split('print("CRIPTIDO-S26 r06')[0]
anc = "            counts_M[M_cur] = counts_M.get(M_cur, 0) + 1\n"
assert defs.count(anc) == 1
defs = defs.replace(anc, anc + "            PER_V.setdefault(v, {}); PER_V[v][M_cur] = PER_V[v].get(M_cur, 0) + 1\n")
g = {}
exec(defs, g)

def dec(x, n=5):
    """Fraccion no negativa -> cadena decimal truncada a n cifras (sin float)."""
    e = x.numerator * 10**n // x.denominator
    return "%d.%0*d" % (e // 10**n, n, e % 10**n)

print("CRIPTIDO-S26 · desglose por v de la densidad de los niveles 8 a 10")
print("=" * 78)
lvl = [(1, 0, 1, {}, 0, 1, 1)]
dens_prev = F(1)
for n in range(1, 11):
    g['PER_V'] = {}
    lvl, cnt, dens, _, _, _, _ = g['expandir_nivel'](lvl, guardar_hijas=(n < 10), K_ini=1, K_fin=0)
    if n >= 8:
        print("nivel %2d: familias = %d, razon dens(n)/dens(n-1) = %s" % (n, cnt, dec(dens / dens_prev)))
        for v in range(0, 8):
            dv = sum(F(c, m) for m, c in g['PER_V'].get(v, {}).items())
            print("    v=%d: aporte / dens(n-1) = %s    1/(2^(v+1)+1) = %s" % (v, dec(dv / dens_prev), dec(F(1, (1 << (v+1)) + 1))))
        resto = sum(F(c, m) for v, t in g['PER_V'].items() if v >= 8 for m, c in t.items())
        print("    v>=8: aporte / dens(n-1) = %s    suma teorica v>=8 = %s" % (dec(resto / dens_prev), dec(sum(F(1, (1 << (v+1)) + 1) for v in range(8, 200)))))
    dens_prev = dens
lam = sum(F(1, (1 << (v+1)) + 1) for v in range(0, 200))
print("lambda = suma_{v>=0} 1/(2^(v+1)+1) = %s (truncado; cola v>=200 < 2^-200)" % dec(lam, 9))
print("=" * 78)
print("FIN desglose")
