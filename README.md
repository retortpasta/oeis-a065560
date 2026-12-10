# A missing logarithmic term in a first-hit conjecture

Yusuke Saito · 10 December 2026 · AI-assisted with OpenAI Codex · Unrefereed research note

[OEIS A065560](https://oeis.org/A065560) · [Paper](paper/main.pdf) · [LaTeX source](paper/main.tex) · [Verification program](verify.py) · [Collection](https://github.com/retortpasta/integer-sequence-proofs)

**日本語要約**　初めて床関数の比が一致する指数について、誤差が $o(\log n)$ という予想を反証。誤差を $\log n$ で割った値の下極限は $1/2$ 。全項での存在は未証明。

## Question and answer

For an integer $n\ge 2$, set $q=1+1/n$. Let $a(n)$ be the least integer $k$ for which

$$
\frac{\lfloor q^{k+1}\rfloor}{\lfloor q^k\rfloor}=q,
$$

and use $+\infty$ if the set is empty. The **formula** field of [OEIS A065560](https://oeis.org/A065560) conjectures $a(n)=n\log n+o(\log n)$. Throughout, logarithms are natural.

**Theorem.** This conjecture is false. In fact, with $F(x)=\log x/\log(1+1/x)$,

$$
a(n)\ge \lceil F(n)\rceil,\qquad
F(n)=n\log n+\tfrac12\log n+O((\log n)/n).
$$

Equality in the first bound holds for all but $O(X^{2/3})$ integers $2\le n\le X$. Consequently the limit inferior of $(a(n)-n\log n)/\log n$ is **exactly $1/2$**. The exceptional set estimate includes any hypothetical indices with no finite hit.

## 1. A lower bound that disproves the conjecture

At a hit, $n\lfloor q^{k+1}\rfloor=(n+1)\lfloor q^k\rfloor$. Coprimality forces $n$ to divide the positive denominator $\lfloor q^k\rfloor$. Thus $q^k\ge n$ and $k\ge F(n)$. The Taylor expansion

$$
\frac{1}{\log(1+u)}=u^{-1}+\tfrac12-\tfrac1{12}u+O(u^2)
$$

gives the displayed expansion. The normalized discrepancy is therefore bounded below by $1/2-O(1/n)$, already ruling out convergence to zero.

## 2. The first crossing and its possible failure

$F(n)$ cannot be integral, since $(n+1)^k=n^{k+1}$ is impossible for positive $k$. Write $K=\lceil F(n)\rceil$ and $\theta=F(n)-\lfloor F(n)\rfloor$. Then $q^K=(n+1)q^{-\theta}=n+e$ with $0<e<1$. Since $q^{K+1}=n+1+qe$, the crossing is a hit exactly when $e<1/q$. In case of failure,

$$
1-\frac1{(n+1)^2}\le q^{-\theta}
\le (1-\theta)+\theta/q=1-\frac{\theta}{n+1}.
$$

The upper bound is the chord bound for a convex exponential. Hence every failure has $0<\theta\le 1/(n+1)$. If the crossing fails, all later powers exceed $n+1$, so a later hit requires a denominator at least $2n$. This explains why the exceptions can be large.

## 3. Counting failures by integer determinants

On $[N,2N]$ for all sufficiently large $N$ we have

$$
\frac1{3N}\le F''(x)\le \frac2N.
$$

Indeed $1/\log(1+u)-1/u$ is analytic near zero with value $1/2$ there. Differentiating the resulting convergent expansion gives $F''(x)=1/x+O(1/x^2)$.

Partition the interval into intervals of length at most $H=N^{1/3}/2$. At every failure $s$ mark the integer point $(s,b_s)$ with $b_s=\lfloor F(s)\rfloor$, so $0<F(s)-b_s\le 1/N$. Take three marked abscissae $x<y<z$ in one interval. If $L$ interpolates $F$ linearly at $x,z$, the second derivative bounds give

$$
\frac{(y-x)(z-y)}{6N}\le L(y)-F(y)\le\frac{(y-x)(z-y)}N.
$$

This follows by comparison with quadratics having those constant second derivatives. Replacing $F$ by $b$ at the three arguments changes the interpolation gap by at most $1/N$, as all rounding errors have the same sign. Thus the integer

$$
D=(z-y)b_x+(y-x)b_z-(z-x)b_y
$$

has $|D|\le H(H^2+1)/N<1$ and must vanish. The lower bound on the gap then yields $(y-x)(z-y)\le 6$. Seven marked abscissae are impossible, as the first, fourth and seventh would give a product at least nine. This leaves at most six per interval, or $O(N^{2/3})$ on the dyadic block. Summing over dyadic blocks proves the estimate. Outside these exceptions $a(n)=K=F(n)+O(1)$, proving the limit inferior.

## Scope and checks

- The target is the little-$o$ formula in [A065560, internal record](https://oeis.org/A065560/internal), an entry by Benoit Cloitre dated 29 November 2001. A different inequality involving the $n$-th prime was refuted by Paolo Xausa in 2025. That inequality plays no role here.
- [A031435](https://oeis.org/A031435) records a related approximation that already suggests the $1/2$ correction. The argument presented here concerns the first **ratio hit** and the size of the exceptional set. A search on 10 December 2026 for the sequence identifier, its asymptotic formula and related proofs found no matching treatment of the latter estimate. No claim of priority is made.
- Finiteness at every index and infinitude of the exceptional set remain outside this argument.
- Run `python3 -I -B verify.py` with standard Python 3. An exact scan of the defining ratio and an independent integer binary search check every $n=2,\ldots,300$. The triples $(n,K,a(n))$ at failures are $(12,32,40)$, $(108,509,975)$ and $(266,1489,1673)$. The proof above does not depend on the scan.
