#!/usr/bin/env python3
"""CRIPTIDO-S26 r06 (Gemini): extension exacta del generador del arbol de parada
hasta el nivel 10, verificacion completa de la rama o = 3 (0 nodos en niveles 1..10
para todo K >= 1) y contraste K a K contra fuerza bruta en K in [200, 400] (niveles 1..10).
Biblioteca estandar, solo enteros y Fraction (sin float).
Ejecutar: python3 -I verificar_paso6_r06.py
"""
import math
from fractions import Fraction

D_TABLE = [(1 << (v + 1)) + 1 for v in range(512)]

def v2(x):
    return (x & -x).bit_length() - 1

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

_fac_d_cache = {}
def fac_d(v):
    res = _fac_d_cache.get(v)
    if res is None:
        res = factorizar_impar((1 << (v + 1)) + 1)
        _fac_d_cache[v] = res
    return res

_ord_p_cache = {}
def get_ord_and_tbl_p(p):
    """Para todo primo p | (2^(v+1)+1), ord_p(2) divide a 2(v+1); bucle directo exacto."""
    res = _ord_p_cache.get(p)
    if res is None:
        tbl = {}
        cur = 1
        k = 0
        while True:
            tbl[cur] = k
            cur = (cur * 2) % p
            k += 1
            if cur == 1:
                break
        res = (k, tbl)
        _ord_p_cache[p] = res
    return res

_lift_cache = {}
def get_lift_step(p, k, L_prev, pk):
    """Paso de levantamiento de Hensel de p^k a p^(k+1) para 2^x mod p^e."""
    key = (p, k)
    res = _lift_cache.get(key)
    if res is None:
        pk1 = pk * p
        gL = pow(2, L_prev, pk1)
        u = ((gL - 1) // pk) % p
        if u == 0:
            res = (pk1, 0, L_prev)
        else:
            res = (pk1, pow(u, -1, p), L_prev * p)
        _lift_cache[key] = res
    return res

def dlog2_mod_pe(target, p, e):
    """Calcula exactamente (x, ord_{p^e}(2)) con 2^x = target (mod p^e), o None."""
    mod_full = p ** e
    target %= mod_full
    if target % p == 0:
        return None
    ord_p, tbl = get_ord_and_tbl_p(p)
    x = tbl.get(target % p)
    if x is None:
        return None
    L = ord_p
    pk = p
    for k in range(1, e):
        pk1, u_inv, L_next = get_lift_step(p, k, L, pk)
        rx = pow(2, x, pk1)
        diff = ((target % pk1) - rx) % pk1
        w = (diff // pk) % p
        if u_inv == 0:
            if w != 0:
                return None
        else:
            t = (w * u_inv * pow(rx % p, -1, p)) % p
            x += t * L
            L = L_next
        pk = pk1
    return x, L

def crt_par(r1, m1, r2, m2):
    """Interseccion de K = r1 (mod m1) y K = r2 (mod m2), o None si son incompatibles."""
    g = math.gcd(m1, m2)
    if (r1 - r2) % g != 0:
        return None
    lcm = (m1 // g) * m2
    inv = pow(m1 // g, -1, m2 // g)
    t = (((r2 - r1) // g) * inv) % (m2 // g)
    return (r1 + m1 * t) % lcm, lcm

def sum_fracs(fracs):
    """Suma exacta en arbol binario balanceado de una lista de Fraction."""
    if not fracs:
        return Fraction(0)
    while len(fracs) > 1:
        nxt = []
        for i in range(0, len(fracs), 2):
            if i + 1 < len(fracs):
                nxt.append(fracs[i] + fracs[i + 1])
            else:
                nxt.append(fracs[i])
        fracs = nxt
    return fracs[0]

def comprobar_o3_nivel(fams):
    """Comprueba que ninguna familia (a=2^k) del nivel admite preimagenes en la rama o=3
    para todo K >= K0, usando la cota exacta 2^v <= c*v + max(1, |3c - b|).
    """
    hits = 0
    max_v_o3 = 0
    for (a, b, c, _cfac, r, M, K0) in fams:
        assert a >= 1 and (a & (a - 1)) == 0
        A_exp = a.bit_length() - 1
        W_o3 = max(1, abs(3 * c - b))
        v = 0
        while (1 << v) <= c * v + W_o3:
            rhs = c * (3 * (1 << v) + v + 3) - b
            if rhs > 0 and (rhs & (rhs - 1)) == 0:
                K = rhs.bit_length() - 1 - A_exp
                if K >= K0 and K % M == r:
                    hits += 1
            v += 1
        if v - 1 > max_v_o3:
            max_v_o3 = v - 1
    return hits, max_v_o3

def expandir_nivel(fams, guardar_hijas, K_ini, K_fin):
    """Genera el nivel siguiente aplicando el Lema general y evalua en [K_ini, K_fin]."""
    hijas = [] if guardar_hijas else None
    cnt_hijas = 0
    counts_M = {}
    max_M = 0
    max_K0 = 0
    max_v_hit = -1
    pred_rango = {K: [] for K in range(K_ini, K_fin + 1)}

    for (a, b, c, c_fac, r_dom, M_dom, K0) in fams:
        A_exp = a.bit_length() - 1
        V = V_explicito(a, b, c)
        c2 = 2 * c
        val = -(2 * b + c)  # val = 2*c*v - 2*b - c
        for v in range(V + 1):
            d = D_TABLE[v] if v < len(D_TABLE) else ((1 << (v + 1)) + 1)
            rhs_d = val % d
            # Filtro O(1) exacto mod d: rhs_d en <2> mod d <=> rhs_d o d-rhs_d es potencia de 2
            e_d = -1
            if rhs_d > 0 and (rhs_d & (rhs_d - 1)) == 0:
                e_d = rhs_d.bit_length() - 1
            else:
                y = d - rhs_d
                if (y & (y - 1)) == 0:
                    e_d = (v + 1) + (y.bit_length() - 1)
            if e_d < 0:
                val += c2
                continue

            # Compatibilidad exacta mod ord_d(2) = 2(v+1) antes de elevar a c*d
            ord_d = 2 * (v + 1)
            r_d = (e_d - A_exp - 1) % ord_d
            if (r_d - r_dom) % math.gcd(ord_d, M_dom) != 0:
                val += c2
                continue

            m = c * d
            rhs = val % m
            target = (rhs * pow(2 * a, -1, m)) % m
            if math.gcd(target, m) != 1:
                val += c2
                continue

            d_fac = fac_d(v)
            cd_fac = dict(c_fac)
            for p, e in d_fac.items():
                cd_fac[p] = cd_fac.get(p, 0) + e

            r_cur, M_cur = r_dom % M_dom, M_dom
            ok = True
            for p, e in cd_fac.items():
                res = dlog2_mod_pe(target, p, e)
                if res is None:
                    ok = False
                    break
                r_pe, ord_pe = res
                comb = crt_par(r_cur, M_cur, r_pe, ord_pe)
                if comb is None:
                    ok = False
                    break
                r_cur, M_cur = comb
            if not ok:
                val += c2
                continue

            assert (2 * a * pow(2, r_cur, m) - val) % m == 0

            # Umbral exacto o >= 5: 2a * 2^K >= 5*c*d + val
            rhs_thr = 5 * m + val
            if rhs_thr <= 0:
                k_thr = 0
            else:
                need = (rhs_thr + 2 * a - 1) // (2 * a)
                k_thr = (need - 1).bit_length() if need > 1 else 0
            K_min = max(K0, k_thr)
            K0_n = K_min + ((r_cur - K_min) % M_cur)

            cnt_hijas += 1
            counts_M[M_cur] = counts_M.get(M_cur, 0) + 1
            if M_cur > max_M:
                max_M = M_cur
            if K0_n > max_K0:
                max_K0 = K0_n
            if v > max_v_hit:
                max_v_hit = v

            a_n = a << (v + 1)
            b_n = (-val) << v
            if guardar_hijas:
                hijas.append((a_n, b_n, m, cd_fac, r_cur, M_cur, K0_n))

            start = max(K_ini, K0_n)
            first = start + ((r_cur - start) % M_cur)
            for K in range(first, K_fin + 1, M_cur):
                num = a_n * (1 << K) + b_n
                assert num % m == 0
                pred_rango[K].append(num // m)

            val += c2

    dens = sum_fracs([Fraction(cnt, mod) for mod, cnt in counts_M.items()])
    return hijas, cnt_hijas, dens, max_M, max_K0, max_v_hit, pred_rango

def dec_trunc(frac, digitos=10):
    """Expansion decimal truncada con aritmetica entera exacta (sin float)."""
    ent = frac.numerator // frac.denominator
    rem = frac.numerator % frac.denominator
    dec = (rem * (10 ** digitos)) // frac.denominator
    return f"{ent}.{dec:0{digitos}d}"

def num_cifras(n):
    return len(str(n))

print("CRIPTIDO-S26 r06 — Generador exacto del arbol de parada, niveles 1..10 (Gemini)")
print("=" * 96)

MAX_NIVEL = 10
K_INI, K_FIN = 200, 400

# [1] Generacion exacta de niveles 1..10 y comprobacion exhaustiva de rama o = 3
lvl = [(1, 0, 1, {}, 0, 1, 1)]
densidades = {}
sumas_acum = {}
pred_por_nivel = {}
o3_resumen = []
suma_acum = Fraction(0)

print("[1] Niveles 1..10: familias, densidades exactas, razones, sumas acumuladas, max M y max K0")
print("    n  | familias | dens(n) trunc.  | cifras(num/den) | dens(n)/dens(n-1) | acum(1..n)   | acum(0..n)")
print("    " + "-" * 98)

meta_niveles = []
for n in range(1, MAX_NIVEL + 1):
    hits_o3, max_v_o3 = comprobar_o3_nivel(lvl)
    assert hits_o3 == 0, f"Hallado nodo o=3 en nivel {n}"
    o3_resumen.append((n, len(lvl), hits_o3, max_v_o3))

    lvl, cnt, dens, max_M, max_K0, max_v_hit, pred_r = expandir_nivel(
        lvl, guardar_hijas=(n < MAX_NIVEL), K_ini=K_INI, K_fin=K_FIN
    )
    densidades[n] = dens
    suma_acum += dens
    sumas_acum[n] = suma_acum
    pred_por_nivel[n] = pred_r
    meta_niveles.append((n, cnt, dens, max_M, max_K0, max_v_hit))

    razon_str = "-"
    if n > 1:
        razon_str = dec_trunc(dens / densidades[n - 1], 8)
    cif_str = f"{num_cifras(dens.numerator)}/{num_cifras(dens.denominator)}"
    acum0 = suma_acum + 1
    print(f"    {n:2d} | {cnt:8d} | {dec_trunc(dens, 12)}  | {cif_str:>15s} | {razon_str:>17s} | {dec_trunc(suma_acum, 10)} | {dec_trunc(acum0, 10)}")

assert densidades[1] == Fraction(3, 4)
assert densidades[2] == Fraction(269, 360)
assert densidades[3] == Fraction(7311553, 12530700)
assert densidades[4] == Fraction(13969149647113, 29472112419750)

print()
print("    Valores de control (niveles 1..4 == Paso 5): OK")
print("    Fracciones exactas para niveles 1..5:")
for n in range(1, 6):
    d = densidades[n]
    print(f"      Nivel {n}: {d.numerator}/{d.denominator}")
print("    Cotas observadas por nivel (max_v_hit, max_M, max_K0):")
for (n, cnt, dens, max_M, max_K0, max_v_hit) in meta_niveles:
    print(f"      Nivel {n:2d}: max_v={max_v_hit:2d} | max_M = {max_M} ({num_cifras(max_M)} cifras) | max_K0 = {max_K0} ({num_cifras(max_K0)} cifras)")

# [2] Confirmacion de la rama o = 3 en todos los niveles 1..10 para todo K >= 1
print()
print("[2] Rama o = 3 (comprobacion exacta para todo K >= 1 mediante cota 2^v <= c*v + max(1, |3c-b|)):")
tot_padres = sum(p for (_, p, _, _) in o3_resumen)
for (n, npadres, hits, mv) in o3_resumen:
    print(f"      Nivel {n - 1:2d} -> {n:2d} ({npadres:6d} familias padre, max cota v = {mv:2d}): {hits} nodos o=3")
print(f"    Total: 0 nodos o=3 en los niveles 1..{MAX_NIVEL} (sobre {tot_padres} familias padre): OK")

# [3] Contraste K a K contra fuerza bruta para todo K en [200, 400] en los niveles 1..10
nK = K_FIN - K_INI + 1
sum_nodos = {n: 0 for n in range(1, MAX_NIVEL + 1)}
max_nodos = {n: 0 for n in range(1, MAX_NIVEL + 1)}

for K in range(K_INI, K_FIN + 1):
    actual = [1 << K]
    for n in range(1, MAX_NIVEL + 1):
        nxt = []
        for x in actual:
            nxt.extend(preimagenes_directas(x))
        nxt.sort()
        assert len(nxt) == len(set(nxt))
        pred = sorted(pred_por_nivel[n][K])
        assert pred == nxt, f"Desajuste en K={K}, nivel={n}"
        sum_nodos[n] += len(nxt)
        if len(nxt) > max_nodos[n]:
            max_nodos[n] = len(nxt)
        actual = nxt

print()
print(f"[3] Contraste K a K fuerza bruta vs familias en K in [{K_INI}, {K_FIN}] ({nK} valores), niveles 1..{MAX_NIVEL}: OK")
print("    Coincidencia exacta (numero de nodos y conjunto exacto de nodos) en cada K y cada nivel:")
for n in range(1, MAX_NIVEL + 1):
    media = Fraction(sum_nodos[n], nK)
    print(f"      Nivel {n:2d}: total nodos = {sum_nodos[n]:3d} | media = {media.numerator}/{media.denominator} = {dec_trunc(media, 6)} | max/K = {max_nodos[n]}")

print("=" * 96)
print("FIN verificacion r06")
