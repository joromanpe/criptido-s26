# El árbol de parada del críptido 1RB1LA_0LC0RC_1LE1RD_1RE1RC_1LF0LA_---1LE

CRIPTIDO-S26, pasos 0 a 6. Documento consolidado, 20 de diciembre de 2026.

Esta línea la dirijo yo, José Luis Román Pérez, y la he hecho con ayuda de dos IA. Gemini escribió las demostraciones y el generador exacto de los pasos 1 a 6. Claude propuso los enunciados de los pasos 1 a 3, revisó cada paso buscando fallos y escribió las comprobaciones independientes.

Uso estas etiquetas: [D] demostración, [E] cálculo finito ejecutado, [C] condicional, [H] heurística o pendiente y [F] corrección.

Todos los programas usan solo la biblioteca estándar de Python, con enteros y fracciones exactas y sin float (Decimal solo aparece en las constantes heurísticas del paso 0). Cada uno se ha ejecutado de verdad con python3 -I en una carpeta vacía, y los SHA-256 de la sección 13 salen de esas ejecuciones. Las fórmulas van en texto plano.

Este documento no demuestra que la máquina no pare. Lo que hace es describir con exactitud el conjunto de números desde los que pararía.

---

## 0. Resumen

La máquina para si y solo si la órbita de Q = 5 bajo una aplicación f (sección 1) llega a una potencia de 2. Como f siempre crece, el conjunto de parada es la unión de los árboles inversos de las potencias 2^K, y cada uno de esos árboles es finito. Lo que hemos hecho es describir esos árboles con exactitud.

Las preimágenes de 2^K son dos familias explícitas, que llamamos puertas, una para K par y otra para K ≡ 3 (mod 4). Para K ≡ 1 (mod 4) no hay ninguna (Teorema 1, [D]). Las preimágenes de las puertas forman 7 familias con congruencias exactas (Teorema 2, [D]) y las de 3·2^K forman 4 (Teorema 3, [D]).

El Teorema 4 [D] es el que permite seguir bajando. Toda familia de la forma (a·2^K + b)/c tiene un número finito de familias hijas de la misma forma, y cada hija vive en una clase de congruencia de K. Con eso se construye un generador exacto del árbol nivel a nivel, y la densidad de cada nivel sale como una suma de 1/M (Teorema 5 y sección 9).

Hemos calculado las densidades exactas de los niveles 1 a 10 [E]. En el nivel 10 hay 579 310 familias. La razón entre un nivel y el anterior se queda en torno a 0,765, y cada valoración v aporta casi exactamente 1/(2^(v+1)+1) de la densidad del nivel anterior. Todo está contrastado nodo a nodo con fuerza bruta pura, sin usar ningún lema, para K entre 200 y 400 en los niveles 1 a 10 y para 736 valores de K entre 401 y 6000 en los niveles 1 a 8 [E].

Mi lectura [H] es que cada árbol tiene de media unos 5 nodos, frente a los 2^K números que hay por debajo de 2^K, mientras la órbita de 5 ya tiene decenas de miles de cifras. Eso da una idea de lo improbable que sería que parase, pero no es una demostración.

---

## 1. La máquina y el problema (trabajo previo, no nuestro)

La máquina 1RB1LA_0LC0RC_1LE1RD_1RE1RC_1LF0LA_---1LE es un críptido de BB(6) parecido a Space Needle, descubierto por sheep el 7 de abril de 2026. Daniel Yuan obtuvo sus reglas de configuración A(m, n) = 1^m E> 1^n y las redujo a una sola variable con inicio en A(5); hipparcos las reescribió como f(b) = b + k + a con b = (2a + 1)·2^k. La equivalencia completa entre la máquina y la órbita está formalizada en Lean sin `sorry` (teorema `tm_halts_iff_exists`, repositorio rwst/bbchallenge).

En nuestra notación, para Q ≥ 2 escribimos Q = o·2^v con v = v2(Q) y o impar:

```text
f(Q) = Q + v + (o - 1)/2    si o >= 5
f(Q) = Q + v + 3            si o = 3
PARA                        si o = 1   (Q es potencia de 2)
```

La máquina para si y solo si la órbita 5, f(5), f(f(5)), ... llega a una potencia de 2. Esta f coincide con la función `fA` del archivo Lean (allí a = (o - 1)/2).

En el paso 0 [E], el verificador r00 hizo 20 000 000 pasos de la máquina sin que parase. Las 44 transiciones observadas entre configuraciones 1^m E> 1^n cumplen las reglas de Yuan, salvo el transitorio inicial (2,0) -> (0,3). Las 24 configuraciones (n, 2) siguen exactamente Q -> f(Q) con Q = n + 3 desde Q = 5. Y 300 000 iteraciones de f desde 5 no paran nunca, no pasan ni una vez por o = 3 y terminan en un número de 36 285 cifras.

---

## 2. Qué estaba ya publicado y qué es nuevo

El 20 de diciembre de 2026 revisamos la página de esta máquina en la wiki de bbchallenge, cuya última edición es del 27 de abril de 2026, y la carpeta de la máquina en el repositorio Lean rwst/bbchallenge, con último commit del 20 de junio de 2026. No hemos podido leer los hilos de Discord del proyecto, así que puede haber discusión allí que no conocemos.

Ya estaban publicadas las reglas de Yuan, la reducción de hipparcos, la formalización en Lean de la equivalencia y una simulación de 10 millones de iteraciones sin tocar 2^k ni 3·2^k. También hay un análisis automático (Aristotle) que la propia wiki presenta como no verificado. Tiene dos lemas, uno dice que si v ≥ 2 y o ≥ 5 entonces f(Q) nunca es potencia de 2, y el otro que 3·2^a + a + 3 nunca es potencia de 2. Señala además dos familias "peligrosas". La primera es nuestra puerta de tipo I, (2^(K+1) + 1)/3 con K par ≥ 4. La segunda solo la describe como "v = 1 con cierta parte impar", sin fórmula. Usa la misma idea sobre las potencias de 2 módulo 2^(a+1) + 1 que nuestro Lema 3.3.

El Teorema 1 estaba anticipado en parte por ese análisis (la puerta de tipo I, el caso v ≥ 2 y la rama o = 3). Lo nuevo en él es la puerta de tipo II, 2·(2^(K+1) - 1)/5 con K ≡ 3 (mod 4) y K ≥ 7, que para K ≡ 1 (mod 4) no haya ninguna preimagen, y una demostración completa y verificada. Los Teoremas 2, 3, 4 y 5, el generador exacto, las densidades de los niveles 1 a 10 y la ley por valoración 1/(2^(v+1)+1) no aparecen ni en la wiki ni en el repositorio Lean.

---

## 3. Notación y hechos básicos [D]

Para v ≥ 0 escribimos d = d_v = 2^(v+1) + 1 (impar, d ≥ 3).

Lema 3.1 (monotonía y finitud). Si Q no es potencia de 2, entonces f(Q) ≥ Q + 2. En consecuencia la órbita de 5 es estrictamente creciente, nunca entra en un ciclo, y la máquina para si y solo si la órbita toca alguna potencia de 2. El árbol inverso de 2^K (conjunto de Q con f^n(Q) = 2^K para algún n ≥ 0) está contenido en [2, 2^K], luego es finito; los árboles de potencias distintas son disjuntos, porque f es una aplicación y una potencia de 2 no tiene imagen.

Demostración. Si o ≥ 5, f(Q) - Q = v + (o - 1)/2 ≥ 2; si o = 3, f(Q) - Q = v + 3 ≥ 3. Lo demás es inmediato.

Lema 3.2 (fórmula de preimágenes). Sea T ≥ 2. Un entero Q = o·2^v con o ≥ 5 impar cumple f(Q) = T si y solo si

```text
o = (2T + 1 - 2v) / d_v   es entero y o >= 5.
```

La imparidad de o es automática (numerador y denominador impares) y, si o ≥ 5, Q = o·2^v tiene exactamente v2(Q) = v. Un entero Q = 3·2^v cumple f(Q) = T si y solo si 3·2^v + v + 3 = T. Preimágenes con distinto v son distintas.

Demostración. f(o·2^v) = T equivale a o·(2^(v+1) + 1) = 2T + 1 - 2v.

Lema 3.3 (potencias de 2 módulo d_v). 2^(v+1) ≡ -1 (mod d_v), el orden de 2 módulo d_v es exactamente 2(v + 1), y

```text
<2> mod d_v = { 2^j : 0 <= j <= v }  U  { d_v - 2^j : 0 <= j <= v }.
```

En particular, si K = q·(v + 1) + j con 0 ≤ j ≤ v, entonces 2^K ≡ s·2^j (mod d_v) con s = (-1)^q.

Demostración. De 2^(v+1) = d - 1 sale 2^(2(v+1)) ≡ 1. Para 1 ≤ k ≤ v, 2 ≤ 2^k < d, así que 2^k ≢ 1; 2^(v+1) ≡ -1 ≢ 1; y para k = v + 1 + j con 1 ≤ j ≤ v, 2^k ≡ -2^j, que sería 1 solo si d dividiera a 2^j + 1, imposible porque 3 ≤ 2^j + 1 < d.

---

## 4. Teorema 1: Lema de las puertas [D] (paso 1)

Teorema 1. Para K ≥ 0, las preimágenes de 2^K son exactamente:

```text
K par, K >= 4:             una sola,  D_K = (2^(K+1) + 1)/3        (v = 0, tipo I)
K ≡ 3 (mod 4), K >= 7:     una sola,  D_K = 2·(2^(K+1) - 1)/5      (v = 1, tipo II)
K ≡ 1 (mod 4), o K <= 3:   ninguna
```

Demostración. Rama o = 3: hay que resolver 3·2^v + v + 3 = 2^K. Para v ≤ 2 los valores 6, 10, 17 no son potencias de 2. Para v ≥ 3, como 2^K > 2^v, 2^v divide a 2^K y por tanto a v + 3, lo que exige 2^v ≤ v + 3, falso para v ≥ 3. No hay preimágenes en esta rama.

Rama o ≥ 5: por el Lema 3.2 se necesita d | 2^(K+1) + 1 - 2v. Con K + 1 = q(v + 1) + j y el Lema 3.3, d divide a S = s·2^j + 1 - 2v. Para todo v ≥ 0 y 0 ≤ j ≤ v se tiene |S| < d: por arriba S ≤ 2^v + 1 < d, y por abajo -S ≤ 2^v + 2v - 1 < 2^v + 2^v + 1 = d porque 2v < 2^v + 1. Así S = 0, es decir s·2^j = 2v - 1. El lado derecho es impar, luego j = 0 y s = 2v - 1, que solo puede valer -1 o +1.

Si s = -1, entonces v = 0 y K + 1 = q es impar, es decir, K es par. Queda o = (2^(K+1) + 1)/3, y o ≥ 5 equivale a K ≥ 3, luego K es par y K ≥ 4.

Si s = +1, entonces v = 1 y K + 1 = 2q con q par, es decir, K ≡ 3 (mod 4). Queda o = (2^(K+1) - 1)/5, y o ≥ 5 equivale a K ≥ 4, luego K ≥ 7.

Las dos clases son disjuntas, así que cada 2^K tiene a lo sumo una preimagen; la comprobación directa da f(D_K) = 2^K en ambos casos.

[E] Lo comprueban el verificador del paso 1, para K de 0 a 500, y el verificador base r01, contra fuerza bruta para K de 1 a 2000.

---

## 5. Teorema 2: segundo nivel del árbol [D] (paso 2)

Teorema 2. Las preimágenes de una puerta D_K son exactamente los Q = o·2^v con o = (2·D_K + 1 - 2v)/d_v en estos 7 casos (y ninguna tiene o = 3):

```text
Tipo I (K par, K >= 4):
  v = 0   si y solo si  K ≡ 0  (mod 6),  K >= 6
  v = 1   si y solo si  K ≡ 2  (mod 4),  K >= 6
  v = 2   si y solo si  K ≡ 14 (mod 18)
  v = 3   si y solo si  K ≡ 4  (mod 8),  K >= 12
Tipo II (K ≡ 3 mod 4, K >= 7):
  v = 1   si y solo si  K ≡ 11 (mod 20)
  v = 2   si y solo si  K ≡ 3  (mod 12), K >= 15
  v = 5   si y solo si  K ≡ 7  (mod 60), K >= 67
```

Demostración. Rama o = 3. Tipo I: 3·2^v + v + 3 = D_K equivale a 9·2^v + 3v + 8 = 2^(K+1); 2^v divide a 3v + 8, lo que obliga a v ≤ 4, y los valores 17, 29, 50, 89, 164 no son potencias de 2. Tipo II: equivale a 15·2^v + 5v + 17 = 2^(K+2); obliga a v ≤ 5, y la única potencia de 2 es 32 (v = 0, K = 3), excluida por K ≥ 7.

Rama o ≥ 5, tipo I. Sustituyendo D_K, la condición es 3d | 2^(K+2) + 5 - 6v, es decir, 2^(K+2) ≡ 6v - 5 (mod 3d). Para v ≥ 5, reduciendo módulo d como en el Teorema 1, d divide a S_1 = s·2^j + 5 - 6v con |S_1| < d (se usa 6v - 6 < 2^v para v ≥ 5), luego S_1 = 0 y s = 6v - 5 ≥ 25, imposible. Para v = 0..4 la condición es una congruencia concreta:

```text
v = 0:  2^(K+2) ≡ 4  (mod 9)    orden 6   ->  K ≡ 0 (mod 6);   o >= 5 da K >= 6
v = 1:  2^(K+2) ≡ 1  (mod 15)   (mod 3 automático por K par; orden 4 mod 5)  ->  K ≡ 2 (mod 4);  K >= 6
v = 2:  2^(K+2) ≡ 7  (mod 27)   orden 18  ->  K ≡ 14 (mod 18)
v = 3:  2^(K+2) ≡ 13 (mod 51)   (orden 8 mod 17)  ->  K ≡ 4 (mod 8);  K = 4 da o = 1, luego K >= 12
v = 4:  basta módulo d = 33: 2^(K+2) ≡ 19, y 19 no está en <2> mod 33 = {±1, ±2, ±4, ±8, ±16}  ->  ninguna
```

Rama o ≥ 5, tipo II. La condición es 5d | 2^(K+3) + 1 - 10v, es decir, 2^(K+3) ≡ 10v - 1 (mod 5d). Para v = 0 y para v ≥ 6 se tiene |S_2| < d con S_2 = s·2^j + 1 - 10v (se usa 10v - 2 < 2^v), luego S_2 = 0, es decir, s·2^j = 10v - 1, que es impar, así que j = 0. Para v ≥ 6 es imposible porque 10v - 1 ≥ 59. Para v = 0 obliga a s = -1, es decir, a que K + 3 sea impar: K sería par, contra K ≡ 3 (mod 4). Para v = 1..5:

```text
v = 1:  2^(K+3) ≡ 9  (mod 25)    orden 20, 2^14 ≡ 9   ->  K ≡ 11 (mod 20)
v = 2:  2^(K+3) ≡ 19 (mod 45)    mod 9: K+3 ≡ 0 (mod 6); mod 5: K+3 ≡ 2 (mod 4)  ->  K ≡ 3 (mod 12); K = 3 excluido, K >= 15
v = 3:  basta módulo d = 17: 2^(K+3) ≡ 29 ≡ 12, y 12 no está en <2> mod 17  ->  ninguna
v = 4:  33 | 2^(K+3) - 39        3 divide a 33 y a 39 pero no a 2^(K+3)  ->  ninguna
v = 5:  2^(K+3) ≡ 49 (mod 325)   mod 25: K ≡ 7 (mod 20); mod 13: K ≡ 7 (mod 12)  ->  K ≡ 7 (mod 60); o >= 5 da K >= 8, luego K >= 67
```

En todos los casos la condición o ≥ 5 se ha comprobado como una desigualdad explícita en 2^K.

[E] Lo comprueba el verificador del paso 2, contra fuerza bruta.

---

## 6. Teorema 3: preimágenes de 3·2^K [D] (paso 3)

Este teorema dice por dónde se entra en la rama especial o = 3, la que la wiki deja abierta cuando pregunta si se toca 3·2^k.

Teorema 3. Para K ≥ 0, las preimágenes de 3·2^K son exactamente:

```text
v = 1:   Q = 2·(3·2^(K+1) - 1)/5     si y solo si  K ≡ 0 (mod 4), K >= 4
v = 2:   Q = 4·(2^(K+1) - 1)/3       si y solo si  K impar, K >= 3
v = 3:   Q = 8·(3·2^(K+1) - 5)/17    si y solo si  K ≡ 5 (mod 8)
o = 3:   Q = 3                       si y solo si  K = 1
ninguna                              si y solo si  K ≡ 2 (mod 4) o K = 0
```

Para K ≡ 5 (mod 8) hay exactamente dos preimágenes (v = 2 y v = 3); en los demás casos con preimagen, una.

Demostración. Rama o = 3: 3·2^v + v + 3 = 3·2^K. Si K ≤ v el lado izquierdo es mayor; si K > v, 3·2^v·(2^(K-v) - 1) = v + 3 ≥ 3·2^v obliga a v = 0 y K = 1.

Rama o ≥ 5: o = (3·2^(K+1) + 1 - 2v)/d. Con K + 1 = q(v + 1) + j, d divide a S = 3s·2^j + 1 - 2v, y |S| ≤ 3·2^v + 2v + 1 < 2d (porque 2v - 1 < 2^v). Luego S solo puede valer 0, d o -d.

Si S = 0, entonces 3s·2^j = 2v - 1 es impar, así que j = 0, s = +1 y v = 2, y como q es par, K ≡ 5 (mod 6).

Si S = d, entonces 3s·2^j = 2^(v+1) + 2v > 0, así que s = +1 y j ≥ 1. Con j ≤ v - 1 el lado izquierdo se queda corto, luego j = v y 2^v = 2v, es decir, v = 1 o v = 2. Sale v = 1 con K ≡ 0 (mod 4) y v = 2 con K ≡ 1 (mod 6).

Si S = -d, entonces s = -1 y 3·2^j = 2^(v+1) - 2v + 2. Con j = v no hay solución, con j ≤ v - 2 tampoco (el lado derecho es mayor), y j = v - 1 da 2^(v-1) = 2v - 2, es decir, v = 2 o v = 3. Sale v = 2 con K ≡ 3 (mod 6) y v = 3 con K ≡ 5 (mod 8).

Para v = 2 las tres clases módulo 6 cubren todos los K impares. Las cotas o ≥ 5 dan K ≥ 4 (v = 1) y K ≥ 3 (v = 2); para v = 3 se cumple siempre (K = 5 da o = 11).

[E] Lo comprueba el verificador del paso 3, y Claude lo rehízo por su cuenta hasta K = 3000.

---

## 7. Teorema 4: lema general de cierre [D] (paso 4)

Teorema 4. Sea T(K) = (a·2^K + b)/c con a, b, c enteros, a ≠ 0, c > 0 impar, entero en la clase K ≡ r (mod M), K ≥ K0. Sean A = |a|, B = |2b + c| y

```text
V_1 = floor((B + A)/(2c))
V_2 = mayor v >= 0 con  2^v <= A·(A + B + 2c·v)
V   = max(V_1, V_2)
```

Entonces:

(i) para todo K ≥ 0 del dominio, toda preimagen de T(K) en la rama o ≥ 5 tiene v ≤ V;
(ii) para cada v ≤ V, los K con preimagen de valoración v forman, a partir de cierto umbral, una unión finita de clases módulo mcm(M, ord_(c·d)(2));
(iii) toda preimagen en la rama o ≥ 5 tiene otra vez la misma forma:

```text
Q = (a'·2^K + b')/c',   a' = 2^(v+1)·a,   b' = 2^v·(2b + c - 2cv),   c' = c·d
```

(iv) la rama o = 3 solo aporta un número finito de K.

Demostración. (iii): de o·d = 2T + 1 - 2v y c·T = a·2^K + b sale c·o·d = 2a·2^K + 2b + c - 2cv; se despeja Q = o·2^v.

(i): con K = q(v + 1) + j, d divide a S = 2a·s·2^j + 2b + c - 2cv. S es impar, luego S = m·d con m ≠ 0. Supongamos v > V. De v > V_2 sale |m| ≤ A. Reescribiendo S = m·d se obtiene L = R con L = 2^(j+1)·a·s - m·2^(v+1) y R = m - (2b + c) + 2cv. Si L = 0, entonces 2cv ≤ B + A, contra v > V_1. Si L ≠ 0, se prueba A·|L| ≥ 2^v (separando 2^(v-j) ≤ 2A y 2^(v-j) > 2A), mientras que |R| ≤ A + B + 2cv, lo que contradice v > V_2.

(ii): la condición es la congruencia 2a·2^K ≡ 2cv - 2b - c (mod c·d), periódica en K con periodo ord_(c·d)(2); la imparidad de o es automática, y o ≥ 5 es una desigualdad en 2^K que se cumple a partir de un umbral si a > 0 (y nunca a partir de cierto K si a < 0).

(iv): la ecuación a·2^K - 3c·2^v = cv + 3c - b se resuelve con una cota de 2-divisibilidad que acota v, y cada v da a lo sumo un K.

El término V_1 hace falta. Para T(K) = 2^K + 1000, el valor v = 1000 da preimágenes para infinitos K (K ≡ 1000 (mod 2002), K ≥ 3002), aunque V_2 sea pequeño. Claude lo comprobó.

[E] Lo comprueba el verificador del paso 4. Claude comprobó además la cota de v en el nivel 3, con 90 preimágenes y ninguna violación.

---

## 8. Teorema 5: estructura exacta del árbol y densidades [D] (paso 5)

Partimos del nivel 0, T_0(K) = 2^K = (1·2^K + 0)/1, y aplicamos el Teorema 4 una y otra vez. Una familia del nivel n es una cuádrupla (a, b, c; K ≡ r (mod M), K ≥ K0).

Teorema 5. Para todo n ≥ 0:

(1) En toda familia a es una potencia de 2 y c es impar, luego mcd(2a, c·d) = 1.
(2) Cada par (familia madre, v) produce a lo sumo una familia hija, con módulo M' = mcm(M, ord_(c·d)(2)).
(3) Para cada K, familias distintas del mismo nivel activas en K dan nodos distintos. Así, el número de nodos del nivel n del árbol de 2^K en la rama o ≥ 5 es exactamente el número de familias del nivel n activas en K.
(4) La densidad del nivel n, es decir, el número medio de nodos del nivel n por cada 2^K (límite de la media en K), vale exactamente

```text
dens(n) = suma sobre las familias F del nivel n de 1/M_F
```

más la contribución de la rama o = 3, que el Teorema 4 (iv) hace finita para cada familia y que el cálculo muestra nula en los niveles 1 a 10.

Demostración. 1: a' = 2^(v+1)·a y c' = c·d con d impar. 2: como 2a es invertible módulo c·d, la condición es 2^K ≡ t (mod c·d) para un t fijo; si K y K' la cumplen, 2^(K-K') ≡ 1, luego K ≡ K' (mod ord_(c·d)(2)): las soluciones son vacías o una sola clase, y al cortarla con K ≡ r (mod M) queda vacía o una sola clase módulo M'. 3: hijas de madres distintas son preimágenes de valores distintos (f es una aplicación); hijas de la misma madre con v distinto tienen v2(Q) distinto. 4: cada familia está activa exactamente en su clase módulo M_F a partir de su umbral, y la densidad es lineal.

Valores de control exactos: dens(1) = 3/4 y dens(2) = 269/360, que coinciden con lo que se lee directamente de los Teoremas 1 y 2.

---

## 9. El algoritmo exacto del paso 6 [D]

El generador del paso 6 es el del paso 5 con tres mejoras que permiten llegar al nivel 10 sin perder exactitud.

La primera es un filtro módulo d. Por el Lema 3.3, la congruencia 2a·2^K ≡ val (mod d) tiene solución si y solo si val mod d es de la forma 2^j o d - 2^j. Así se descartan casi todos los v en O(v) operaciones y K queda fijado módulo 2(v + 1) antes de factorizar.

La segunda es el logaritmo discreto módulo p^e por el método de Hensel. Todo primo p que divide a algún c divide a algún d_v, así que ord_p(2) divide a 2(v + 1) y la tabla módulo p es corta. Para pasar de p^k a p^(k+1) se escribe 2^(L_k) = 1 + u·p^k y target - 2^x = w·p^k (mod p^(k+1)). Si p divide a u, el orden no cambia y hay solución si y solo si p divide a w. Si no lo divide, el orden se multiplica por p, hay un único t módulo p con 2^x·u·t ≡ w (mod p), y x' = x + t·L_k.

La tercera es una cota más fina para la rama o = 3 cuando a = 2^k. La ecuación es 2^(K+k) - 3c·2^v = cv + 3c - b. El caso cv + 3c - b = 0 no puede darse, porque 3 divide a 3c·2^v y no a una potencia de 2. En los demás casos 2^v ≤ cv + max(1, |3c - b|), así que quedan pocos v y se recorren todos.

Claude revisó las tres justificaciones.

## 10. Resultados de cálculo [E]

### 10.1 Familias y densidades exactas por nivel

```text
n  | familias | dens(n) (truncada) | dens(n)/dens(n-1) | suma niveles 0..n
---+----------+--------------------+-------------------+------------------
 1 |        2 | 0.750000000000     |       -           | 1.7500000000
 2 |        7 | 0.747222222222     | 0.99629629        | 2.4972222222
 3 |       23 | 0.583491185648     | 0.78088039        | 3.0807134078
 4 |       90 | 0.473978568219     | 0.81231487        | 3.5546919760
 5 |      346 | 0.370724194214     | 0.78215391        | 3.9254161703
 6 |     1421 | 0.292021697708     | 0.78770606        | 4.2174378680
 7 |     6017 | 0.220866362241     | 0.75633545        | 4.4383042302
 8 |    26563 | 0.170375893125     | 0.77139810        | 4.6086801233
 9 |   121678 | 0.130528545487     | 0.76612097        | 4.7392086688
10 |   579310 | 0.099902336612     | 0.76536773        | 4.8391110054
```

Fracciones exactas de los primeros niveles:

```text
dens(1) = 3/4
dens(2) = 269/360
dens(3) = 7311553/12530700
dens(4) = 13969149647113/29472112419750
dens(5) = 84289207636036787380069/227363654574941034150000
```

Los niveles 1 a 4 los reproduce de forma exacta un generador independiente de Claude, sin logaritmo discreto ni restos chinos (con las mismas cantidades de familias, módulo máximo y umbral máximo).

### 10.2 Rama o = 3

En las 156 148 familias madre de los niveles 0 a 9, la rama o = 3 aporta exactamente 0 nodos en los niveles 1 a 10, para todo K ≥ 1.

### 10.3 Contraste con fuerza bruta pura

En el paso 6, Gemini comparó las familias con las preimágenes calculadas sin ningún lema para K entre 200 y 400, en los niveles 1 a 10. Coinciden K a K, en número y en el conjunto exacto de enteros.

Después Claude hizo una prueba fuera de esa ventana, con 736 valores de K entre 401 y 6000 en los niveles 1 a 8. De esos valores, 681 son K donde una familia de nivel 3 o más se activa por primera vez, que es donde se notaría un umbral mal calculado. Se comprobaron 722, 1076, 1340, 1522, 1509, 1407, 1176 y 939 nodos por nivel y no hubo ni un desajuste.

### 10.4 Ley por valoración (Claude)

Al repartir la densidad de cada nivel según la valoración v de la transición madre -> hija, cada v aporta casi exactamente 1/(2^(v+1)+1) de la densidad del nivel anterior. Valores del nivel 10:

```text
v | aporte / dens(9) | 1/(2^(v+1)+1)
--+------------------+--------------
0 | 0.33327          | 0.33333
1 | 0.20037          | 0.20000
2 | 0.11112          | 0.11111
3 | 0.05998          | 0.05882
4 | 0.02989          | 0.03030
5 | 0.01589          | 0.01538
6 | 0.00756          | 0.00775
7 | 0.00333          | 0.00389
>=8| 0.00392          | 0.00390
```

Los niveles 8 y 9 dan lo mismo con algo más de ruido en los v grandes (salida completa en el anexo B). Sumando sobre v:

```text
lambda = suma_{v>=0} 1/(2^(v+1)+1) = 0.76449978...
```

que es el valor al que tiende la razón dens(n)/dens(n-1).

### 10.5 Árbol completo por fuerza bruta (Claude)

Para K en [200, 600], el árbol completo de 2^K, contado sin ningún lema, tiene de media 2158/401 ≈ 5,38 nodos (raíz incluida). El mayor tiene 128 nodos y profundidad 33 (K = 324). Las medias por nivel en esa ventana siguen la tabla 10.1. La parte de los niveles ≥ 11 (0,53 de media) está inflada por ese único árbol grande: sin él, la media completa baja a 5,07.

---

## 11. Lectura heurística [H]

Por qué sale 1/(2^(v+1)+1). En los niveles profundos el valor que buscamos se comporta como si estuviera repartido al azar módulo d_v. Si fuera así, la congruencia del Lema 3.2 tendría solución con probabilidad 2(v + 1)/d_v, que es el tamaño de <2> mod d_v (Lema 3.3), y cuando la tiene ocupa una clase de K de cada 2(v + 1). La probabilidad de tener un antecesor con exponente v sería entonces 1/d_v. La tabla 10.4 encaja con esa predicción, pero la equidistribución no está demostrada.

Tamaño medio de un árbol. Los niveles 0 a 10 suman 4,839 nodos. Si a partir del nivel 10 la densidad sigue bajando con razón λ ≈ 0,7645, la cola añade dens(10)·λ/(1 - λ) ≈ 0,324, y en total salen unos 5,16 nodos por cada potencia de 2. La media medida en [200, 600] es 5,38, o 5,07 sin el árbol grande, y cuadra con esa cifra. Este paso al límite no está justificado, es una estimación.

Qué significa para la máquina. Hay unos 5 números de parada por cada potencia de 2, frente a los 2^K números que hay por debajo de 2^K. La órbita de 5 crece de forma regular, en torno a un factor 1,32 por paso según la heurística del paso 0, y ya tiene decenas de miles de cifras. Con números de ese tamaño, la probabilidad heurística de caer alguna vez en un árbol es despreciable.

Pero esto no demuestra que no pare. Una órbita concreta no es aleatoria, y ahí está justo el problema abierto, de una dificultad parecida a la de Collatz.

---

## 12. Lo que no está demostrado y qué se podría hacer después

Sigue abierto que la máquina no pare [H]. Tampoco está demostrada la ley 1/(2^(v+1)+1) como teorema [H], porque haría falta probar que el valor objetivo se reparte de forma uniforme módulo d_v en las familias profundas. Ni la convergencia de la suma de densidades de todos los niveles [H], que equivale a que la razón entre niveles se mantenga por debajo de 1.

Queda una idea por comprobar [C]. Este críptido parece el caso c = 1 de una familia de aplicaciones f_c en la que Space Needle sería c = 3, pero antes de extender nada hay que comprobar esa identificación con la máquina Space Needle.

Los Teoremas 1 a 5, la tabla de densidades y la ley por valoración se podrían aportar a la wiki de bbchallenge, con un enlace a los verificadores.

---

## 13. Verificadores y hashes [E]

Cada verificador se extrae del anexo A tal cual, con un salto de línea final, y se ejecuta con `python3 -I` en una carpeta nueva y vacía. Los dos scripts de Claude que reutilizan el generador del paso 6 necesitan `verificar_paso6_r06.py` en la misma carpeta (o su ruta como argumento). `generador_claude_r05.py` escribe un archivo auxiliar `fams.pkl` en su carpeta.

| # | archivo | autor | qué comprueba | tiempo |
|---|---|---|---|---|
| 1 | `verificar_criptido_r00.py` | Claude | Paso 0: máquina, reglas de Yuan, reducción a f, órbita de 5, cuenca hasta 2000 | 12.2 s |
| 2 | `verificar_criptido_r01_base.py` | Claude | Monotonía, fórmula de preimágenes contra fuerza bruta, puertas para K <= 2000, árboles para K <= 60 | 3.1 s |
| 3 | `verificar_lema_puertas_r01.py` | Gemini | Teorema 1 (puertas) | < 1 s |
| 4 | `verificar_paso2_r02.py` | Gemini | Teorema 2 (segundo nivel) | < 1 s |
| 5 | `verificar_paso3_r03.py` | Gemini | Teorema 3 (preimágenes de 3·2^K) | < 1 s |
| 6 | `verificar_paso4_r04.py` | Gemini | Teorema 4 (lema general de cierre) | < 1 s |
| 7 | `verificar_paso5_r05.py` | Gemini | Teorema 5: generador exacto, niveles 1 a 4 | < 1 s |
| 8 | `generador_claude_r05.py` | Claude | Generador independiente sin logaritmo discreto, niveles 1 a 4 | < 1 s |
| 9 | `verificar_paso6_r06.py` | Gemini | Generador exacto, niveles 1 a 10; rama o = 3; fuerza bruta en [200, 400] | 13.6 s |
| 10 | `desglose_v_claude.py` | Claude | Ley por valoración en los niveles 8 a 10 | 12.9 s |
| 11 | `prueba_extra_claude.py` | Claude | Fuerza bruta pura en 736 valores de K entre 401 y 6000, niveles 1 a 8 | 147.3 s |
| 12 | `arbol_completo_claude.py` | Claude | Árbol completo por fuerza bruta, K en [200, 600] | < 1 s |

SHA-256 (archivos con salto de línea final):

```text
 1  verificar_criptido_r00.py
    código:  7a3be051290bd10c487ef697a300178cb79e49d5f5f8f3ace841bc7282afb963
    salida:  307040a3b093ae47c2407ce6a9993ab92e6688f94bf52bb8395df077b698f142
 2  verificar_criptido_r01_base.py
    código:  7c8d3fbbfcee4478b3e02b1c5ed2c60883e11abaa692b5964263db121db60fb1
    salida:  b374c855a5bee0331a2bde8f5bb7d404c7091a1c5cf86aa420c657c302aa7453
 3  verificar_lema_puertas_r01.py
    código:  79694b26aee0e7088bf3aedf5b487c59c6ca8ce0407546936b545eb0b2a31683
    salida:  e963cf76738a17908c9485a8f94f51fdad963793698b737e32af3060a999c572
 4  verificar_paso2_r02.py
    código:  a418acf14157f469d9dc08bb9413a225eb8aba1e79e54f15c7f1c85da73c08a5
    salida:  18e79a89915c4aa15767f21682ddf30927024d7d29fb572584853e447669bc14
 5  verificar_paso3_r03.py
    código:  87eb6cd585c66c7f2c2f4a7caabe41cd42eaa948d1353ed04b04895fd2acd58e
    salida:  863bc634797eeb823a22ab752aee88a9f2c2774301339772745fd8cc8a815587
 6  verificar_paso4_r04.py
    código:  7c263156486869311c2de2ede304f72ccf5a2e43621feb67a8a96e49c691855a
    salida:  03b1bca262acf1db624e84adf3e67ad673004a9afcf3e692cf3ed66517b67358
 7  verificar_paso5_r05.py
    código:  744884886a2c9b31481f5d0c457cbf8c3425e89a8ce6a0c7709b4f5becfca4d5
    salida:  abc19a7219e08a8ca77feef223f62d0653ffe84241795046942cfb050294a626
 8  generador_claude_r05.py
    código:  09121b9d7c500122e92d7a3fa5b452c184cb4596bb3d95b00f714503f949a580
    salida:  ffc4095b523f9158fbfa7ed9a5332d37802849afb130e37ea53288d808d13093
 9  verificar_paso6_r06.py
    código:  b8dbf604681bdcfc1dabb49f12c6f75dcaa4d9ab0ecce1ba92874631ff55e9ad
    salida:  5ba1b65859ab92dd79047c3cdc45c2d818aa3de21309f524d5ffcb5452c2a97f
10  desglose_v_claude.py
    código:  9fe9099548e7d9b84d1e3a0a61f8baee3b4f9e8134d11aba831945dad45b4f55
    salida:  3198e9b3d3692e52ad3449cd0c02a328dbef8f81be11e0e5bcc5797a923da84a
11  prueba_extra_claude.py
    código:  a4c89dc124eb0f3459c9d13e4367b9bc1824548b0fd0580081777a5a5f318281
    salida:  6a273de2219d08d6ba6b00ea712f03ceb67627649f8a026fc4fa39fe8ca69321
12  arbol_completo_claude.py
    código:  bf738ddb9d2e485aebe9fed3e793a4d6d7ae4b52d3a0d7dcc5176374aff2f4a4
    salida:  da3ac5dde8b9102eb663668eab7b5e3a8aac5eff85fb33e8ade85225ee86eed4
```

---

## 14. Fuentes

La página de esta máquina en la wiki de bbchallenge, consultada el 20/12/2026 (última edición el 27/04/2026): https://wiki.bbchallenge.org/wiki/1RB1LA_0LC0RC_1LE1RD_1RE1RC_1LF0LA_---1LE

El repositorio Lean rwst/bbchallenge, carpeta de la máquina, archivo machine.lean (último commit el 20/06/2026): https://github.com/rwst/bbchallenge

Las entregas de la propia línea, que son el arranque r00 y la base r01 (Claude), los pasos 1 a 6 (Gemini), y las auditorías y pruebas independientes (Claude).

---

## Anexo A. Código de los verificadores

### A.1 `verificar_criptido_r00.py` (Claude)

```python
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
```

### A.2 `verificar_criptido_r01_base.py` (Claude)

```python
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
```

### A.3 `verificar_lema_puertas_r01.py` (Gemini)

```python
#!/usr/bin/env python3
"""CRIPTIDO-S26 r01 (Gemini): verificador del Lema de las puertas para K = 0..500.
Biblioteca estandar, solo enteros. Ejecutar: python3 -I verificar_lema_puertas_r01.py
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

def preimagenes_exactas(T):
    """Devuelve todas las Q >= 2 con f(Q) = T usando las ecuaciones exactas de ambas ramas."""
    res = set()
    v = 0
    while (1 << v) <= T:
        # Rama o >= 5 impar: o*(2^(v+1) + 1) = 2T + 1 - 2v
        num = 2 * T + 1 - 2 * v
        den = (1 << (v + 1)) + 1
        if num > 0 and num % den == 0:
            o = num // den
            if o >= 5 and (o & 1) == 1:
                res.add(o << v)
        # Rama o = 3: 3*2^v + v + 3 = T
        if 3 * (1 << v) + v + 3 == T:
            res.add(3 << v)
        v += 1
    return sorted(res)

def puerta_lema(K):
    if K >= 4 and K % 2 == 0:
        return [((1 << (K + 1)) + 1) // 3]
    if K >= 7 and K % 4 == 3:
        return [2 * (((1 << (K + 1)) - 1) // 5)]
    return []

print("CRIPTIDO-S26 r01 — Verificacion del Lema de las puertas (Gemini)")
print("=" * 68)

# [1] Validacion por fuerza bruta de monotonia y preimagenes_exactas para Q, T < 2^16
LIM = 1 << 16
inv_bruta = {}
for Q in range(2, LIM):
    y = f(Q)
    if y is not None:
        assert y > Q, f"Fallo de monotonia en Q={Q}"
        if y < LIM:
            inv_bruta.setdefault(y, []).append(Q)

for T in range(2, LIM):
    assert preimagenes_exactas(T) == sorted(inv_bruta.get(T, [])), f"Desajuste en T={T}"
print(f"[1] Monotonia y preimagenes_exactas == fuerza bruta para todo T < {LIM}: OK")

# [2] Comprobacion de la rama o = 3 para v = 0..500: nunca da una potencia de 2
for v in range(0, 501):
    val = 3 * (1 << v) + v + 3
    assert (val & (val - 1)) != 0, f"Contraejemplo en rama o=3 con v={v}"
print("[2] Rama o = 3: 3*2^v + v + 3 no es potencia de 2 para v = 0..500: OK")

# [3] Comprobacion de la cota |+-2^j + 1 - 2v| < 2^(v+1) + 1 para v = 0..500
for v in range(0, 501):
    d = (1 << (v + 1)) + 1
    # Extremos posibles: +2^v + 1 - 2v y -2^v + 1 - 2v
    assert abs((1 << v) + 1 - 2 * v) < d
    assert abs(-(1 << v) + 1 - 2 * v) < d
print("[3] Cota estricta |+-2^j + 1 - 2v| < 2^(v+1) + 1 para v = 0..500: OK")

# [4] Comprobacion del Lema de las puertas para K = 0..500
cuentas = {"par>=4": 0, "3mod4>=7": 0, "vacio": 0}
for K in range(0, 501):
    T = 1 << K
    esperadas = puerta_lema(K)
    reales = preimagenes_exactas(T)
    assert reales == esperadas, f"Desajuste en K={K}: reales={reales}, esperadas={esperadas}"
    if not esperadas:
        cuentas["vacio"] += 1
    else:
        Q = esperadas[0]
        v = v2(Q)
        o = Q >> v
        assert Q >= 2 and (o & 1) == 1 and o >= 5 and f(Q) == T, f"Fallo en K={K}, Q={Q}"
        if K % 2 == 0:
            assert v == 0
            cuentas["par>=4"] += 1
        else:
            assert K % 4 == 3 and v == 1
            cuentas["3mod4>=7"] += 1

print("[4] Lema de las puertas verificado para K = 0..500: OK")
print(f"    K par >= 4 (v=0): {cuentas['par>=4']} | K = 3 mod 4 >= 7 (v=1): {cuentas['3mod4>=7']} | sin puerta: {cuentas['vacio']}")

# [5] Inspeccion explicita de K pequenos (K = 0..10)
print("[5] Resumen explicito para K = 0..10:")
for K in range(0, 11):
    p = preimagenes_exactas(1 << K)
    if p:
        Q = p[0]
        v = v2(Q)
        o = Q >> v
        print(f"    K={K:2d} (2^K={1<<K:4d}): Q={Q:4d} (v={v}, o={o}, f(Q)={f(Q)})")
    else:
        print(f"    K={K:2d} (2^K={1<<K:4d}): ninguna")

print("=" * 68)
print("FIN verificacion r01")
```

### A.4 `verificar_paso2_r02.py` (Gemini)

```python
#!/usr/bin/env python3
"""CRIPTIDO-S26 r02 (Gemini): verificador de preimagenes de las puertas D_K para K <= 500.
Biblioteca estandar, solo enteros. Ejecutar: python3 -I verificar_paso2_r02.py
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

def preimagenes_exactas(T):
    """Todas las Q >= 2 con f(Q) = T usando las ecuaciones exactas de ambas ramas."""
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

def puerta(K):
    if K >= 4 and K % 2 == 0:
        return ((1 << (K + 1)) + 1) // 3
    if K >= 7 and K % 4 == 3:
        return 2 * (((1 << (K + 1)) - 1) // 5)
    return None

def preimagenes_teorema(K):
    """Preimagenes de D_K segun los 7 casos del teorema."""
    D = puerta(K)
    if D is None:
        return []
    vs = []
    if K % 2 == 0:
        if K >= 6 and K % 6 == 0:
            vs.append(0)
        if K >= 6 and K % 4 == 2:
            vs.append(1)
        if K % 18 == 14:
            vs.append(2)
        if K >= 12 and K % 8 == 4:
            vs.append(3)
    else:
        if K % 20 == 11:
            vs.append(1)
        if K >= 15 and K % 12 == 3:
            vs.append(2)
        if K >= 67 and K % 60 == 7:
            vs.append(5)
    res = []
    for v in vs:
        num = 2 * D + 1 - 2 * v
        den = (1 << (v + 1)) + 1
        assert num % den == 0
        o = num // den
        assert o >= 5 and (o & 1) == 1
        res.append(o << v)
    return sorted(res)

print("CRIPTIDO-S26 r02 — Verificacion de preimagenes de puertas D_K (Gemini)")
print("=" * 72)

# [1] Validacion por fuerza bruta de monotonia y preimagenes_exactas para T < 2^15
LIM = 1 << 15
inv_bruta = {}
for Q in range(2, LIM):
    y = f(Q)
    if y is not None:
        assert y > Q
        if y < LIM:
            inv_bruta.setdefault(y, []).append(Q)
for T in range(2, LIM):
    assert preimagenes_exactas(T) == sorted(inv_bruta.get(T, [])), T
print(f"[1] Monotonia y preimagenes_exactas == fuerza bruta para T < {LIM}: OK")

# [2] Rama o = 3: comprobacion de las desigualdades y no existencia de solucion
for v in range(0, 501):
    val1 = 9 * (1 << v) + 3 * v + 8
    assert (val1 & (val1 - 1)) != 0
    if v >= 5:
        assert (1 << v) > 3 * v + 8
    val2 = 15 * (1 << v) + 5 * v + 17
    if v == 0:
        assert val2 == 32
    else:
        assert (val2 & (val2 - 1)) != 0
    if v >= 6:
        assert (1 << v) > 5 * v + 17
print("[2] Rama o = 3: ninguna solucion para puertas D_K (v = 0..500): OK")

# [3] Cotas estrictas |S_1| < d (v >= 5) y |S_2| < d (v = 0 y v >= 6)
for v in range(5, 501):
    d = (1 << (v + 1)) + 1
    assert abs((1 << v) + 5 - 6 * v) < d
    assert abs(-(1 << v) + 5 - 6 * v) < d
for v in [0] + list(range(6, 501)):
    d = (1 << (v + 1)) + 1
    assert abs((1 << v) + 1 - 10 * v) < d
    assert abs(-(1 << v) + 1 - 10 * v) < d
print("[3] Cotas |S_1| < d (v=5..500) y |S_2| < d (v=0, 6..500): OK")

# [4] Verificacion del teorema para todas las puertas D_K con K <= 500
etiquetas = [
    ("par, v=0 (K=0 mod 6, K>=6)",       lambda K, v: K % 2 == 0 and v == 0),
    ("par, v=1 (K=2 mod 4, K>=6)",       lambda K, v: K % 2 == 0 and v == 1),
    ("par, v=2 (K=14 mod 18)",           lambda K, v: K % 2 == 0 and v == 2),
    ("par, v=3 (K=4 mod 8, K>=12)",      lambda K, v: K % 2 == 0 and v == 3),
    ("3mod4, v=1 (K=11 mod 20)",         lambda K, v: K % 4 == 3 and v == 1),
    ("3mod4, v=2 (K=3 mod 12, K>=15)",   lambda K, v: K % 4 == 3 and v == 2),
    ("3mod4, v=5 (K=7 mod 60, K>=67)",   lambda K, v: K % 4 == 3 and v == 5),
]
cuentas = {name: 0 for name, _ in etiquetas}
primero = {}
puertas_total = 0
max_deg = 0

for K in range(0, 501):
    D = puerta(K)
    if D is None:
        continue
    puertas_total += 1
    assert f(D) == (1 << K)
    reales = preimagenes_exactas(D)
    esperadas = preimagenes_teorema(K)
    assert reales == esperadas, f"Desajuste en K={K}: {reales} != {esperadas}"
    max_deg = max(max_deg, len(reales))
    for Q in reales:
        v = v2(Q)
        o = Q >> v
        assert Q >= 2 and o >= 5 and (o & 1) == 1 and f(Q) == D
        for name, pred in etiquetas:
            if pred(K, v):
                cuentas[name] += 1
                if name not in primero:
                    primero[name] = (K, v, o)

print(f"[4] Teorema verificado en las {puertas_total} puertas D_K con K <= 500 (grado max = {max_deg}): OK")
for name, _ in etiquetas:
    K0, v0, o0 = primero[name]
    print(f"    {name:32s}: {cuentas[name]:3d} casos | primero: K={K0:2d}, v={v0}, o={o0}")

# [5] Comprobacion explicita de los dos casos frontera excluidos por o < 5
D4 = puerta(4)
assert (2 * D4 + 1 - 2 * 3) == 1 * ((1 << 4) + 1)
D7 = puerta(7)
assert (2 * D7 + 1 - 2 * 5) == 3 * ((1 << 6) + 1)
assert preimagenes_exactas(D4) == [] and preimagenes_exactas(D7) == []
print("[5] Fronteras excluidas: K=4,v=3 -> o=1 (sin preimagen); K=7,v=5 -> o=3 (f(96)=104!=102): OK")
print("=" * 72)
print("FIN verificacion r02")
```

### A.5 `verificar_paso3_r03.py` (Gemini)

```python
#!/usr/bin/env python3
"""CRIPTIDO-S26 r03 (Gemini): verificador de preimagenes de T = 3*2^K para K = 0..500.
Biblioteca estandar, solo enteros. Ejecutar: python3 -I verificar_paso3_r03.py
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

def preimagenes_exactas(T):
    """Todas las Q >= 2 con f(Q) = T usando las ecuaciones exactas de ambas ramas."""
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

def preimagenes_teorema(K):
    """Preimagenes de 3*2^K segun el teorema."""
    T = 3 << K
    res = []
    if K == 1:
        res.append(3)
    vs = []
    if K >= 4 and K % 4 == 0:
        vs.append(1)
    if K >= 3 and K % 2 == 1:
        vs.append(2)
    if K % 8 == 5:
        vs.append(3)
    for v in vs:
        num = 2 * T + 1 - 2 * v
        den = (1 << (v + 1)) + 1
        assert num % den == 0
        o = num // den
        assert o >= 5 and (o & 1) == 1
        res.append(o << v)
    return sorted(res)

print("CRIPTIDO-S26 r03 — Verificacion de preimagenes de T = 3*2^K (Gemini)")
print("=" * 72)

# [1] Validacion por fuerza bruta de monotonia y preimagenes_exactas para T < 2^15
LIM = 1 << 15
inv_bruta = {}
for Q in range(2, LIM):
    y = f(Q)
    if y is not None:
        assert y > Q
        if y < LIM:
            inv_bruta.setdefault(y, []).append(Q)
for T in range(2, LIM):
    assert preimagenes_exactas(T) == sorted(inv_bruta.get(T, [])), T
print(f"[1] Monotonia y preimagenes_exactas == fuerza bruta para T < {LIM}: OK")

# [2] Rama o = 3: 3*2^v + v + 3 = 3*2^K solo tiene solucion v = 0 (K = 1, Q = 3)
for v in range(0, 501):
    val = 3 * (1 << v) + v + 3
    if v == 0:
        assert val == 6
    else:
        assert 3 * (1 << v) > v + 3
        assert not (val % 3 == 0 and ((val // 3) & ((val // 3) - 1)) == 0)
print("[2] Rama o = 3: solo v=0 (Q=3, f(3)=6=3*2^1) para v = 0..500: OK")

# [3] Cota estricta |S| < 2d y lemas de desigualdad para v = 0..500
for v in range(0, 501):
    d = (1 << (v + 1)) + 1
    assert abs(3 * (1 << v) + 1 - 2 * v) < 2 * d
    assert abs(-3 * (1 << v) + 1 - 2 * v) < 2 * d
    if v >= 3:
        assert (1 << v) > 2 * v
    if v >= 4:
        assert (1 << v) > 4 * v - 4
print("[3] Cota |S| < 2d y desigualdades auxiliares verificadas para v = 0..500: OK")

# [4] Verificacion del teorema para todo K = 0..500
cuentas = {
    "v=1 (K=0 mod 4, K>=4)": 0,
    "v=2 (K impar, K>=3)": 0,
    "v=3 (K=5 mod 8)": 0,
    "o=3 (Q=3, K=1)": 0,
    "sin preimagen": 0,
    "dos preimagenes (K=5 mod 8)": 0,
}
for K in range(0, 501):
    T = 3 << K
    reales = preimagenes_exactas(T)
    esperadas = preimagenes_teorema(K)
    assert reales == esperadas, f"Desajuste en K={K}: {reales} != {esperadas}"
    if not reales:
        cuentas["sin preimagen"] += 1
        assert K == 0 or K % 4 == 2
    if len(reales) == 2:
        cuentas["dos preimagenes (K=5 mod 8)"] += 1
        assert K % 8 == 5
    for Q in reales:
        v = v2(Q)
        o = Q >> v
        assert Q >= 2 and (o & 1) == 1 and f(Q) == T
        if o == 3:
            assert Q == 3 and K == 1
            cuentas["o=3 (Q=3, K=1)"] += 1
        else:
            assert o >= 5
            if v == 1:
                cuentas["v=1 (K=0 mod 4, K>=4)"] += 1
            elif v == 2:
                cuentas["v=2 (K impar, K>=3)"] += 1
            elif v == 3:
                cuentas["v=3 (K=5 mod 8)"] += 1
            else:
                raise AssertionError(f"v inesperado: {v} en K={K}")

print("[4] Teorema verificado para todo K = 0..500 (501 valores): OK")
for k, cnt in cuentas.items():
    print(f"    {k:30s}: {cnt:3d}")

# [5] Resumen explicito para K = 0..10 y fronteras excluidas por o < 5
assert (3 * (1 << 1) + 1 - 2 * 1) == 1 * ((1 << 2) + 1)  # K=0, v=1 -> o=1
assert (3 * (1 << 2) + 1 - 2 * 2) == 1 * ((1 << 3) + 1)  # K=1, v=2 -> o=1
print("[5] Resumen explicito para K = 0..10:")
for K in range(0, 11):
    T = 3 << K
    p = preimagenes_exactas(T)
    if not p:
        print(f"    K={K:2d} (3*2^K={T:4d}): ninguna")
    else:
        desc = ", ".join(f"Q={Q} (v={v2(Q)}, o={Q>>v2(Q)})" for Q in p)
        print(f"    K={K:2d} (3*2^K={T:4d}): {desc}")

print("=" * 72)
print("FIN verificacion r03")
```

### A.6 `verificar_paso4_r04.py` (Gemini)

```python
#!/usr/bin/env python3
"""CRIPTIDO-S26 r04 (Gemini): verificador del Lema general para 11 familias (K <= 200).
Biblioteca estandar, solo enteros. Ejecutar: python3 -I verificar_paso4_r04.py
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

def preimagenes_exactas(T):
    """Todas las Q >= 2 con f(Q) = T barriendo todo v con 2^v <= T (sin usar V)."""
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

def siguiente_familia(a, b, c, v):
    """Parametros (a', b', c') del apartado (iii)."""
    d = (1 << (v + 1)) + 1
    return (a << (v + 1), (2 * b + c - 2 * c * v) << v, c * d)

def V_explicito(a, b, c):
    """Cota exacta V(a,b,c) = max(V1, V2) y cota cerrada V_cota(a,b,c) del Lema general."""
    A = abs(a)
    B = abs(2 * b + c)
    V1 = (B + A) // (2 * c)
    W = A * (A + B)
    U = 2 * A * c
    v = 0
    while (1 << v) <= W + U * v:
        v += 1
    V2 = v - 1
    V_cota = max(V1, W.bit_length(), 2 * U.bit_length() + 1)
    assert V2 <= V_cota
    return max(V1, V2), V_cota

def V_rama_o3(a, b, c):
    """Cota explicita sobre v para la rama o = 3 (caso a > 0)."""
    assert a > 0
    V_eq = abs(b - 3 * c) // c
    W = (a + 1) * abs(3 * c - b) + 1
    U = (a + 1) * c
    v = 0
    while (1 << v) <= W + U * v:
        v += 1
    return max(V_eq, v - 1)

print("CRIPTIDO-S26 r04 — Verificacion del Lema general (Gemini)")
print("=" * 78)

# [1] Validacion por fuerza bruta de monotonia y preimagenes_exactas para T < 2^15
LIM = 1 << 15
inv_bruta = {}
for Q in range(2, LIM):
    y = f(Q)
    if y is not None:
        assert y > Q
        if y < LIM:
            inv_bruta.setdefault(y, []).append(Q)
for T in range(2, LIM):
    assert preimagenes_exactas(T) == sorted(inv_bruta.get(T, [])), T
print(f"[1] Monotonia y preimagenes_exactas == fuerza bruta para todo T < {LIM}: OK")

# [2] Definicion de las 11 familias: 2^K, 2 puertas, 7 familias de paso 2, y 3*2^K
d1 = (2, 1, 3)     # D_K para K par, K >= 4
d2 = (4, -2, 5)    # D_K para K = 3 mod 4, K >= 7
familias = [
    ("2^K",                1,  0, 1,  0,  1,  0),
    ("Puerta I (par)",    *d1,        0,  2,  4),
    ("Puerta II (3m4)",   *d2,        3,  4,  7),
    ("P2 I  v=0 (0m6)",   *siguiente_familia(*d1, 0),  0,  6,  6),
    ("P2 I  v=1 (2m4)",   *siguiente_familia(*d1, 1),  2,  4,  6),
    ("P2 I  v=2 (14m18)", *siguiente_familia(*d1, 2), 14, 18, 14),
    ("P2 I  v=3 (4m8)",   *siguiente_familia(*d1, 3),  4,  8, 12),
    ("P2 II v=1 (11m20)", *siguiente_familia(*d2, 1), 11, 20, 11),
    ("P2 II v=2 (3m12)",  *siguiente_familia(*d2, 2),  3, 12, 15),
    ("P2 II v=5 (7m60)",  *siguiente_familia(*d2, 5),  7, 60, 67),
    ("3*2^K",              3,  0, 1,  0,  1,  0),
]

# [3] Comprobacion para K <= 200: v <= V, forma (iii) y rama o = 3
K_MAX = 200
print(f"[2] Comprobacion en las 11 familias para K <= {K_MAX} (preimagenes sin truncar v):")
print(f"    {'Familia':18s} | {'(a, b, c)':>16s} | {'V':>2s} {'Vc':>2s} | {'K_ev':>4s} {'pre':>4s} | {'max_v':>5s} | {'o=3':>5s}")
print("    " + "-" * 72)

total_K = 0
total_pre_o5 = 0
o3_hits = []

for nombre, a, b, c, r, M, K0 in familias:
    assert a != 0 and c > 0 and (c & 1) == 1
    V, Vc = V_explicito(a, b, c)
    Vo3 = V_rama_o3(a, b, c)
    A, B = abs(a), abs(2 * b + c)
    for vv in range(V + 1, 251):
        assert (1 << vv) > A * (A + B + 2 * c * vv)
        assert 2 * c * vv > B + A

    k_eval = 0
    pre_o5 = 0
    pre_o3 = 0
    max_v = -1

    for K in range(K0, K_MAX + 1):
        if K % M != r:
            continue
        k_eval += 1
        num = a * (1 << K) + b
        assert num % c == 0, f"No entero en {nombre}, K={K}"
        T = num // c
        pres = preimagenes_exactas(T)
        for Q in pres:
            assert f(Q) == T
            v = v2(Q)
            o = Q >> v
            if o == 3:
                assert v <= Vo3
                pre_o3 += 1
                o3_hits.append((nombre, K, Q))
            else:
                assert o >= 5 and (o & 1) == 1
                assert v <= V <= Vc, f"Fallo (i) en {nombre}, K={K}: v={v} > V={V}"
                if v > max_v:
                    max_v = v
                ap, bp, cp = siguiente_familia(a, b, c, v)
                assert ap != 0 and cp > 0 and (cp & 1) == 1
                assert ap * (1 << K) + bp == Q * cp, f"Fallo (iii) en {nombre}, K={K}, Q={Q}"
                pre_o5 += 1

    total_K += k_eval
    total_pre_o5 += pre_o5
    mv_str = str(max_v) if max_v >= 0 else "-"
    abc_str = f"({a},{b},{c})"
    print(f"    {nombre:18s} | {abc_str:>16s} | {V:2d} {Vc:2d} | {k_eval:4d} {pre_o5:4d} | {mv_str:>5s} | {pre_o3:5d}")

assert o3_hits == [("3*2^K", 1, 3)], o3_hits
print("    " + "-" * 72)
print(f"[3] Resumen: {total_K} valores de K evaluados; {total_pre_o5} preimagenes (o>=5) cumplen v<=V y (iii);")
print(f"    rama o=3: {o3_hits} (cumple v<=Vo3). TODO OK")
print("=" * 78)
print("FIN verificacion r04")
```

### A.7 `verificar_paso5_r05.py` (Gemini)

```python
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
```

### A.8 `generador_claude_r05.py` (Claude)

```python
#!/usr/bin/env python3
"""Generador independiente (Claude) para auditar r05: sin dlog ni CRT; recorre K dentro de la clase del padre."""
import math, sys
from fractions import Fraction as F
def V(a,b,c):
    A=abs(a); B=abs(2*b+c); V1=(B+A)//(2*c); v=0
    while (1<<v) <= A*(A+B+2*c*v): v+=1
    return max(V1,v-1)
def orden2(m):
    x=2%m; k=1
    while x!=1: x=(x*2)%m; k+=1
    return k
def hijas(fam):
    a,b,c,r,M,K0=fam; out=[]
    for v in range(V(a,b,c)+1):
        d=(1<<(v+1))+1; m=c*d
        Mn=math.lcm(M,orden2(m)); sols=[]
        for t in range(Mn//M):
            K=r+M*t
            if (2*a*pow(2,K,m)+2*b+c-2*c*v)%m==0: sols.append(K%Mn)
        assert len(sols)<=1
        if not sols: continue
        rn=sols[0]
        K=max(K0, 0); K+= (rn-K)%Mn
        while 2*a*(1<<K) < 5*m+2*c*v-2*b-c: K+=Mn
        out.append((a<<(v+1),(2*b+c-2*c*v)<<v,m,rn,Mn,K))
    return out
nivel=[(1,0,1,0,1,1)]; dens={}; fams={0:nivel}
NMAX=int(sys.argv[1]) if len(sys.argv)>1 else 4
for n in range(1,NMAX+1):
    nivel=[h for f_ in nivel for h in hijas(f_)]
    fams[n]=nivel
    dens[n]=sum(F(1,x[4]) for x in nivel)
    print("nivel %d: %d familias, densidad %s ~ %s, max M %d, max K0 %d" % (n,len(nivel),dens[n],
          str(dens[n].numerator*10**6//dens[n].denominator), max(x[4] for x in nivel), max(x[5] for x in nivel)), flush=True)
import pickle; pickle.dump(fams, open('fams.pkl','wb'))
```

### A.9 `verificar_paso6_r06.py` (Gemini)

```python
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
```

### A.10 `desglose_v_claude.py` (Claude)

```python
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
```

### A.11 `prueba_extra_claude.py` (Claude)

```python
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
```

### A.12 `arbol_completo_claude.py` (Claude)

```python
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
```

## Anexo B. Salidas reales

### B.1 Salida de `verificar_criptido_r00.py`

```text
CRIPTIDO-S26 r00 — maquina 1RB1LA_0LC0RC_1LE1RD_1RE1RC_1LF0LA_---1LE
==============================================================================
[1/Maquina] 20000000 pasos sin parar; 46 configuraciones 1^m E> 1^n; las 44 transiciones cumplen las reglas de Yuan
    (unica excepcion: el transitorio inicial (2,0) -> (0,3), anterior al regimen de las reglas)
[2/Reduccion] las 24 configuraciones (n,2) de la maquina siguen exactamente Q -> f(Q) con Q = n+3, desde Q=5
[3/Forma cerrada] f(Q) = Q + v2(Q) + (o-1)/2 (o>=5), Q + v2(Q) + 3 (o=3), para si o=1: comprobado para 199998 valores de n
[4/Orbita de 5] 300000 iteraciones de f sin parar; nunca o=1; veces con o=3: 0; v2 maximo: 17; tamano final: 36285 cifras
[5/Heuristica] c=1: crecimiento logaritmico medio por paso ~ 0.278315 (factor ~ 1.32090)
[5/Heuristica] c=3: crecimiento logaritmico medio por paso ~ 0.652354 (factor ~ 1.92005)
[6/Cuenca] Q0 en [2,2000]: 30 paran (tocan 2^k), 1969 superan 2^256 sin parar; 5 esta entre las que no paran: True
    primeras que paran: [2, 4, 8, 11, 14, 16, 18, 23, 29, 32, 34, 43, 64, 102, 128, 171, 182, 206, 228, 256]
==============================================================================
FIN r00
```

### B.2 Salida de `verificar_criptido_r01_base.py`

```text
CRIPTIDO-S26 r01 base
======================================================================
[1/Monotonia] f(Q) > Q para todo Q en [2, 2^18) que no es potencia de 2: OK
[2/Preimagenes] formula cerrada == fuerza bruta para todo T < 2^18: OK
[3/Puertas] para todo K par en [4, 198], (2^(K+1)+1)/3 es preimagen impar de 2^K: OK
[4/Arboles] nodos del arbol inverso de 2^K, K = 1..60:
    [1, 1, 1, 2, 1, 7, 2, 2, 1, 9, 3, 5, 1, 14, 3, 2, 1, 8, 2, 14, 1, 3, 2, 3, 1, 3, 3, 4, 1, 11, 3, 5, 1, 5, 2, 18, 1, 3, 4, 2, 1, 6, 2, 7, 1, 4, 2, 3, 1, 5, 12, 4, 1, 19, 2, 2, 1, 3, 2, 9]
    total de semillas que paran por debajo de 2^11 (deben ser 30, como en r00): 30
[5/Lema de las puertas] para K = 1..2000, las preimagenes de 2^K son exactamente:
    K par >= 4: (2^(K+1)+1)/3  |  K = 3 mod 4, K >= 7: 2(2^(K+1)-1)/5  |  K = 1 mod 4 (o K < 4, K = 3): ninguna. OK
======================================================================
FIN r01 base
```

### B.3 Salida de `verificar_lema_puertas_r01.py`

```text
CRIPTIDO-S26 r01 — Verificacion del Lema de las puertas (Gemini)
====================================================================
[1] Monotonia y preimagenes_exactas == fuerza bruta para todo T < 65536: OK
[2] Rama o = 3: 3*2^v + v + 3 no es potencia de 2 para v = 0..500: OK
[3] Cota estricta |+-2^j + 1 - 2v| < 2^(v+1) + 1 para v = 0..500: OK
[4] Lema de las puertas verificado para K = 0..500: OK
    K par >= 4 (v=0): 249 | K = 3 mod 4 >= 7 (v=1): 124 | sin puerta: 128
[5] Resumen explicito para K = 0..10:
    K= 0 (2^K=   1): ninguna
    K= 1 (2^K=   2): ninguna
    K= 2 (2^K=   4): ninguna
    K= 3 (2^K=   8): ninguna
    K= 4 (2^K=  16): Q=  11 (v=0, o=11, f(Q)=16)
    K= 5 (2^K=  32): ninguna
    K= 6 (2^K=  64): Q=  43 (v=0, o=43, f(Q)=64)
    K= 7 (2^K= 128): Q= 102 (v=1, o=51, f(Q)=128)
    K= 8 (2^K= 256): Q= 171 (v=0, o=171, f(Q)=256)
    K= 9 (2^K= 512): ninguna
    K=10 (2^K=1024): Q= 683 (v=0, o=683, f(Q)=1024)
====================================================================
FIN verificacion r01
```

### B.4 Salida de `verificar_paso2_r02.py`

```text
CRIPTIDO-S26 r02 — Verificacion de preimagenes de puertas D_K (Gemini)
========================================================================
[1] Monotonia y preimagenes_exactas == fuerza bruta para T < 32768: OK
[2] Rama o = 3: ninguna solucion para puertas D_K (v = 0..500): OK
[3] Cotas |S_1| < d (v=5..500) y |S_2| < d (v=0, 6..500): OK
[4] Teorema verificado en las 373 puertas D_K con K <= 500 (grado max = 2): OK
    par, v=0 (K=0 mod 6, K>=6)      :  83 casos | primero: K= 6, v=0, o=29
    par, v=1 (K=2 mod 4, K>=6)      : 124 casos | primero: K= 6, v=1, o=17
    par, v=2 (K=14 mod 18)          :  28 casos | primero: K=14, v=2, o=2427
    par, v=3 (K=4 mod 8, K>=12)     :  62 casos | primero: K=12, v=3, o=321
    3mod4, v=1 (K=11 mod 20)        :  25 casos | primero: K=11, v=1, o=655
    3mod4, v=2 (K=3 mod 12, K>=15)  :  41 casos | primero: K=15, v=2, o=5825
    3mod4, v=5 (K=7 mod 60, K>=67)  :   8 casos | primero: K=67, v=5, o=3632589602207419395
[5] Fronteras excluidas: K=4,v=3 -> o=1 (sin preimagen); K=7,v=5 -> o=3 (f(96)=104!=102): OK
========================================================================
FIN verificacion r02
```

### B.5 Salida de `verificar_paso3_r03.py`

```text
CRIPTIDO-S26 r03 — Verificacion de preimagenes de T = 3*2^K (Gemini)
========================================================================
[1] Monotonia y preimagenes_exactas == fuerza bruta para T < 32768: OK
[2] Rama o = 3: solo v=0 (Q=3, f(3)=6=3*2^1) para v = 0..500: OK
[3] Cota |S| < 2d y desigualdades auxiliares verificadas para v = 0..500: OK
[4] Teorema verificado para todo K = 0..500 (501 valores): OK
    v=1 (K=0 mod 4, K>=4)         : 125
    v=2 (K impar, K>=3)           : 249
    v=3 (K=5 mod 8)               :  62
    o=3 (Q=3, K=1)                :   1
    sin preimagen                 : 126
    dos preimagenes (K=5 mod 8)   :  62
[5] Resumen explicito para K = 0..10:
    K= 0 (3*2^K=   3): ninguna
    K= 1 (3*2^K=   6): Q=3 (v=0, o=3)
    K= 2 (3*2^K=  12): ninguna
    K= 3 (3*2^K=  24): Q=20 (v=2, o=5)
    K= 4 (3*2^K=  48): Q=38 (v=1, o=19)
    K= 5 (3*2^K=  96): Q=84 (v=2, o=21), Q=88 (v=3, o=11)
    K= 6 (3*2^K= 192): ninguna
    K= 7 (3*2^K= 384): Q=340 (v=2, o=85)
    K= 8 (3*2^K= 768): Q=614 (v=1, o=307)
    K= 9 (3*2^K=1536): Q=1364 (v=2, o=341)
    K=10 (3*2^K=3072): ninguna
========================================================================
FIN verificacion r03
```

### B.6 Salida de `verificar_paso4_r04.py`

```text
CRIPTIDO-S26 r04 — Verificacion del Lema general (Gemini)
==============================================================================
[1] Monotonia y preimagenes_exactas == fuerza bruta para todo T < 32768: OK
[2] Comprobacion en las 11 familias para K <= 200 (preimagenes sin truncar v):
    Familia            |        (a, b, c) |  V Vc | K_ev  pre | max_v |   o=3
    ------------------------------------------------------------------------
    2^K                |          (1,0,1) |  3  5 |  201  148 |     1 |     0
    Puerta I (par)     |          (2,1,3) |  6  9 |   99  117 |     3 |     0
    Puerta II (3m4)    |         (4,-2,5) |  8 13 |   49   29 |     5 |     0
    P2 I  v=0 (0m6)    |          (4,5,9) |  9 15 |   33   15 |     2 |     0
    P2 I  v=1 (2m4)    |        (8,-2,15) | 11 17 |   49   33 |     2 |     0
    P2 I  v=2 (14m18)  |      (16,-28,27) | 13 21 |   11   12 |     2 |     0
    P2 I  v=3 (4m8)    |     (32,-104,51) | 15 25 |   24   39 |     4 |     0
    P2 II v=1 (11m20)  |      (16,-18,25) | 13 21 |   10    2 |     1 |     0
    P2 II v=2 (3m12)   |      (32,-76,45) | 15 25 |   16   10 |     2 |     0
    P2 II v=5 (7m60)   |  (256,-1568,325) | 22 37 |    3    5 |     3 |     0
    3*2^K              |          (3,0,1) |  5  7 |  201  174 |     3 |     1
    ------------------------------------------------------------------------
[3] Resumen: 696 valores de K evaluados; 584 preimagenes (o>=5) cumplen v<=V y (iii);
    rama o=3: [('3*2^K', 1, 3)] (cumple v<=Vo3). TODO OK
==============================================================================
FIN verificacion r04
```

### B.7 Salida de `verificar_paso5_r05.py`

```text
CRIPTIDO-S26 r05 — Generador exacto del arbol de parada, niveles 1..4 (Gemini)
==============================================================================
[1] Niveles generados y densidades asintoticas exactas (Fraction):
    Nivel 1:  2 familias | densidad = 3/4 = 0.7500000000...
             (max M = 4, max K0 = 7)
    Nivel 2:  7 familias | densidad = 269/360 = 0.7472222222...
             (max M = 60, max K0 = 67)
    Nivel 3: 23 familias | densidad = 7311553/12530700 = 0.5834911856...
             (max M = 3900, max K0 = 1447)
    Nivel 4: 90 familias | densidad = 13969149647113/29472112419750 = 0.4739785682...
             (max M = 253500, max K0 = 219847)
    Valores de control: nivel 1 == 3/4 y nivel 2 == 269/360: OK
[2] Consistencia de las 122 familias (f^n(Q(K0))=2^K0) y 0 nodos o=3 en todo K>=1: OK
[3] Contraste fuerza bruta vs familias para todo K en [200, 400] (201 valores): OK
    Coincidencia exacta K a K (tanto en numero de nodos como en el conjunto exacto de nodos):
    Nivel 1: total nodos = 151 | media = 151/201 = 0.751243 | max/K = 1
    Nivel 2: total nodos = 149 | media = 149/201 = 0.741293 | max/K = 2
    Nivel 3: total nodos = 112 | media = 112/201 = 0.557213 | max/K = 3
    Nivel 4: total nodos =  91 | media = 91/201 = 0.452736 | max/K = 5
[4] Media de las familias en K in [200, 600] (401 valores, contraste orientativo):
    Nivel 1: 301/401 = 0.750623 (densidad asintotica = 0.750000)
    Nivel 2: 298/401 = 0.743142 (densidad asintotica = 0.747222)
    Nivel 3: 230/401 = 0.573566 (densidad asintotica = 0.583491)
    Nivel 4: 184/401 = 0.458852 (densidad asintotica = 0.473978)
==============================================================================
FIN verificacion r05
```

### B.8 Salida de `generador_claude_r05.py`

```text
nivel 1: 2 familias, densidad 3/4 ~ 750000, max M 4, max K0 7
nivel 2: 7 familias, densidad 269/360 ~ 747222, max M 60, max K0 67
nivel 3: 23 familias, densidad 7311553/12530700 ~ 583491, max M 3900, max K0 1447
nivel 4: 90 familias, densidad 13969149647113/29472112419750 ~ 473978, max M 253500, max K0 219847
```

### B.9 Salida de `verificar_paso6_r06.py`

```text
CRIPTIDO-S26 r06 — Generador exacto del arbol de parada, niveles 1..10 (Gemini)
================================================================================================
[1] Niveles 1..10: familias, densidades exactas, razones, sumas acumuladas, max M y max K0
    n  | familias | dens(n) trunc.  | cifras(num/den) | dens(n)/dens(n-1) | acum(1..n)   | acum(0..n)
    --------------------------------------------------------------------------------------------------
     1 |        2 | 0.750000000000  |             1/1 |                 - | 0.7500000000 | 1.7500000000
     2 |        7 | 0.747222222222  |             3/3 |        0.99629629 | 1.4972222222 | 2.4972222222
     3 |       23 | 0.583491185648  |             7/8 |        0.78088039 | 2.0807134078 | 3.0807134078
     4 |       90 | 0.473978568219  |           14/14 |        0.81231487 | 2.5546919760 | 3.5546919760
     5 |      346 | 0.370724194214  |           23/24 |        0.78215391 | 2.9254161703 | 3.9254161703
     6 |     1421 | 0.292021697708  |           42/42 |        0.78770606 | 3.2174378680 | 4.2174378680
     7 |     6017 | 0.220866362241  |           67/68 |        0.75633545 | 3.4383042302 | 4.4383042302
     8 |    26563 | 0.170375893125  |           95/95 |        0.77139810 | 3.6086801233 | 4.6086801233
     9 |   121678 | 0.130528545487  |         141/142 |        0.76612097 | 3.7392086688 | 4.7392086688
    10 |   579310 | 0.099902336612  |         191/192 |        0.76536773 | 3.8391110054 | 4.8391110054

    Valores de control (niveles 1..4 == Paso 5): OK
    Fracciones exactas para niveles 1..5:
      Nivel 1: 3/4
      Nivel 2: 269/360
      Nivel 3: 7311553/12530700
      Nivel 4: 13969149647113/29472112419750
      Nivel 5: 84289207636036787380069/227363654574941034150000
    Cotas observadas por nivel (max_v_hit, max_M, max_K0):
      Nivel  1: max_v= 1 | max_M = 4 (1 cifras) | max_K0 = 7 (1 cifras)
      Nivel  2: max_v= 5 | max_M = 60 (2 cifras) | max_K0 = 67 (2 cifras)
      Nivel  3: max_v= 6 | max_M = 3900 (4 cifras) | max_K0 = 1447 (4 cifras)
      Nivel  4: max_v= 9 | max_M = 253500 (6 cifras) | max_K0 = 219847 (6 cifras)
      Nivel  5: max_v=13 | max_M = 16477500 (8 cifras) | max_K0 = 11627347 (8 cifras)
      Nivel  6: max_v=13 | max_M = 11182762500 (11 cifras) | max_K0 = 2568412747 (10 cifras)
      Nivel  7: max_v=14 | max_M = 183229563562500 (15 cifras) | max_K0 = 57012291637747 (14 cifras)
      Nivel  8: max_v=20 | max_M = 3002216398971562500 (19 cifras) | max_K0 = 1638495769667512747 (19 cifras)
      Nivel  9: max_v=20 | max_M = 49191315697149051562500 (23 cifras) | max_K0 = 415944358827743137747 (21 cifras)
      Nivel 10: max_v=21 | max_M = 805999707697787209851562500 (27 cifras) | max_K0 = 245219124694646849782200247 (27 cifras)

[2] Rama o = 3 (comprobacion exacta para todo K >= 1 mediante cota 2^v <= c*v + max(1, |3c-b|)):
      Nivel  0 ->  1 (     1 familias padre, max cota v =  2): 0 nodos o=3
      Nivel  1 ->  2 (     2 familias padre, max cota v =  5): 0 nodos o=3
      Nivel  2 ->  3 (     7 familias padre, max cota v = 12): 0 nodos o=3
      Nivel  3 ->  4 (    23 familias padre, max cota v = 19): 0 nodos o=3
      Nivel  4 ->  5 (    90 familias padre, max cota v = 25): 0 nodos o=3
      Nivel  5 ->  6 (   346 familias padre, max cota v = 36): 0 nodos o=3
      Nivel  6 ->  7 (  1421 familias padre, max cota v = 51): 0 nodos o=3
      Nivel  7 ->  8 (  6017 familias padre, max cota v = 65): 0 nodos o=3
      Nivel  8 ->  9 ( 26563 familias padre, max cota v = 79): 0 nodos o=3
      Nivel  9 -> 10 (121678 familias padre, max cota v = 94): 0 nodos o=3
    Total: 0 nodos o=3 en los niveles 1..10 (sobre 156148 familias padre): OK

[3] Contraste K a K fuerza bruta vs familias en K in [200, 400] (201 valores), niveles 1..10: OK
    Coincidencia exacta (numero de nodos y conjunto exacto de nodos) en cada K y cada nivel:
      Nivel  1: total nodos = 151 | media = 151/201 = 0.751243 | max/K = 1
      Nivel  2: total nodos = 149 | media = 149/201 = 0.741293 | max/K = 2
      Nivel  3: total nodos = 112 | media = 112/201 = 0.557213 | max/K = 3
      Nivel  4: total nodos =  91 | media = 91/201 = 0.452736 | max/K = 5
      Nivel  5: total nodos =  77 | media = 77/201 = 0.383084 | max/K = 5
      Nivel  6: total nodos =  63 | media = 21/67 = 0.313432 | max/K = 5
      Nivel  7: total nodos =  46 | media = 46/201 = 0.228855 | max/K = 4
      Nivel  8: total nodos =  28 | media = 28/201 = 0.139303 | max/K = 3
      Nivel  9: total nodos =  21 | media = 7/67 = 0.104477 | max/K = 3
      Nivel 10: total nodos =  18 | media = 6/67 = 0.089552 | max/K = 2
================================================================================================
FIN verificacion r06
```

### B.10 Salida de `desglose_v_claude.py`

```text
CRIPTIDO-S26 · desglose por v de la densidad de los niveles 8 a 10
==============================================================================
nivel  8: familias = 26563, razon dens(n)/dens(n-1) = 0.77139
    v=0: aporte / dens(n-1) = 0.33265    1/(2^(v+1)+1) = 0.33333
    v=1: aporte / dens(n-1) = 0.19985    1/(2^(v+1)+1) = 0.20000
    v=2: aporte / dens(n-1) = 0.11127    1/(2^(v+1)+1) = 0.11111
    v=3: aporte / dens(n-1) = 0.06290    1/(2^(v+1)+1) = 0.05882
    v=4: aporte / dens(n-1) = 0.03013    1/(2^(v+1)+1) = 0.03030
    v=5: aporte / dens(n-1) = 0.01678    1/(2^(v+1)+1) = 0.01538
    v=6: aporte / dens(n-1) = 0.00810    1/(2^(v+1)+1) = 0.00775
    v=7: aporte / dens(n-1) = 0.00598    1/(2^(v+1)+1) = 0.00389
    v>=8: aporte / dens(n-1) = 0.00368    suma teorica v>=8 = 0.00390
nivel  9: familias = 121678, razon dens(n)/dens(n-1) = 0.76612
    v=0: aporte / dens(n-1) = 0.33321    1/(2^(v+1)+1) = 0.33333
    v=1: aporte / dens(n-1) = 0.20191    1/(2^(v+1)+1) = 0.20000
    v=2: aporte / dens(n-1) = 0.11108    1/(2^(v+1)+1) = 0.11111
    v=3: aporte / dens(n-1) = 0.05712    1/(2^(v+1)+1) = 0.05882
    v=4: aporte / dens(n-1) = 0.03045    1/(2^(v+1)+1) = 0.03030
    v=5: aporte / dens(n-1) = 0.01684    1/(2^(v+1)+1) = 0.01538
    v=6: aporte / dens(n-1) = 0.00762    1/(2^(v+1)+1) = 0.00775
    v=7: aporte / dens(n-1) = 0.00373    1/(2^(v+1)+1) = 0.00389
    v>=8: aporte / dens(n-1) = 0.00410    suma teorica v>=8 = 0.00390
nivel 10: familias = 579310, razon dens(n)/dens(n-1) = 0.76536
    v=0: aporte / dens(n-1) = 0.33327    1/(2^(v+1)+1) = 0.33333
    v=1: aporte / dens(n-1) = 0.20037    1/(2^(v+1)+1) = 0.20000
    v=2: aporte / dens(n-1) = 0.11112    1/(2^(v+1)+1) = 0.11111
    v=3: aporte / dens(n-1) = 0.05998    1/(2^(v+1)+1) = 0.05882
    v=4: aporte / dens(n-1) = 0.02989    1/(2^(v+1)+1) = 0.03030
    v=5: aporte / dens(n-1) = 0.01589    1/(2^(v+1)+1) = 0.01538
    v=6: aporte / dens(n-1) = 0.00756    1/(2^(v+1)+1) = 0.00775
    v=7: aporte / dens(n-1) = 0.00333    1/(2^(v+1)+1) = 0.00389
    v>=8: aporte / dens(n-1) = 0.00392    suma teorica v>=8 = 0.00390
lambda = suma_{v>=0} 1/(2^(v+1)+1) = 0.764499780 (truncado; cola v>=200 < 2^-200)
==============================================================================
FIN desglose
```

### B.11 Salida de `prueba_extra_claude.py`

```text
K de prueba: 736 (de ellos 681 son primeras activaciones de familias de nivel >= 3)
nodos comprobados por nivel: {1: 722, 2: 1076, 3: 1340, 4: 1522, 5: 1509, 6: 1407, 7: 1176, 8: 939}
desajustes: 0
```

### B.12 Salida de `arbol_completo_claude.py`

```text
CRIPTIDO-S26 · arbol completo de 2^K por fuerza bruta, K en [200, 600]
======================================================================
media de nodos por arbol (raiz incluida) = 2158/401 = 5.3815
arbol mayor: 128 nodos (K = 324) | profundidad maxima: 33 (K = 324)
nodos en niveles 0..10: media 4.8503 | en niveles >= 11: media 0.5311
media por nivel (0..14): 0:1.000 1:0.750 2:0.743 3:0.573 4:0.458 5:0.371 6:0.309 7:0.244 8:0.172 9:0.129 10:0.097 11:0.074 12:0.049 13:0.039 14:0.042
======================================================================
FIN arbol completo
```
