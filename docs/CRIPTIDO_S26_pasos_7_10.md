# CRIPTIDO-S26, pasos 7 a 10

Continuación del documento consolidado de los pasos 0 a 6 (CRIPTIDO_S26_consolidado_pasos_0_6.md, en esta misma carpeta). 20 de diciembre de 2026.

Esta línea la dirijo yo, José Luis Román Pérez, con ayuda de dos IA. En estos cuatro pasos Gemini escribió las demostraciones y los verificadores, y Claude propuso los encargos y auditó cada entrega. Uso las mismas etiquetas que en el documento anterior: [D] demostración, [E] cálculo finito ejecutado, [C] condicional, [H] heurística o abierto y [F] corrección. Los cuatro verificadores están en verificadores/ y sus salidas reales en salidas/. Claude los ejecutó en limpio con python3 -I y las salidas coinciden byte a byte con las que declaró Gemini.

Nada de esto demuestra que la máquina no pare.

---

## 1. Recordatorio

Para Q >= 2 escribimos Q = o·2^v con o impar, y

```text
f(Q) = Q + v + (o - 1)/2    si o >= 5
f(Q) = Q + v + 3            si o = 3
PARA                        si o = 1
```

La máquina para si y solo si la órbita de 5 llega a una potencia de 2. El árbol inverso de 2^K se describe con familias T(K) = (a·2^K + b)/c en clases K ≡ r (mod M), y la densidad del nivel n es la suma de 1/M sobre sus familias. En los niveles 8 a 10 vimos que cada valoración v aporta casi exactamente 1/(2^(v+1)+1) de la densidad del nivel anterior, y que la razón entre niveles se acerca a

```text
lambda = suma_{v>=0} 1/(2^(v+1)+1) = 0.764499780348...
```

La pregunta de estos pasos era si eso se puede demostrar.

---

## 2. Paso 7. La ley se cumple en promedio [D]

Si se promedia sobre todos los números T y no solo sobre las potencias de 2, la ley es un teorema.

La idea es esta. Fijada una sucesión de valoraciones v_0, ..., v_(n-1), los Q cuyas primeras n iteraciones tienen exactamente esas valoraciones (en la rama o >= 5) forman una sola clase de restos módulo 2^S, y en esa clase f^n es afín:

```text
Q = 2^S · m + r     =>     f^n(Q) = D · m + E      (m >= 2)
S = suma (v_i + 1)          D = producto (2^(v_i + 1) + 1)
```

Se prueba por inducción sobre n, eligiendo en cada paso el único resto de m módulo 2^(v+1) que da la valoración pedida. De ahí, contando cuántos m caben por debajo de X, sale que la proporción de Q con esa sucesión de valoraciones y f^n(Q) <= X tiende a 1/D.

Para pasar de una sucesión fija a todas hacen falta dos controles. La rama o = 3 aporta como mucho una cantidad polinómica en log X, porque cada sucesión de valoraciones hasta el primer o = 3 fija Q (Lema 2). Y las sucesiones con S muy grande caen en pocas clases módulo 2^L, con una cola acotada por 3^(n-1)·(2/3)^L (Lema 3). Con eso se puede sumar sobre todas las sucesiones y queda:

```text
lim (1/X) · suma_{T<=X} |f^(-n)(T)|  =  lambda^n
```

Además, la proporción de antecesores de nivel n con valoración w en cualquier posición es exactamente 1/(2^(w+1)+1). Como consecuencias, más del 23 % de los números no tienen antecesor (1 - lambda > 13/60), la densidad de la imagen n-ésima f^n(N) es como mucho lambda^n, y el tamaño medio de un árbol inverso es al menos 1/(1 - lambda) = 4,246... Medido hasta 200 000 sale 4,2416, que cuadra.

El método no es nuevo: es el mismo que usó Terras en 1976 para Collatz con los vectores de paridad. Lo nuevo es aplicarlo a esta máquina.

De paso se demuestra que en el árbol de 2^K el módulo de cada familia es exactamente M = ord_c(2), donde c es su denominador.

Verificador: verificar_paso7_r07.py.

---

## 3. Paso 8. Las órbitas forman hilos, no una maraña [E]

En Collatz cada número tiene de media 7/6 antecesores, más de 1, y por eso las órbitas se juntan en una maraña enorme alrededor del 1. Aquí la media es lambda ≈ 0,76, menos de 1, así que cabía esperar lo contrario. Lo comprobamos con las semillas de 2 a 2000.

De las 1989 semillas que no son potencias de 2, 20 paran antes de 2^256. Las otras 1969 no paran antes de 2^256 y se juntan en solo 212 órbitas distintas. Todas las uniones ocurren en valores pequeños, la mayor en 81 568 (17 bits). Desde ahí hasta 2^256 las 212 órbitas siguen cada una por su lado sin tocarse. La componente de la órbita de 5 tiene 54 semillas entre 2 y 2000, y la de parada 30. Las dos son igual de finas.

Las cuentas cuadran por dos caminos: 763 hojas menos 551 uniones dan 212 órbitas, y las hojas son el 39 % de las semillas, igual que el 38 % de números sin antecesor que se midió en el paso 7.

Corrección [F] a la entrega de Gemini: en su resumen habla de "órbitas que no paran". Hay que leerlo siempre como "que no paran antes de 2^256".

Verificador: verificar_paso8_r08.py.

---

## 4. Paso 9. El caso v = 0 en los árboles de 2^K [D]

Volvemos a los árboles reales. Un número T grande tiene antecesor con v = 0 si y solo si T ≡ 1 (mod 3), así que la pregunta es cómo se reparte T mod 3 dentro de las familias.

Teorema. En una familia de nivel n >= 1, escribiendo c = 3^e · c_0 con c_0 primo con 3, o bien T(K) mod 3 es constante en toda la clase de K, o bien toma los valores 0, 1 y 2 en tres subclases módulo 3M de la misma densidad. Lo primero ocurre si y solo si v_3(M) >= v_3(c), y lo segundo si y solo si v_3(M) = v_3(c) - 1. No hay más casos.

La demostración usa que ord_(3^k)(2) = 2·3^(k-1) y que 2^(2·3^(k-1)) = 1 + u·3^k con u ≡ 1 (mod 3). En el caso repartido, al avanzar K en M, T cambia en un múltiplo fijo no nulo módulo 3 y recorre los tres restos.

De ahí sale una identidad exacta. Si f_1(n) es la fracción de densidad del nivel n en familias con T ≡ 1 constante y f_R(n) la de familias repartidas, la parte que pasa a v = 0 en el nivel siguiente es

```text
dens(nivel n+1, v = 0) / dens(nivel n)  =  f_1(n) + f_R(n)/3
```

Así la ley de 1/3 para v = 0 se reduce a que f_R(n) tienda a 1. El cálculo, comprobando el criterio en las 34 469 familias de los niveles 1 a 8, da:

```text
n | f_R          | f_1 + f_R/3  | error frente a 1/3
1 | 0.6666666666 | 0.2222222222 | 0.1111111111
2 | 0.9107806691 | 0.3035935563 | 0.0297397769
3 | 0.9567150097 | 0.3388995926 | 0.0055662593
4 | 0.9442108555 | 0.3268006802 | 0.0065326530
5 | 0.9695795625 | 0.3280588368 | 0.0052744964
6 | 0.9862520742 | 0.3319883614 | 0.0013449718
7 | 0.9938175525 | 0.3326596000 | 0.0006737333
8 | 0.9974425234 | 0.3332176488 | 0.0001156844
```

Verificador: verificar_paso9_r09.py.

---

## 5. Paso 10. Una cota inferior rigurosa y dónde está el muro [D]

Primero la estructura [D]. Siempre v_3(c) - v_3(M) <= 1. La valoración de c es exacta, v_3(c) = suma, sobre los pasos con v_i par, de 1 + v_3(v_i + 1). La parte de v_3(M) que viene de primos distintos de 3, u = v_3(ord_(c_0)(2)), crece muy despacio: su media en el nivel 8 es 0,18. Una familia constante necesita un paso con v impar enorme, con 2·3^e dividiendo a v + 1.

Después la cota inferior, que es lo más importante del paso. Partimos de la familia de nivel 3 con ruta de valoraciones (0, 3, 1):

```text
T(K) = (128 · 2^K - 518)/255,    K ≡ 4 (mod 8),  K >= 12
```

En K = 12 da 2054, y 2054 -> 2568 -> 2731 -> 4096 = 2^12. Llamamos admisibles a las familias con denominador 3^e · 5^f · 17^g (e, f, g >= 1). Para ellas M = 8 · 3^(e-1) · 5^(f-1) · 17^(g-1), así que todas son repartidas. Con un argumento de levantamiento de exponentes se ve que cada familia admisible tiene exactamente cuatro hijas admisibles, con v = 0, 1, 2 y 3, y módulos 3M, 5M, 9M y 17M. Sumando:

```text
dens(n)  >=  (1/8) · (1/3 + 1/5 + 1/9 + 1/17)^(n-3)  =  (1/8) · (538/765)^(n-3)     (n >= 3)
```

con 538/765 = 0,7033. Es la primera cota rigurosa sobre los árboles reales de 2^K y no en promedio: la densidad de los niveles no puede caer más deprisa que 0,7033^n. El cálculo la confirma exacta hasta el nivel 8.

Por último, en el modelo promediado del paso 7 la parte constante decae como 4·(2/3)^n respecto a lambda^n [D].

Lo que no sale [H] es la cota superior en los árboles reales. Para ella habría que probar que la parte constante baja más deprisa que 0,7033^n. Medida, en los niveles 5 a 8 baja con razones entre 0,32 y 0,43 por nivel, pero no se puede demostrar familia a familia: hay familias concretas en las que la parte constante de las hijas supera a la de la madre (una con factor 1691/910 ≈ 1,86). El fondo es el mismo obstáculo de siempre. Cuando aparece un primo nuevo p que divide a 2^(v+1) + 1, habría que descartar que el resto correspondiente caiga en el subgrupo generado por 2 módulo p más a menudo de lo que le tocaría por tamaño. Eso es una afirmación de equidistribución entre potencias de 2 y restos módulo primos, del tipo que nadie sabe demostrar en general.

Corrección [F] a la entrega de Gemini: en la tabla resumida de su texto, el nivel 7 de v_3(M) tiene un valor descolocado. La salida real del verificador es la correcta.

Verificador: verificar_paso10_r10.py.

---

## 6. Dónde queda la línea

Sobre los árboles de parada de esta máquina hay ahora resultados demostrados que no existían: la descripción exacta familia a familia y su generador (pasos 1 a 6), la ley 1/(2^(v+1)+1) en promedio (paso 7), la dicotomía módulo 3 que reduce el caso v = 0 a que f_R(n) tienda a 1 (paso 9), y una cota inferior exponencial rigurosa para la densidad de los niveles (paso 10). Los cálculos dicen que los árboles tienen unos 5 nodos de media y que las órbitas que no paran forman hilos sueltos que casi nunca se juntan.

Lo que sigue abierto [H] es la cota superior dens(n) <= C·q^n en los árboles reales, la ley 1/(2^(v+1)+1) fuera del promedio y, por supuesto, si la máquina para o no. Las tres cosas dependen del mismo tipo de equidistribución entre potencias de 2 y restos módulo primos, que es el mismo muro que tiene Collatz. Lo dejo aquí, con lo demostrado bien separado de lo que no.
