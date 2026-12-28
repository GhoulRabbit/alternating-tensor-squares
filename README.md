# Tensor squares of alternating groups and split staircase representations

Zirun Nie · Qiuzhen College, Tsinghua University · Version 1.0, 27 December 2026

[Paper](https://ghoulrabbit.github.io/alternating-tensor-squares/paper.pdf) · [Repository PDF](paper.pdf) · [Source](paper.tex) · [Checksums](SHA256SUMS)

We prove Slonim’s Conjecture 9.1 on split staircases. In every sufficiently large degree n, exp(Θ(√n)) irreducibles of the alternating group have universal symmetric square and miss exactly three constituents in their exterior square.



## Verification

Compile paper.tex with XeLaTeX until the references stabilize. The fonts are Times New Roman and TeX Gyre Termes Math. The paper gives mathematical proofs. This version does not include a Lean formalization.

Use Python 3.9 or later with the standard library and assertions enabled. Run `python check_small.py` for the character and interlacing tests at 3 ≤ m ≤ 11 in Lemma 5.1. See [check_small.py](check_small.py) and its [output](check_small.out). Run `python verify.py` for the integer parameter inequalities at 12 ≤ m ≤ 255 in Proposition 4.1. See [verify.py](verify.py) and its [output](verify.out). The paper proves the general argument, including the range m ≥ 256. This version has no Lean formalization.

## Problem and version links

[Zachary Slonim, The Saxl conjecture, §9.2, Conjecture 9.1, p. 10 (2026)](https://arxiv.org/pdf/2612.02906v2#page=10) · [Pak and Panova, Theorem 1.1](https://www.math.ucla.edu/~pak/papers/QBC23.pdf) · [OpenAI, original tensor square](https://github.com/openai/math/blob/main/preprints/A-Cyclic-Polytabloid-Proof-of-Saxls-Conjecture-September-24-2026/paper.pdf) · [Heide et al., Remark 1.3(3)](https://doi.org/10.1112/plms/pds062) · [chlee-0, existence theorem](https://github.com/chlee-0/hstz-alternating-groups/blob/4d2bf08feb6582f9ef614132b2c1c0cde49b1cf6/Statements.lean) · [Staircase flip eigenspaces](https://github.com/GhoulRabbit/refined-saxl-conjecture/blob/9d41a4ee4a1da4c86cbe928245535cc86b465393/paper.pdf) · [Bessenrodt and Bowman, Conjecture 10.3 for S_n](https://eprints.whiterose.ac.uk/id/eprint/195302/31/ALCO_2023_6_4_863_0.pdf#page=37) · [Paper page](https://ghoulrabbit.github.io/alternating-tensor-squares/) · [Version 1.0](https://github.com/GhoulRabbit/alternating-tensor-squares/tree/v1.0) · [Citation](CITATION.cff)

Do both squares and the mixed product of the split staircase contain every nontrivial irreducible representation of the alternating group? For m ≥ 3 put N = m(m+1)/2. The staircase Specht module of shape (m, m−1, …, 1) splits over A_N into U⁺ and U⁻. Slonim reported calculations through m = 10. Theorem 1.1 gives simultaneous occurrence in U⁺ ⊗ U⁺, U⁺ ⊗ U⁻ and U⁻ ⊗ U⁻ for every m ≥ 3. The trivial representation occurs only in the mixed product when m ≡ 2 (mod 4) and only in the two squares otherwise. Theorem 1.2 determines equality in the Pak–Panova bound. The staircase Kronecker coefficient exceeds the absolute character value on its principal hooks except for the row and column, where both sides are one. OpenAI’s tensor square theorem gives coverage by the union of the three supports. We separate two eigenspaces of a sign intertwiner by controlling intersections of diagrams after a row cut. A separate Lean development by chlee-0 proves the existence of a universal tensor square for every A_n with n ≥ 5, as conjectured by Heide, Saxl, Tiep and Zalesski. For n ≥ 16 it uses a Specht module that restricts irreducibly. Theorem 1.3 counts a more restrictive class. Let D_n count inequivalent irreducible complex representations of A_n whose symmetric square contains every irreducible and whose exterior square misses exactly the restrictions of (n), (n−1,1) and (n−2,2). Then log D_n = Θ(√n) as n tends to infinity. The construction shifts adjacent rows in pairs and retains a staircase below them. Bessenrodt and Bowman’s Conjecture 10.3 concerns the corresponding problem for S_n.

阶梯形表示限制到交错群后分成 U⁺ 和 U⁻。它们各自的张量平方与混合张量积是否都包含每一个非平凡不可约表示？记 N = m(m+1)/2。对所有 m ≥ 3，定理 1.1 证明 A_N 的三种乘积都满足这一要求，完整解决 Slonim 猜想 9.1。平凡表示在 m ≡ 2 (mod 4) 时只出现于混合乘积，其他情形只出现于两个平方。定理 1.2 给出等价结论，阶梯形的 Pak–Panova 下界仅在单行和单列时取等，此时两边都等于 1。定理 1.3 还对每个充分大的 n 给出 exp(Θ(√n)) 个互不等价的交错群 A_n 不可约表示。每一个的对称平方都包含全部不可约表示，外平方恰缺 (n)、(n−1,1)、(n−2,2) 在 A_n 上的限制。

Zirun Nie. Tensor squares of alternating groups and split staircase representations. Preprint, version 1.0, 27 December 2026. https://github.com/GhoulRabbit/alternating-tensor-squares/tree/v1.0
