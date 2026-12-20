# criptido-s26

This repository is about the BB(6) cryptid 1RB1LA_0LC0RC_1LE1RD_1RE1RC_1LF0LA_---1LE. I wanted to know exactly which numbers make the machine halt, and how few of them there are. It does not prove that the machine runs forever.

The full write-up is in Spanish, in docs/CRIPTIDO_S26_consolidado_pasos_0_6.md. It has the theorems with their proofs, the results, the first 12 verifiers and their hashes.

This work is archived on Zenodo. Version 1.0.0 (steps 0 to 6) has DOI 10.5281/zenodo.25452004 and version 1.1.0 (steps 7 to 10) has DOI 10.5281/zenodo.25462298 (https://doi.org/10.5281/zenodo.25462298). If you use this work, please cite the version you used.

The machine was found by sheep on 7 April 2026. Daniel Yuan worked out its rules and hipparcos reduced them to a single map. The equivalence with the machine is formalized in Lean in https://github.com/rwst/bbchallenge, and there is more on the wiki page https://wiki.bbchallenge.org/wiki/1RB1LA_0LC0RC_1LE1RD_1RE1RC_1LF0LA_---1LE. None of that is my work. For Q >= 2 write Q = o·2^v with o odd. The map is

```text
f(Q) = Q + v + (o - 1)/2    if o >= 5
f(Q) = Q + v + 3            if o = 3
HALT                        if o = 1   (Q is a power of 2)
```

and the machine halts exactly when the orbit of 5 reaches a power of 2. Since f(Q) is always bigger than Q, each power 2^K has a finite tree of numbers that end in it, and the halting set is the union of those trees.

I use [D] for a proof, [E] for a finite computation that was actually run, and [H] for a heuristic or an open question. The preimages of 2^K are (2^(K+1) + 1)/3 when K is even and K >= 4, and 2·(2^(K+1) - 1)/5 when K ≡ 3 (mod 4) and K >= 7. When K ≡ 1 (mod 4) there are none (Theorem 1, [D]). Part of this was already on the wiki, in an automated analysis that the wiki itself marks as unverified. The second door, the case K ≡ 1 (mod 4) and the full proof are new.

The preimages of those doors form 7 explicit families, and the preimages of 3·2^K form 4 (Theorems 2 and 3, [D]). Theorem 4 [D] is what lets you keep going down. Any family of the form (a·2^K + b)/c has finitely many child families of the same form, each one living on a congruence class of K. That gives an exact generator for the tree, level by level, and the density of each level comes out exactly as a sum of 1/M over its families (Theorem 5, [D]). These are the densities for levels 1 to 10 [E], that is, the average number of nodes per power of 2 at each level.

```text
level | families | density
    1 |        2 | 0.750000
    2 |        7 | 0.747222
    3 |       23 | 0.583491
    4 |       90 | 0.473978
    5 |      346 | 0.370724
    6 |     1421 | 0.292021
    7 |     6017 | 0.220866
    8 |    26563 | 0.170375
    9 |   121678 | 0.130528
   10 |   579310 | 0.099902
```

The ratio between levels settles around 0.765. Each 2-adic valuation v adds almost exactly 1/(2^(v+1) + 1) of the previous level, and those numbers add up to 0.76449978... [E]. Everything was checked node by node against plain brute force with no lemmas, for K between 200 and 400 at levels 1 to 10, and for 736 values of K between 401 and 6000 at levels 1 to 8. There was not a single mismatch.

Version 1.1.0 adds steps 7 to 10, written up in Spanish in docs/CRIPTIDO_S26_pasos_7_10.md. Averaged over all numbers T, and not only over powers of 2, the law 1/(2^(v+1) + 1) is now a theorem, with the method Terras used for Collatz in 1976 [D]. On average each number has lambda ≈ 0.76 preimages, and the orbits that do not halt before 2^256 form thin separate threads rather than one big tangle: the 1969 seeds up to 2000 collapse into 212 threads, all merging below 81568 [E]. Back on the real trees of 2^K, the case v = 0 reduces exactly to a statement about residues mod 3 [D], and there is now a rigorous lower bound dens(n) >= (1/8)·(538/765)^(n-3) [D]. The matching upper bound is still open [H]. It runs into the same kind of equidistribution between powers of 2 and residues mod primes that blocks Collatz.

My reading [H] is that each tree has about 5 nodes on average, out of the 2^K numbers below 2^K, while the orbit of 5 already has tens of thousands of digits. That says halting is very unlikely, but it is not a proof.

To check it you only need python3 (3.11 or later, I tested it with 3.13) and sha256sum.

```sh
sha256sum -c SHA256SUMS
sh verificar_todo.sh
```

The first command checks that no file has changed. The second runs the 16 verifiers again and compares each output with the one saved in salidas/, which takes about 3 minutes. Each verifier can also be run on its own from verificadores/ with python3 -I.

I directed this line of work (José Luis Román Pérez, ORCID 0009-0007-4342-1592) and it was done with help from AI. Gemini wrote the proofs of steps 1 to 10 and the exact generator. Claude proposed the statements of steps 1 to 3 and the tasks of steps 7 to 10, went through every step looking for mistakes and wrote the independent checks, which are the files ending in _claude.py plus verificar_criptido_r00.py and verificar_criptido_r01_base.py. Everything marked [D] or [E] was checked by a second party and by running it.

The code is under the MIT license (LICENSE) and the documents under CC BY 4.0 (docs/LICENSE.md).
