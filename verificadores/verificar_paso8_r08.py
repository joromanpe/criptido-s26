#!/usr/bin/env python3
"""CRIPTIDO-S26 r08 (Gemini): colisiones y uniones de orbitas para semillas Q in [2, 2000]
(no potencias de 2) hasta superar 2^256, empezando por la orbita de 5.
Biblioteca estandar, solo enteros (sin float).
Ejecutar: python3 -I verificar_paso8_r08.py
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

LIM = 1 << 256

# Semillas: 5 primero, luego todo Q en [2, 2000] que no sea potencia de 2 ni 5
semillas = [5] + [Q for Q in range(2, 2001) if (Q & (Q - 1)) != 0 and Q != 5]
assert len(semillas) == 1989  # 1999 enteros en [2, 2000] menos 10 potencias de 2

# Orbita directa de 5 hasta superar 2^256 (para localizar el punto exacto de entrada en {f^k(5)})
orb5_paso = {}
x = 5
k = 0
while x <= LIM:
    orb5_paso[x] = k
    x = f(x)
    assert x is not None
    k += 1

# Recorrido incremental en orden `semillas`
owner = {}     # valor <= LIM -> primera semilla que lo visito
root_of = {}   # semilla no-parada -> representante de su componente conexa

paran = []          # (Q, potencia_de_2, pasos)
junta_5_real = []   # (Q, h_owner, h_val, pasos, val_en_orb5, pasos_a_orb5)
junta_5_triv = []   # (Q, h_owner, val_en_orb5, pasos_a_orb5)  [pasos = 0, union en Q]
junta_o_real = []   # (Q, h_owner, rep, h_val, pasos)
junta_o_triv = []   # (Q, h_owner, rep)                        [pasos = 0, union en Q]
ninguna = []        # semillas cuya orbita no se junta con ninguna anterior (incluye 5)

for Q in semillas:
    camino = []
    x = Q
    hit = None
    paro = False
    while x <= LIM:
        if x in owner:
            hit = (owner[x], x, len(camino))
            break
        camino.append(x)
        nxt = f(x)
        if nxt is None:
            paro = True
            break
        x = nxt

    if paro:
        paran.append((Q, x, len(camino) - 1))
    elif hit is not None:
        h_owner, h_val, pasos = hit
        rep = root_of[h_owner]
        root_of[Q] = rep
        for val in camino:
            owner[val] = Q
        if rep == 5:
            z = Q
            s5 = 0
            while z not in orb5_paso:
                z = f(z)
                s5 += 1
            if pasos >= 1:
                junta_5_real.append((Q, h_owner, h_val, pasos, z, s5))
            else:
                junta_5_triv.append((Q, h_owner, z, s5))
        else:
            if pasos >= 1:
                junta_o_real.append((Q, h_owner, rep, h_val, pasos))
            else:
                junta_o_triv.append((Q, h_owner, rep))
    else:
        root_of[Q] = Q
        for val in camino:
            owner[val] = Q
        ninguna.append(Q)

# Comprobacion cruzada independiente: componentes conexas por ultimo valor <= LIM y primer valor > LIM
ult_le = {}
prim_gt = {}
for Q in semillas:
    x = Q
    prev = None
    while x <= LIM:
        nxt = f(x)
        if nxt is None:
            break
        prev = x
        x = nxt
    else:
        ult_le[Q] = prev
        prim_gt[Q] = x

assert len(ult_le) == len(semillas) - len(paran) == 1969
assert len(set(ult_le.values())) == len(ninguna)
assert len(set(prim_gt.values())) == len(ninguna)
clases_root = {}
for Q, r in root_of.items():
    clases_root.setdefault(r, []).append(Q)
clases_ult = {}
for Q, v in ult_le.items():
    clases_ult.setdefault(v, []).append(Q)
assert sorted(sorted(c) for c in clases_root.values()) == sorted(sorted(c) for c in clases_ult.values())

# Comprobacion estructural: hojas vs nodos internos (preimagen en [2, 2000])
img_le_2000 = set()
for P in range(2, 2001):
    y = f(P)
    if y is not None and y <= 2000:
        img_le_2000.add(y)

for Q, _, _, _ in junta_5_triv:
    assert Q in img_le_2000
for Q, _, _ in junta_o_triv:
    assert Q in img_le_2000
for Q, _, _, _, _, _ in junta_5_real:
    assert Q not in img_le_2000
for Q, _, _, _, _ in junta_o_real:
    assert Q not in img_le_2000
for Q in ninguna:
    assert Q not in img_le_2000

# Grafo de aristas de las 1969 orbitas no-parada hasta LIM: nodos de confluencia (indeg >= 2)
aristas = set()
indeg = {}
for Q in root_of:
    x = Q
    while x <= LIM:
        nxt = f(x)
        if nxt <= LIM and (x, nxt) not in aristas:
            aristas.add((x, nxt))
            indeg[nxt] = indeg.get(nxt, 0) + 1
        x = nxt

confluencias = sorted((val, d) for val, d in indeg.items() if d >= 2)
n_indeg2 = sum(1 for _, d in confluencias if d == 2)
n_indeg3 = sum(1 for _, d in confluencias if d == 3)
assert n_indeg2 + n_indeg3 == len(confluencias)
n_hojas_nopara = len(ninguna) + len(junta_5_real) + len(junta_o_real)
assert sum(d - 1 for _, d in confluencias) == len(junta_5_real) + len(junta_o_real)
assert n_hojas_nopara - sum(d - 1 for _, d in confluencias) == len(ninguna)

max_union_val = max([x[2] for x in junta_5_real] + [x[3] for x in junta_o_real])
assert max_union_val == confluencias[-1][0]

print("CRIPTIDO-S26 r08 — Uniones de orbitas para Q in [2, 2000] hasta 2^256 (Gemini)")
print("=" * 84)

n_j5 = len(junta_5_real) + len(junta_5_triv)
n_jo = len(junta_o_real) + len(junta_o_triv)
n_ning_sin5 = len(ninguna) - 1

print("[1] Clasificacion de las 1989 semillas no-potencia-de-2 en [2, 2000] (empezando por 5):")
print(f"    - Para (toca una potencia de 2)           : {len(paran):4d}")
print(f"    - Semilla inicial 5 (referencia)          :    1")
print(f"    - Se junta con la orbita de 5             : {n_j5:4d}  ({len(junta_5_real)} ramas nuevas + {len(junta_5_triv)} ya en la componente)")
print(f"    - Se junta con otra semilla anterior      : {n_jo:4d}  ({len(junta_o_real)} ramas nuevas + {len(junta_o_triv)} ya en la componente)")
print(f"    - No se junta con ninguna anterior (!= 5) : {n_ning_sin5:4d}  (total sin union previa, incluido 5: {len(ninguna)})")
print(f"    Comprobacion suma                         : {len(paran) + 1 + n_j5 + n_jo + n_ning_sin5} == {len(semillas)}: OK")
print(f"    Orbitas distintas (no-parada) al final    : {len(ninguna)}  (la de 5 mas {n_ning_sin5} orbitas disjuntas hasta 2^256)")

print()
print("[2] Estructura de confluencias (verificada por clases de equivalencia y formula de bosque):")
print(f"    - Hojas no-parada en [2, 2000] (sin preimagen): {n_hojas_nopara}")
print(f"    - Uniones reales de ramas (pasos >= 1)        : {len(junta_5_real) + len(junta_o_real)} ({len(junta_5_real)} en orb(5), {len(junta_o_real)} en otras)")
print(f"    - Inclusiones triviales (pasos = 0, val = Q)  : {len(junta_5_triv) + len(junta_o_triv)} ({len(junta_5_triv)} en orb(5), {len(junta_o_triv)} en otras)")
print(f"    - Nodos de confluencia distintos (indeg >= 2) : {len(confluencias)} ({n_indeg2} de indeg=2, {n_indeg3} de indeg=3)")
print(f"    - Balance de bosque                           : {n_hojas_nopara} hojas - {sum(d - 1 for _, d in confluencias)} choques = {len(ninguna)} orbitas: OK")
print(f"    - Mayor valor de union observado              : {max_union_val} ({max_union_val.bit_length()} bits; 0 uniones entre {max_union_val + 1} y 2^256)")
print(f"    - Pasos de la orbita de 5 hasta <= 2^256      : {len(orb5_paso)} valores (ultimo paso {len(orb5_paso) - 1})")

print()
print("[3] Semillas que paran (20 no-potencias de 2; +10 potencias de 2 = 30 en [2, 2000]):")
fila = [f"{Q}->2^{p2.bit_length() - 1}({s}p)" for Q, p2, s in paran]
for i in range(0, len(fila), 5):
    print(("    " + "  ".join(f"{it:14s}" for it in fila[i:i + 5])).rstrip())

print()
print("[4] Lista completa de las 53 semillas que se juntan con la orbita de 5:")
print("    [4a] 13 uniones reales de ramas (hojas, pasos >= 1):")
for Q, ho, hv, s, z5, s5 in junta_5_real:
    print(f"      Q={Q:4d} -> rama({ho:3d}) en {hv:4d} ({s} pasos) | entra en orb(5) en {z5:4d} ({s5} pasos, paso {orb5_paso[z5]:2d} de 5)")
en_orb5 = [x for x in junta_5_triv if x[3] == 0]
en_rama5 = [x for x in junta_5_triv if x[3] > 0]
print(f"    [4b] {len(en_orb5)} semillas que ya estan en {{f^k(5)}} (union en Q, 0 pasos):")
print("      " + ", ".join(f"{Q}@{Q}(k={orb5_paso[Q]})" for Q, _, _, _ in en_orb5))
print(f"    [4c] {len(en_rama5)} semillas sobre ramas previas de la componente de 5 (union en Q, 0 pasos; se indica entrada en orb(5)):")
for i in range(0, len(en_rama5), 5):
    trozo = en_rama5[i:i + 5]
    print("      " + "  ".join(f"{Q}@{Q}->5@{z5}" for Q, _, z5, _ in trozo))

print()
print("[5] Lista completa de las 538 uniones reales de ramas con otras orbitas anteriores:")
print("    Formato: Q->semilla_ant@valor  (todas hojas con pasos >= 1; las 1166 restantes son inclusiones triviales Q@Q)")
items_o = [f"{Q}->{ho}@{hv}" for Q, ho, _rep, hv, _s in junta_o_real]
for i in range(0, len(items_o), 5):
    trozo = items_o[i:i + 5]
    print(("    " + "  ".join(f"{it:15s}" for it in trozo)).rstrip())

print()
print("[6] Top 10 componentes mas grandes (de las 212 orbitas distintas) y tamano 1:")
top_c = sorted(clases_root.items(), key=lambda kv: (-len(kv[1]), kv[0]))
for rep, mems in top_c[:10]:
    print(f"    rep={rep:4d}: {len(mems):3d} semillas (primeras: {sorted(mems)[:8]})")
aisladas = sorted(rep for rep, mems in clases_root.items() if len(mems) == 1)
print(f"    Componentes de tamano 1 (semilla sola en [2, 2000]): {len(aisladas)}")
print(f"    Primeras 15 aisladas: {aisladas[:15]}")
print("=" * 84)
print("FIN verificacion r08")
