#!/usr/bin/env python3
"""CRIPTIDO-S26 r09 (Gemini): clasificacion exacta de T(K) mod 3 en los niveles 1..8
del arbol de parada de 2^K (Parte A verificada en cada familia y reparto de densidades
de la Parte B en cuatro fracciones exactas).
Biblioteca estandar, solo enteros y Fraction (sin float).
Ejecutar: python3 -I verificar_paso9_r09.py
"""
import math
from fractions import Fraction

D_TABLE = [(1 << (v + 1)) + 1 for v in range(512)]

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
    g = math.gcd(m1, m2)
    if (r1 - r2) % g != 0:
        return None
    lcm = (m1 // g) * m2
    inv = pow(m1 // g, -1, m2 // g)
    t = (((r2 - r1) // g) * inv) % (m2 // g)
    return (r1 + m1 * t) % lcm, lcm

def sum_fracs(fracs):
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

def vp(n, p):
    cnt = 0
    while n % p == 0:
        n //= p
        cnt += 1
    return cnt

def dec_trunc(frac, digitos=10):
    """Expansion decimal truncada con aritmetica entera exacta (sin float)."""
    ent = frac.numerator // frac.denominator
    rem = frac.numerator % frac.denominator
    dec = (rem * (10 ** digitos)) // frac.denominator
    return f"{ent}.{dec:0{digitos}d}"

def expandir_nivel(fams):
    """Genera el nivel siguiente del arbol de 2^K (igual que en el Paso 6)."""
    hijas = []
    for (a, b, c, c_fac, r_dom, M_dom, K0, _v_prev) in fams:
        A_exp = a.bit_length() - 1
        V = V_explicito(a, b, c)
        c2 = 2 * c
        val = -(2 * b + c)  # val = 2*c*v - 2*b - c
        for v in range(V + 1):
            d = D_TABLE[v] if v < len(D_TABLE) else ((1 << (v + 1)) + 1)
            rhs_d = val % d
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

            rhs_thr = 5 * m + val
            if rhs_thr <= 0:
                k_thr = 0
            else:
                need = (rhs_thr + 2 * a - 1) // (2 * a)
                k_thr = (need - 1).bit_length() if need > 1 else 0
            K_min = max(K0, k_thr)
            K0_n = K_min + ((r_cur - K_min) % M_cur)

            a_n = a << (v + 1)
            b_n = (-val) << v
            hijas.append((a_n, b_n, m, cd_fac, r_cur, M_cur, K0_n, v))
            val += c2
    return hijas

def clasificar_mod3(a, b, c, r, M, K0):
    """Clasifica T(K) mod 3 en '0', '1', '2' (constante) o 'R' (repartida).
    Verifica en cada familia la equivalencia de los criterios de la Parte A.
    """
    assert (a & (a - 1)) == 0 and a >= 2
    assert (c & 1) == 1 and c >= 3
    assert (M & 1) == 0 and pow(2, M, c) == 1

    e_c = vp(c, 3)
    e_M = vp(M, 3)
    es_const_v3 = (e_M >= e_c)
    es_const_pow = (pow(2, M, 3 * c) == 1)
    assert es_const_v3 == es_const_pow
    if not es_const_v3:
        assert e_c >= 1 and e_M == e_c - 1

    # Evaluacion exacta de T(K0 + t*M) mod 3 para t = 0, 1, 2
    m3 = 3 * c
    vals = []
    for t in range(3):
        Kt = K0 + t * M
        num_mod = (a * pow(2, Kt, m3) + b) % m3
        assert num_mod % c == 0
        vals.append((num_mod // c) % 3)

    if es_const_v3:
        assert vals[0] == vals[1] == vals[2]
        return str(vals[0]), e_c > 0
    else:
        assert set(vals) == {0, 1, 2}
        return "R", True

print("CRIPTIDO-S26 r09 — Reparto de T(K) mod 3 en los niveles 1..8 (Gemini)")
print("=" * 96)

# [1] Verificacion del lema auxiliar ord_{3^k}(2) = 2*3^(k-1) para k = 1..15
for k in range(1, 16):
    mod_k = 3 ** k
    mod_k1 = 3 ** (k + 1)
    L_k = 2 * (3 ** (k - 1))
    val_k = pow(2, L_k, mod_k1)
    assert (val_k - 1) % mod_k == 0
    u_k = ((val_k - 1) // mod_k) % 3
    assert u_k == 1
print("[1] Lema auxiliar 2^(2*3^(k-1)) = 1 + u_k*3^k (mod 3^(k+1)) con u_k = 1 (mod 3), k=1..15: OK")

# [2] Generacion de niveles 1..8 del arbol de 2^K
MAX_NIVEL = 8
niveles = [[(1, 0, 1, {}, 0, 1, 1, -1)]]
for n in range(1, MAX_NIVEL + 1):
    niveles.append(expandir_nivel(niveles[-1]))

# [3] Clasificacion familia a familia, reparto de densidad y contraste con v=0 del nivel n+1
print()
print("[2] Reparto exacto de la densidad de cada nivel n = 1..8 en las cuatro partes:")
print("    n | fams  | f_0 (const 0) | f_1 (const 1) | f_2 (const 2) | f_R (repart.) | f_1 + f_R/3  | |err a 1/3|")
print("    " + "-" * 101)

resumen_exacto = []
total_fams_chk = 0
for n in range(1, MAX_NIVEL + 1):
    fams = niveles[n]
    by_cat_M = {"0": {}, "1": {}, "2": {}, "R": {}}
    cnt_cat = {"0": 0, "1": 0, "2": 0, "R": 0}
    cnt_const_div3 = 0
    for (a, b, c, _cf, r, M, K0, _v) in fams:
        cat, div3 = clasificar_mod3(a, b, c, r, M, K0)
        cnt_cat[cat] += 1
        by_cat_M[cat][M] = by_cat_M[cat].get(M, 0) + 1
        if cat != "R" and div3:
            cnt_const_div3 += 1
        total_fams_chk += 1

    dens_cat = {cat: sum_fracs([Fraction(cnt, mod) for mod, cnt in dM.items()]) for cat, dM in by_cat_M.items()}
    dens_tot = dens_cat["0"] + dens_cat["1"] + dens_cat["2"] + dens_cat["R"]
    frac_cat = {cat: dens_cat[cat] / dens_tot for cat in ("0", "1", "2", "R")}
    assert frac_cat["0"] + frac_cat["1"] + frac_cat["2"] + frac_cat["R"] == 1

    eff_1 = frac_cat["1"] + frac_cat["R"] / 3
    err = abs(eff_1 - Fraction(1, 3))
    dens_eff_1 = dens_cat["1"] + dens_cat["R"] / 3

    # Contraste exacto con la densidad de hijas v=0 en el nivel n+1
    if n < MAX_NIVEL:
        v0_M = {}
        for fam in niveles[n + 1]:
            if fam[7] == 0:
                v0_M[fam[5]] = v0_M.get(fam[5], 0) + 1
        dens_v0_next = sum_fracs([Fraction(cnt, mod) for mod, cnt in v0_M.items()])
        assert dens_v0_next == dens_eff_1, f"Desajuste v=0 en nivel {n}->{n + 1}"

    resumen_exacto.append((n, len(fams), cnt_cat, cnt_const_div3, dens_tot, frac_cat, eff_1, err))
    print(
        f"    {n} | {len(fams):5d} |  {dec_trunc(frac_cat['0'], 10)} |  {dec_trunc(frac_cat['1'], 10)} "
        f"|  {dec_trunc(frac_cat['2'], 10)} |  {dec_trunc(frac_cat['R'], 10)} "
        f"| {dec_trunc(eff_1, 10)} | {dec_trunc(err, 10)}"
    )

# Control contra densidades de los pasos 5 y 6
assert resumen_exacto[0][4] == Fraction(3, 4)
assert resumen_exacto[1][4] == Fraction(269, 360)
assert resumen_exacto[2][4] == Fraction(7311553, 12530700)
assert resumen_exacto[3][4] == Fraction(13969149647113, 29472112419750)

print()
print(f"[3] Verificaciones cruzadas sobre las {total_fams_chk} familias (niveles 1..8):")
print("    - Parte A (criterio v_3(M) >= v_3(c) <=> 2^M = 1 mod 3c <=> T mod 3 constante): OK")
print("    - Identidad exacta dens_1(n) + dens_R(n)/3 == dens(nivel n+1, v=0) para n=1..7: OK")
print("    - Conteo de familias por categoria (0, 1, 2, R) y constantes con 3|c:")
for (n, nf, cnt_cat, cdiv3, _dt, _fc, _e1, _er) in resumen_exacto:
    nconst = cnt_cat["0"] + cnt_cat["1"] + cnt_cat["2"]
    print(
        f"      Nivel {n}: total={nf:5d} | const={nconst:4d} (0:{cnt_cat['0']:3d}, 1:{cnt_cat['1']:3d}, 2:{cnt_cat['2']:3d}; "
        f"de ellas con 3|c: {cdiv3:3d}) | repartidas={cnt_cat['R']:5d}"
    )

print()
print("[4] Fracciones irreducibles exactas (niveles 1..4) y numero de cifras num/den (niveles 5..8):")
for (n, _nf, _cc, _c3, _dt, fc, e1, _er) in resumen_exacto:
    if n <= 4:
        print(f"    Nivel {n}:")
        print(f"      f_0 = {fc['0']}")
        print(f"      f_1 = {fc['1']}")
        print(f"      f_2 = {fc['2']}")
        print(f"      f_R = {fc['R']}")
        print(f"      f_1 + f_R/3 = {e1}")
    else:
        cifs = ", ".join(f"f_{k}: {len(str(fc[k].numerator))}/{len(str(fc[k].denominator))}" for k in ("0", "1", "2", "R"))
        print(f"    Nivel {n} (cifras num/den): {cifs}, f_1+f_R/3: {len(str(e1.numerator))}/{len(str(e1.denominator))}")

print("=" * 96)
print("FIN verificacion r09")
