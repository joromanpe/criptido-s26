#!/usr/bin/env python3
"""CRIPTIDO-S26 r10 (Gemini): distribuciones ponderadas por densidad de
v_3(c) - v_3(M), v_3(c), v_3(M) y u = v_3(ord_{c_0}(2)) en los niveles 1..8
del arbol de 2^K (Parte A), y verificaciones de los resultados parciales [D]
y contraejemplos locales [E] de la Parte B.
Biblioteca estandar, solo enteros y Fraction (sin float).
Ejecutar: python3 -I verificar_paso10_r10.py
"""
import math
from fractions import Fraction

D_TABLE = [(1 << (v + 1)) + 1 for v in range(512)]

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

def vp(n, p):
    cnt = 0
    while n % p == 0:
        n //= p
        cnt += 1
    return cnt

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

def dec_trunc(frac, digitos=6):
    """Expansion decimal truncada con aritmetica entera exacta (sin float)."""
    neg = frac < 0
    fa = -frac if neg else frac
    ent = fa.numerator // fa.denominator
    rem = fa.numerator % fa.denominator
    dec = (rem * (10 ** digitos)) // fa.denominator
    sign = "-" if neg else ""
    return f"{sign}{ent}.{dec:0{digitos}d}"

def expandir_nivel(fams):
    hijas = []
    for (a, b, c, c_fac, r_dom, M_dom, K0, ruta) in fams:
        A_exp = a.bit_length() - 1
        V = V_explicito(a, b, c)
        c2 = 2 * c
        val = -(2 * b + c)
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
            hijas.append((a_n, b_n, m, cd_fac, r_cur, M_cur, K0_n, ruta + (v,)))
            val += c2
    return hijas

def normalizar(mapa_M):
    """Dada {valor: {M: cuenta}}, devuelve ({valor: prob}, media, dens_total)."""
    crudo = {k: sum_fracs([Fraction(cnt, mod) for mod, cnt in dm.items()]) for k, dm in mapa_M.items()}
    tot = sum_fracs(list(crudo.values()))
    probs = {k: val / tot for k, val in crudo.items()}
    assert sum_fracs(list(probs.values())) == 1
    media = sum_fracs([Fraction(k) * p for k, p in probs.items()])
    return probs, media, tot

print("CRIPTIDO-S26 r10 — Distribuciones 3-adicas (niveles 1..8) y cotas de Parte B (Gemini)")
print("=" * 94)

# Generacion de los niveles 1..8
MAX_NIVEL = 8
niveles = [[(1, 0, 1, {}, 0, 1, 1, ())]]
for n in range(1, MAX_NIVEL + 1):
    niveles.append(expandir_nivel(niveles[-1]))

# [1] Parte A: distribuciones ponderadas por densidad 1/M y comprobacion de Proposicion B2
datos_n = []
total_fams = 0
for n in range(1, MAX_NIVEL + 1):
    fams = niveles[n]
    by_diff, by_ec, by_em, by_u = {}, {}, {}, {}
    m_const, m_e0 = {}, {}
    for (a, b, c, c_fac, r, M, K0, ruta) in fams:
        total_fams += 1
        ec = vp(c, 3)
        em = vp(M, 3)
        diff = ec - em
        assert diff <= 1

        # Verificacion de Proposicion B2 en cada familia
        ec_lte = sum(1 + vp(vi + 1, 3) for vi in ruta if (vi & 1) == 0)
        assert ec == ec_lte
        u = 0
        for p in c_fac:
            if p != 3:
                ord_p, _ = get_ord_and_tbl_p(p)
                u = max(u, vp(ord_p, 3))
        assert em == (max(ec - 1, u) if ec >= 1 else u)
        if diff <= 0:
            m_const[M] = m_const.get(M, 0) + 1
            if ec == 0:
                m_e0[M] = m_e0.get(M, 0) + 1
            else:
                assert any((vi & 1) == 1 and (vi + 1) % (2 * (3 ** ec)) == 0 for vi in ruta)

        for mp, key in ((by_diff, diff), (by_ec, ec), (by_em, em), (by_u, u)):
            mp.setdefault(key, {})
            mp[key][M] = mp[key].get(M, 0) + 1

    p_diff, m_diff, dens_tot = normalizar(by_diff)
    p_ec, m_ec, _ = normalizar(by_ec)
    p_em, m_em, _ = normalizar(by_em)
    p_u, m_u, _ = normalizar(by_u)
    assert m_diff == m_ec - m_em
    dens_const = sum_fracs([Fraction(cnt, mod) for mod, cnt in m_const.items()])
    dens_e0 = sum_fracs([Fraction(cnt, mod) for mod, cnt in m_e0.items()])
    datos_n.append((n, len(fams), dens_tot, dens_const, dens_e0, p_diff, m_diff, p_ec, m_ec, p_em, m_em, p_u, m_u))

print("[1] Resumen de medias ponderadas por densidad y distribucion de Delta_3 = v_3(c) - v_3(M):")
print("    n | fams  | E[v3(c)] | E[v3(M)] | E[Delta3] | E[u]     | P(D3=-1) | P(D3=0)  | P(D3=1)=f_R")
print("    " + "-" * 90)
for (n, nf, _dt, _dc, _de0, pd, md, _pec, mec, _pem, mem, _pu, mu) in datos_n:
    assert set(pd.keys()).issubset({-1, 0, 1})
    p_m1 = pd.get(-1, Fraction(0))
    p_0 = pd.get(0, Fraction(0))
    p_1 = pd.get(1, Fraction(0))
    print(
        f"    {n} | {nf:5d} | {dec_trunc(mec, 6)} | {dec_trunc(mem, 6)} |  {dec_trunc(md, 6)} "
        f"| {dec_trunc(mu, 6)} | {dec_trunc(p_m1, 6)} | {dec_trunc(p_0, 6)} | {dec_trunc(p_1, 6)}"
    )

print()
print("[2] Distribuciones ponderadas completas de v_3(c), v_3(M) y u = v_3(ord_{c_0}(2)) (trunc. 6 dec.):")
for (n, _nf, _dt, _dc, _de0, _pd, _md, pec, _mec, pem, _mem, pu, _mu) in datos_n:
    s_ec = ", ".join(f"{k}:{dec_trunc(pec[k], 6)}" for k in sorted(pec))
    s_em = ", ".join(f"{k}:{dec_trunc(pem[k], 6)}" for k in sorted(pem))
    s_u = ", ".join(f"{k}:{dec_trunc(pu[k], 6)}" for k in sorted(pu))
    print(f"    Nivel {n}:")
    print(f"      v_3(c): {s_ec}")
    print(f"      v_3(M): {s_em}")
    print(f"      u     : {s_u}")

print()
print("[3] Fracciones exactas de Delta_3 = v_3(c) - v_3(M) y medias en niveles 1..3:")
for (n, _nf, _dt, _dc, _de0, pd, md, _pec, mec, _pem, mem, _pu, _mu) in datos_n[:3]:
    s_pd = ", ".join(f"{k}: {pd[k]}" for k in sorted(pd))
    print(f"    Nivel {n}: Delta_3 = {{{s_pd}}} | E[v3(c)]={mec}, E[v3(M)]={mem}, E[Delta3]={md}")

# [4] Comprobacion de Proposicion B1: cota inferior dens(n) >= dens_R(n) >= (1/8)*(538/765)^(n-3)
assert (2 ** 2 - 1) == 3 and 3 % 9 != 0
assert (2 ** 4 - 1) == 15 and 15 % 25 != 0
assert (2 ** 8 - 1) == 255 and 255 == 15 * 17 and 255 % 289 != 0
Q3_12 = (128 * (1 << 12) - 518) // 255
assert (128 * (1 << 12) - 518) % 255 == 0 and Q3_12 == 2054
assert f(f(f(Q3_12))) == (1 << 12)

base_q = Fraction(538, 765)
assert base_q == Fraction(1, 3) + Fraction(1, 5) + Fraction(1, 9) + Fraction(1, 17)
print()
print("[4] Proposicion B1 (subarbol {0,1,2,3} desde F*=(0,3,1), c=255, M=8) y Proposicion B2:")
for n in range(3, MAX_NIVEL + 1):
    sub = [fam for fam in niveles[n] if fam[7][:3] == (0, 3, 1) and all(v in (0, 1, 2, 3) for v in fam[7][3:])]
    assert len(sub) == 4 ** (n - 3)
    for fam in sub:
        assert vp(fam[2], 3) - vp(fam[5], 3) == 1
    dens_sub = sum_fracs([Fraction(1, fam[5]) for fam in sub])
    esperado = Fraction(1, 8) * (base_q ** (n - 3))
    assert dens_sub == esperado
    dens_tot = datos_n[n - 1][2]
    assert dens_tot >= dens_sub
    print(f"    Nivel {n}: {len(sub):4d} familias en subarbol | dens_sub = {dec_trunc(dens_sub, 8)} == (1/8)*(538/765)^{n - 3} <= dens({n}) = {dec_trunc(dens_tot, 8)}: OK")
print(f"    Proposicion B2 verificada en las {total_fams} familias de niveles 1..8: OK")

# [5] Comprobacion de cotas del Corolario B3 y contraejemplos de contraccion local [E]
assert Fraction(1, 5) + Fraction(1, 17) + Fraction(1, 48) == Fraction(1141, 4080) < Fraction(7, 25)
assert Fraction(4, 9) + Fraction(1, 24) == Fraction(35, 72) < Fraction(1, 2)
assert Fraction(7, 25) + Fraction(1, 6) == Fraction(67, 150)
lam_7 = sum(Fraction(1, (1 << (v + 1)) + 1) for v in range(7))
assert lam_7 > Fraction(3, 4)
assert Fraction(67, 150) / Fraction(3, 4) == Fraction(134, 225)
for nn in range(1, 40):
    lhs = Fraction(16, 27) * (nn + 1) * (Fraction(134, 225) ** (nn - 1))
    rhs = Fraction(4, 1) * (Fraction(2, 3) ** nn)
    assert lhs <= rhs, nn

print()
print("[5] Evolucion de dens_const(n) y contraejemplos de contraccion local familia a familia:")
for idx, (n, _nf, dt, dc, de0, _pd, _md, _pec, _mec, _pem, _mem, _pu, _mu) in enumerate(datos_n):
    f_c = dc / dt
    r_dc = dec_trunc(dc / datos_n[idx - 1][3], 6) if idx > 0 else "   -    "
    print(f"    Nivel {n}: dens_const = {dec_trunc(dc, 8)} (e=0: {dec_trunc(de0, 8)}, e>=1: {dec_trunc(dc - de0, 8)}) | rat={r_dc} | 1-f_R={dec_trunc(f_c, 8)}")

ej1 = [fam for fam in niveles[2] if fam[7] == (1, 5)][0]
ch1_e0 = [ch for ch in expandir_nivel([ej1]) if (ch[7][-1] & 1) == 1]
rat1 = sum_fracs([Fraction(ej1[5], ch[5]) for ch in ch1_e0])
assert rat1 == Fraction(93, 130) > Fraction(538, 765)

ej2 = [fam for fam in niveles[7] if fam[7] == (1, 1, 1, 5, 5, 1, 5)][0]
ch2_c = [ch for ch in expandir_nivel([ej2]) if vp(ch[5], 3) >= vp(ch[2], 3)]
rat2 = sum_fracs([Fraction(ej2[5], ch[5]) for ch in ch2_c])
assert rat2 > 1
print(f"    Contraejemplo E0->E0    (n=2, ruta (1,5))          : factor = {rat1} = {dec_trunc(rat1, 6)} > 538/765 = {dec_trunc(base_q, 6)}")
print(f"    Contraejemplo Const->C  (n=7, ruta (1,1,1,5,5,1,5)): factor = {rat2} = {dec_trunc(rat2, 6)} > 1")
print("    Corolario B3 (cotas racionales 7/25, 1/2, 67/150, 134/225 y 4*(2/3)^n): OK")
print("=" * 94)
print("FIN verificacion r10")
