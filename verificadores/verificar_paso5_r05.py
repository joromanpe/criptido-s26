#!/usr/bin/env python3
"""CRIPTIDO-S26 r05 (Gemini): generador exacto del arbol de parada (niveles 1..4),
densidades exactas en Fraction y contraste K a K contra fuerza bruta en [200, 400].
Biblioteca estandar, solo enteros y Fraction (sin float).
Ejecutar: python3 -I verificar_paso5_r05.py
"""
import math
from fractions import Fraction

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

def preimagenes_directas(T):
    """Todas las Q >= 2 con f(Q) = T barriendo todo v con 2^v <= T (fuerza bruta en v)."""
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

def V_explicito(a, b, c):
    """Cota V(a,b,c) = max(V1, V2) del Lema general (Paso 4)."""
    A = abs(a)
    B = abs(2 * b + c)
    V1 = (B + A) // (2 * c)
    W = A * (A + B)
    U = 2 * A * c
    v = 0
    while (1 << v) <= W + U * v:
        v += 1
    return max(V1, v - 1)

def factorizar_impar(n):
    """Factorizacion exacta por division de prueba para enteros impares n >= 1."""
    fac = {}
    d = 3
    while d * d <= n:
        if n % d == 0:
            cnt = 0
            while n % d == 0:
                n //= d
                cnt += 1
            fac[d] = cnt
        d += 2
    if n > 1:
        fac[n] = fac.get(n, 0) + 1
    return fac

def dlog2_mod_pe(target, pe):
    """Calcula exactamente (x, ord_{pe}(2)) con 2^x = target (mod pe), o None."""
    target %= pe
    if math.gcd(target, pe) != 1:
        return None
    cur = 1
    x = None
    k = 0
    while True:
        if cur == target:
            x = k
        cur = (cur * 2) % pe
        k += 1
        if cur == 1:
            order = k
            break
    if x is None:
        return None
    assert pow(2, x, pe) == target and pow(2, order, pe) == 1
    return x, order

def crt_par(r1, m1, r2, m2):
    """Interseccion de K = r1 (mod m1) y K = r2 (mod m2), o None si son incompatibles."""
    g = math.gcd(m1, m2)
    if (r1 - r2) % g != 0:
        return None
    lcm = (m1 // g) * m2
    inv = pow(m1 // g, -1, m2 // g)
    t = (((r2 - r1) // g) * inv) % (m2 // g)
    r = (r1 + m1 * t) % lcm
    assert r % m1 == r1 % m1 and r % m2 == r2 % m2
    return r, lcm

def resolver_congruencia(a, b, c, v, r_dom, M_dom):
    """Resuelve 2a * 2^K = 2cv - 2b - c (mod c*d) con K = r_dom (mod M_dom).
    Requiere c > 0 impar y gcd(2a, c*d) = 1 (cierto siempre porque a es potencia de 2).
    """
    d = (1 << (v + 1)) + 1
    # Filtro exacto mod d usando 2^(2(v+1)) = 1 (mod d)
    rhs_d = (2 * c * v - 2 * b - c) % d
    cur = (2 * a) % d
    pasa_d = False
    for _ in range(2 * (v + 1)):
        if cur == rhs_d:
            pasa_d = True
            break
        cur = (cur * 2) % d
    if not pasa_d:
        return None

    m = c * d
    assert (m & 1) == 1 and math.gcd(2 * a, m) == 1
    rhs = (2 * c * v - 2 * b - c) % m
    target = (rhs * pow(2 * a, -1, m)) % m
    if math.gcd(target, m) != 1:
        return None

    fac = factorizar_impar(m)
    r_cur, M_cur = r_dom % M_dom, M_dom
    ord_cd = 1
    for p, e in sorted(fac.items()):
        pe = p ** e
        res = dlog2_mod_pe(target, pe)
        if res is None:
            return None
        r_pe, ord_pe = res
        ord_cd = math.lcm(ord_cd, ord_pe)
        comb = crt_par(r_cur, M_cur, r_pe, ord_pe)
        if comb is None:
            return None
        r_cur, M_cur = comb

    assert M_cur == math.lcm(M_dom, ord_cd)
    assert (2 * a * pow(2, r_cur, m) + 2 * b + c - 2 * c * v) % m == 0
    return r_cur, M_cur

def expandir_nivel(familias):
    """Aplica el Lema general a cada familia del nivel para generar el nivel siguiente."""
    hijas = []
    for (a, b, c, r, M, K0, ruta) in familias:
        V = V_explicito(a, b, c)
        for v in range(V + 1):
            sol = resolver_congruencia(a, b, c, v, r, M)
            if sol is None:
                continue
            r_n, M_n = sol
            d = (1 << (v + 1)) + 1
            cd = c * d
            a_n = a << (v + 1)
            b_n = (2 * b + c - 2 * c * v) << v
            c_n = cd
            # Umbral o >= 5: 2a * 2^K >= 5*c*d + 2cv - 2b - c
            rhs_thr = 5 * cd + 2 * c * v - 2 * b - c
            if rhs_thr <= 0:
                k_thr = 0
            else:
                need = (rhs_thr + 2 * a - 1) // (2 * a)
                k_thr = (need - 1).bit_length() if need > 1 else 0
                assert (2 * a) << k_thr >= rhs_thr
                if k_thr > 0:
                    assert (2 * a) << (k_thr - 1) < rhs_thr
            K_min = max(K0, k_thr)
            K0_n = K_min + ((r_n - K_min) % M_n)
            hijas.append((a_n, b_n, c_n, r_n, M_n, K0_n, ruta + (v,)))
    return hijas

def comprobar_rama_o3_todo_K(a, b, c, r, M, K0):
    """Comprueba mediante Paso 4 (iv) todas las posibles preimagenes o=3 para todo K >= K0."""
    V_eq = abs(b - 3 * c) // c
    W = (a + 1) * abs(3 * c - b) + 1
    U = (a + 1) * c
    v = 0
    while (1 << v) <= W + U * v:
        v += 1
    V_max = max(V_eq, v - 1)
    hits = []
    for vv in range(V_max + 1):
        rhs = c * (3 * (1 << vv) + vv + 3) - b
        if rhs > 0 and rhs % a == 0:
            q = rhs // a
            if (q & (q - 1)) == 0:
                K = q.bit_length() - 1
                if K >= K0 and K % M == r:
                    hits.append((K, 3 << vv))
    return hits

def dec_trunc(frac, digitos=10):
    """Expansion decimal truncada con aritmetica entera exacta (sin float)."""
    ent = frac.numerator // frac.denominator
    rem = frac.numerator % frac.denominator
    dec = (rem * (10 ** digitos)) // frac.denominator
    return f"{ent}.{dec:0{digitos}d}"

print("CRIPTIDO-S26 r05 — Generador exacto del arbol de parada, niveles 1..4 (Gemini)")
print("=" * 78)

# [1] Generacion exacta de los niveles 1..4 desde nivel 0: T(K) = 2^K (K >= 1)
niveles = [[(1, 0, 1, 0, 1, 1, ())]]
densidades = {}
for n in range(1, 5):
    niveles.append(expandir_nivel(niveles[-1]))
    densidades[n] = sum(Fraction(1, fam[4]) for fam in niveles[n])

assert densidades[1] == Fraction(3, 4)
assert densidades[2] == Fraction(269, 360)

print("[1] Niveles generados y densidades asintoticas exactas (Fraction):")
for n in range(1, 5):
    fams = niveles[n]
    d = densidades[n]
    max_M = max(fam[4] for fam in fams)
    max_K0 = max(fam[5] for fam in fams)
    print(f"    Nivel {n}: {len(fams):2d} familias | densidad = {d.numerator}/{d.denominator} = {dec_trunc(d, 10)}...")
    print(f"             (max M = {max_M}, max K0 = {max_K0})")
print("    Valores de control: nivel 1 == 3/4 y nivel 2 == 269/360: OK")

# [2] Comprobacion de consistencia interna de las 122 familias y ausencia de rama o=3
total_fams = 0
for n in range(1, 5):
    abcs = set()
    for (a, b, c, r, M, K0, ruta) in niveles[n]:
        total_fams += 1
        assert (a, b, c) not in abcs
        abcs.add((a, b, c))
        num = a * (1 << K0) + b
        assert num % c == 0
        Q = num // c
        assert v2(Q) == ruta[-1] and (Q >> ruta[-1]) >= 5
        x = Q
        for _ in range(n):
            x = f(x)
        assert x == (1 << K0)
    # Comprobar que ninguna familia del nivel n-1 admite preimagenes en la rama o=3
    for fam in niveles[n - 1]:
        assert comprobar_rama_o3_todo_K(*fam[:6]) == []
print(f"[2] Consistencia de las {total_fams} familias (f^n(Q(K0))=2^K0) y 0 nodos o=3 en todo K>=1: OK")

# [3] Contraste K a K contra fuerza bruta (preimagenes directas) para K in [200, 400]
K_INI, K_FIN = 200, 400
sum_nodos = {n: 0 for n in range(1, 5)}
max_nodos = {n: 0 for n in range(1, 5)}

for K in range(K_INI, K_FIN + 1):
    bf = [[1 << K]]
    for n in range(1, 5):
        nxt = []
        for x in bf[-1]:
            nxt.extend(preimagenes_directas(x))
        nxt.sort()
        assert len(nxt) == len(set(nxt))
        bf.append(nxt)

    for n in range(1, 5):
        pred = []
        for (a, b, c, r, M, K0, _) in niveles[n]:
            if K >= K0 and K % M == r:
                num = a * (1 << K) + b
                assert num % c == 0
                pred.append(num // c)
        pred.sort()
        assert len(pred) == len(bf[n]) and pred == bf[n], f"Desajuste en K={K}, nivel={n}"
        sum_nodos[n] += len(pred)
        if len(pred) > max_nodos[n]:
            max_nodos[n] = len(pred)

nK = K_FIN - K_INI + 1
print(f"[3] Contraste fuerza bruta vs familias para todo K en [{K_INI}, {K_FIN}] ({nK} valores): OK")
print("    Coincidencia exacta K a K (tanto en numero de nodos como en el conjunto exacto de nodos):")
for n in range(1, 5):
    media = Fraction(sum_nodos[n], nK)
    print(f"    Nivel {n}: total nodos = {sum_nodos[n]:3d} | media = {media.numerator}/{media.denominator} = {dec_trunc(media, 6)} | max/K = {max_nodos[n]}")

# [4] Referencia informativa: media predicha en [200, 600] (para comparar con r04/Claude)
print("[4] Media de las familias en K in [200, 600] (401 valores, contraste orientativo):")
for n in range(1, 5):
    tot600 = 0
    for K in range(200, 601):
        for (_, _, _, r, M, K0, _) in niveles[n]:
            if K >= K0 and K % M == r:
                tot600 += 1
    m600 = Fraction(tot600, 401)
    print(f"    Nivel {n}: {tot600:3d}/401 = {dec_trunc(m600, 6)} (densidad asintotica = {dec_trunc(densidades[n], 6)})")

print("=" * 78)
print("FIN verificacion r05")
