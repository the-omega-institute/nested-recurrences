# Prefix averaging retains ternary phase

[Campbell's recurrence](README.md) · [Research status](../STATUS.md)

**Status: written corollary of the proved explicit formula.** This note uses the
variable-depth recurrence proposed by John M. Campbell and Theorem 1 of the
[unsigned proof](note.tex). It does not alter that proof or claim a separate
solution of Cloitre's problem.

## Exact threshold counts

Write $A=\{n\ge1:2b(n)<n\}$ and let $s=3^k$, $k\ge0$. On every
complete ternary block $[3s,9s)$, membership in $A$ is exactly the odd
integers with $4s<n<6s$. In particular there are precisely $s$
members among $6s$ integers: the complete-block proportion is $1/6$.

Indeed, for even $n$ on its own scale $[2t,6t)$, both $n-t$ and
$3t$ are at least $n/2$. For odd $n\in[3s,9s)$, the formula
$b(n)=\max(2s,n-3s)$ gives $2b(n)<n$ precisely when $n>4s$ and
$n<6s$. Neither $n=1$ nor $n=2$ belongs. The endpoints $4s,6s$
are even, so there are exactly $s$ intervening odd integers.

Let $C(N)=|A\cap[1,N)|$. For $3s\le N<9s$, earlier complete blocks
contribute $(s-1)/2$; the current block contributes exactly the number of
odd integers in $(4s,\min(N,6s))$. Hence

$$
C(3s)=C(4s)=(s-1)/2,\qquad C(6s)=(3s-1)/2.
$$

(The number of odd integers in the partial interval differs from half its
length by at most one.) For any $N/s\to a\in[3,9]$,

$$
\frac{C(N)}{N-1}\longrightarrow
\frac{1+\max(0,\min(a-4,2))}{2a}.
$$

This phase function decreases on $[3,4]$, increases on $[4,6]$, and
decreases on $[6,9]$. It has minimum $1/8$ and maximum $1/4$, attained
along integer cutoff sequences $N=4s$ and $N=6s$. Thus the lower and
upper natural densities of $A$ are $1/8$ and $1/4$, respectively.
Block averaging masks a persistent dependence on cutoff phase.

## The phase-dependent limit law

On $[3s,9s)$, let $t=n/s$. The even and odd ratio profiles are

$$
 E(t)=\begin{cases}1-1/t&3\le t\le4\\3/t&4\le t\le6\\1-3/t&6\le t\le9,\end{cases}
 \qquad
 O(t)=\begin{cases}2/t&3\le t\le5\\1-3/t&5\le t\le9.\end{cases}
$$

These agree at their respective breakpoints. For $3\le a\le9$, define
the finite measure $L_a$ as the sum of the pushforwards of Lebesgue measure
on $[3,a]$ by $E$ and $O$. Along any cutoff with $N/s\to a$ the
empirical probability law of $b(n)/n$, $1\le n<N$, converges weakly to

$$
\mu_a=\frac{L_9/4+L_a/2}{a}.
$$

For each bounded continuous test function, the even and odd Riemann sums on
the current partial block converge after scaling by $s$ to half the
integrals against $L_a$. A block at scale $s/3^j$, $j\ge1$, contributes
scaled measure $3^{-j}L_9/2$ in the limit. Finite sums converge term by term,
and the remaining small-scale tail is uniformly bounded by its geometric mass.
Summing $\sum_{j\ge1}3^{-j}=1/2$ gives the stated expression after dividing
by $N-1\sim as$. Initial terms have vanishing mass. Its total mass is
$(12/4+2(a-3)/2)/a=1$; all phases are attainable, using cutoffs approaching
$9s$ from below at the upper endpoint. Neither profile is constant on a
nonzero interval, so these measures are atomless. The distinct threshold
densities at phases 4 and 6 prove genuine nonuniqueness of the weak limits.

The proof relies on the established closed form only. Independently of
the closed form, exact integer recursive evaluation with cycle skipping
through 177146 checked threshold membership and ten scale-cutoff identities;
direct literal iteration through 2048 corroborated the recurrence. These
finite checks corroborate the written argument; no Lean formalization or
external open-conjecture claim is made. The existing
[verification programs](README.md#optional-computational-checks) provide
larger independent checks of the closed form.
