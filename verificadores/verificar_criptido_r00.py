#!/usr/bin/env python3
"""CRIPTIDO-S26 r00: verificador de arranque (biblioteca estandar; enteros, Fraction y Decimal; sin float).
Maquina BB(6) 1RB1LA_0LC0RC_1LE1RD_1RE1RC_1LF0LA_---1LE (descubierta por sheep el 7/4/2026).
Ejecutar: python3 -I verificar_criptido_r00.py
"""
import sys
from fractions import Fraction as Fr
sys.set_int_max_str_digits(0)
from decimal import Decimal as D, getcontext
CODE = "1RB1LA_0LC0RC_1LE1RD_1RE1RC_1LF0LA_---1LE"
TR = {}
for i, blk in enumerate(CODE.split("_")):
    for r in (0, 1):
        t = blk[3*r:3*r+3]
        TR[("ABCDEF"[i], r)] = None if t == "---" else (int(t[0]), 1 if t[1] == "R" else -1, t[2])

def yuan(m, n):
    if (m, n) == (0, 0) or m == 1: return "HALT"
    if m == 0: return (2, n - 1)
    if m % 2 == 0: k = m // 2; return (3*k + n - 1, 2)
    k = (m - 1) // 2; return (k - 1, k + n + 3)

def v2(x): return (x & -x).bit_length() - 1

def f(Q):
    """Forma reducida en Q = n + 3. Devuelve None si para (parte impar 1)."""
    v = v2(Q); o = Q >> v
    if o == 1: return None
    if o == 3: return Q + v + 3
    return Q + v + (o - 1) // 2

print("CRIPTIDO-S26 r00 — maquina", CODE)
print("=" * 78)
# [1] simulacion de la maquina y reglas de Yuan
tape = {}; h = 0; s = "A"; ones = set(); obs = []
STEPS = 20_000_000
for step in range(STEPS):
    if s == "E":
        if not ones: obs.append((0, 0))
        else:
            L, R = min(ones), max(ones)
            if len(ones) == R - L + 1 and L <= h <= R + 1: obs.append((h - L, R - h + 1))
    r = tape.get(h, 0); t = TR[(s, r)]
    assert t is not None, "la maquina se ha parado"
    w, d, s = t
    if w: tape[h] = 1; ones.add(h)
    else: tape.pop(h, None); ones.discard(h)
    h += d
malas = [(a, b) for a, b in zip(obs, obs[1:]) if yuan(*a) != b]
assert malas == [((2, 0), (0, 3))], malas
print("[1/Maquina] %d pasos sin parar; %d configuraciones 1^m E> 1^n; las %d transiciones cumplen las reglas de Yuan"
      % (STEPS, len(obs), len(obs) - 2))
print("    (unica excepcion: el transitorio inicial (2,0) -> (0,3), anterior al regimen de las reglas)")
# [2] la subsucesion (n,2) de la maquina coincide con f en Q = n + 3 desde Q = 5
red = [m for m, n in obs if n == 2]
Q = 5; seq = [5]
for _ in range(len(red) - 1):
    Q = f(Q); seq.append(Q)
assert [n + 3 for n in red] == seq
print("[2/Reduccion] las %d configuraciones (n,2) de la maquina siguen exactamente Q -> f(Q) con Q = n+3, desde Q=5" % len(red))
# [3] formula cerrada de la rama impar, deducida de las reglas de Yuan, para n < 2*10^5
def paso_reducido_por_reglas(n):
    st = yuan(n, 2)
    while st != "HALT" and st[1] != 2:
        st = yuan(*st)
    return None if st == "HALT" else st[0]
cnt = 0
for n in range(2, 200_000):
    a = paso_reducido_por_reglas(n); b = f(n + 3)
    assert (a is None and b is None) or (a is not None and b is not None and a + 3 == b), n
    cnt += 1
print("[3/Forma cerrada] f(Q) = Q + v2(Q) + (o-1)/2 (o>=5), Q + v2(Q) + 3 (o=3), para si o=1: comprobado para %d valores de n" % cnt)
# [4] orbita de 5 bajo f
N = 300_000; Q = 5; o3 = 0; vmax = 0; vdist = {}
for i in range(N):
    v = v2(Q); o = Q >> v; vdist[v] = vdist.get(v, 0) + 1; vmax = max(vmax, v)
    if o == 3: o3 += 1
    Q = f(Q); assert Q is not None, "PARA en el paso %d" % i
print("[4/Orbita de 5] %d iteraciones de f sin parar; nunca o=1; veces con o=3: %d; v2 maximo: %d; tamano final: %d cifras"
      % (N, o3, vmax, len(str(Q))))
# [5] constante heuristica de crecimiento: E[log(1 + c / 2^(v+1))], v ~ Geom(1/2)  (c=1 este criptido, c=3 Space Needle)
getcontext().prec = 40
for c in (1, 3):
    tot = sum((D(1) / D(2) ** (v + 1)) * (D(1) + D(c) / D(2) ** (v + 1)).ln() for v in range(200))
    print("[5/Heuristica] c=%d: crecimiento logaritmico medio por paso ~ %s (factor ~ %s)" % (c, str(tot)[:8], str(tot.exp())[:7]))
# [6] cuenca de parada a pequena escala: semillas Q <= 2000 cuya orbita toca una potencia de 2 antes de superar 2^256
para = []; escapa = 0
for Q0 in range(2, 2001):
    Q = Q0; ok = None
    while Q < (1 << 256):
        Q2 = f(Q)
        if Q2 is None: ok = True; break
        Q = Q2
    if ok: para.append(Q0)
    else: escapa += 1
print("[6/Cuenca] Q0 en [2,2000]: %d paran (tocan 2^k), %d superan 2^256 sin parar; 5 esta entre las que no paran: %s"
      % (len(para), escapa, 5 not in para))
print("    primeras que paran:", para[:20])
print("=" * 78)
print("FIN r00")
