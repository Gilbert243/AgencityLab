# Exact linear memory frontiers under contraction, storage, and limited-rank writing

**Internal candidate manuscript — not submitted, not a priority or physical-realization claim.** Scientific direction: Ir Gilbert BEMWIZ. Author list and affiliations are to be confirmed before dissemination. The nearest established results and limitations of access to literature are recorded in [the research dossier](README.md).

## Abstract

We study linear causal memory systems driven by independent standardized inputs and an additive disturbance chosen to maintain unit stationary noise covariance. The design variables are the state transition and writing matrices; the number of state coordinates and independent input channels, the transition operator norm, and stored signal variance are constrained. We characterize the attainable stationary signal spectra by a family of rank-dependent geometric decay inequalities. A concave spectral allocation problem then gives the exact maximum of the summed reduction in linear reconstruction mean-square error. Balanced geometric chains attain the finite-horizon optimum under a storage constraint; closed cycles attain the infinite-horizon optimum under simultaneous storage and writing-variance constraints. A finite-horizon result with both bounds is obtained when the dimension is at least the product of horizon and input dimension. These statements concern idealized, discrete, linear systems and do not establish energy savings or unrestricted physical realizability. A symmetric positive propagator can fail to attain the general frontier.

## 1. Introduction and scope

The short-term memory of linear recurrent systems is characterized through the covariance of their current state and its cross-covariance with prior inputs [1]. Shift registers, orthogonal recurrent dynamics and simple cyclic reservoirs are established architectures [1,2]. Fisher-information analyses provide other optimality results for specific signal amplification profiles [3]. Separately, the spectral decay of Lyapunov-equation solutions is an established topic [4,5]. The design question considered here is the maximum reconstructible linear signal when writing rank, contraction and total signal covariance are simultaneously limited. The mathematical tools and the achieving architectures are not claimed as new; the precise attainable frontier under the joint constraints is the candidate contribution. The thermal one-mode model of the preceding AgencityLab campaign is treated as established, not as a novelty claim. Full priority qualification remains incomplete.

## 2. Model

Let $n,m\ge1$, $0\le\alpha<1$, $s=\alpha^2$ and

$$x_t=A x_{t-1}+G u_t+\eta_t,\quad \|A\|_2\le\alpha.$$

Here $x_t\in\mathbb R^n$, $u_t\in\mathbb R^m$ is i.i.d. centered with covariance $I_m$, and $\eta_t$ is independent centered white noise with covariance $I_n-AA^\top$. The latter choice fixes the stationary noise covariance to $I_n$, as follows by telescoping. $A,G$ are constant; the readout uses only the current state, without an auxiliary history. We use budgets in normalized quadratic units, not bits or joules. Let

$$S=\sum_{j\ge0}A^j GG^\top(A^\top)^j,qquad S_H=\sum_{j=0}^{H-1}A^j GG^\top(A^\top)^j.$$

The signal covariance solves the unique stationary Stein equation $S=A S A^\top+GG^\top$. Define storage $Q=\mathrm{tr}(S)$ and writing variance $q=\mathrm{tr}(GG^\top)$. By linear regression, summing the relative MSE reductions over all input coordinates and delays $0,\dots,H-1$ yields

$$C_H=\mathrm{tr}[(I_n+S)^{-1}S_H],\qquad C_\infty=\sum_{i=1}^n f(\lambda_i(S)),\quad f(z)=z/(1+z).$$

This objective is not mutual information or Fisher information. Gaussianity of the input is not required for the linear regression calculations. The zero delay is included.

## 3. Exact feasible stationary spectra

**Theorem 1.** A sorted nonnegative $n$-vector $\lambda$ is attainable as the signal covariance spectrum if and only if

$$\lambda_{i+m}\le s\lambda_i,\qquad i\le n-m.\tag{1}$$

If $m\ge n$ there are no restrictions beyond ordering and nonnegativity. Moreover, the minimum writing variance for any such spectrum is $(1-s)\sum_i\lambda_i$.

*Proof.* The Stein equation is the sum of $A S A^\top$ and a positive semidefinite matrix of rank at most $m$. Eigenvalue interlacing implies $\lambda_{i+m}(S)\le\lambda_i(A S A^\top)$. The latter eigenvalue is the square of $\sigma_i(A S^{1/2})$, at most $s\lambda_i(S)$ by the singular-value product bound.

For sufficiency, take diagonal $D=\operatorname{diag}(\lambda)$ and a weighted shift $A_{i+m,i}=\sqrt{\lambda_{i+m}/\lambda_i}$ if $\lambda_i>0$ and the successor exists, zero otherwise. Take the first $m$ diagonal entries of $G$ equal to $\sqrt{\lambda_i}$, omitting indices beyond $n$, and set all remaining entries to zero. Then $\|A\|_2\le\sqrt s$ and $D=A D A^\top+GG^\top$. The trace equation also gives $q\ge(1-s)\mathrm{tr}D$.

For the equality case in the trace bound, partition the indices into chains modulo $m$. On a chain write its sorted eigenvalues as $\gamma_1,\dots,\gamma_L$. With $d_i=s\gamma_i$, we have $\gamma_i\ge d_i\ge\gamma_{i+1}$. Under strict interlacing and distinct $d_i$, the rank-one inverse eigenvalue formula

$$v_i^2=-\prod_k(d_i-\gamma_k)/\prod_{k\ne i}(d_i-d_k)$$

gives nonnegative entries. The characteristic polynomial of $\operatorname{diag}(d_i)+vv^\top$ agrees with $\prod_i(t-\gamma_i)$ by evaluation at the $d_i$: the difference has degree at most $L-1$. Degenerate cases with $0<s<1$ follow by adding $\varepsilon(s/2)^{i-1}$ to the $\gamma_i$ and taking a converging subsequence of the orthogonal diagonalizers and rank-one factors, whose norms are bounded by their trace. Thus, after orthogonal diagonalization, $D=s O D O^\top+GG^\top$ with one independent writing column on each chain. Assemble the chains, take $A=\alpha O$, and obtain $q=(1-s)Q$. For $s=0$ the feasible spectra have rank at most $m$ and $A=0$ gives equality. This argument is an application of classical interlacing and its inverse, not a claim of novelty in matrix analysis. $\square$

## 4. Solving the spectral allocation problem

Let $F(d,m,s,Q)$ maximize $\sum_i f(\lambda_i)$ over length-$d$ spectra satisfying (1) with fixed trace $Q$. We clamp $m$ to $d$ and let $L_j=1+\lfloor(d-j)/m\rfloor$, $Z_L=\sum_{k=0}^{L-1}s^k$. For $0<s<1$ and $Q>0$,

$$
F(d,m,s,Q)=
\max_{a_j\ge0,\,\sum_j Z_{L_j}a_j=Q}\;
\sum_{j=1}^m\sum_{k=0}^{L_j-1} f(a_j s^k).\tag{2}
$$

*Proof.* On one chain whose mass is $Q_j$, write its nonnegative ordered entries $y_0,\dots,y_{L-1}$ with $y_{k+1}\le s y_k$. The sequence $y_k/s^k$ is nonincreasing, so the weighted average over a prefix with weights $s^k$ is no less than the full weighted average. Consequently every prefix sum is at least the corresponding prefix sum of $Q_j(1,s,\dots,s^{L-1})/Z_L$. This geometric vector is majorized by every feasible chain with that mass. Strict concavity of $f$ gives the unique optimal chain for fixed mass. Relaxing the inter-chain order gives the right-hand side of (2), a strictly concave allocation in the chain masses. At the positive optimum the derivative with respect to mass,

$$h_L(a)=Z_L^{-1}\sum_{k=0}^{L-1} \frac{s^k}{(1+a s^k)^2},$$

takes the same value $\mu\in(0,1)$ for all chains. At zero mass the derivative is one, so no chain is unused if $Q>0$. The derivative is strictly decreasing for positive $a$. Equal-length chains therefore have equal amplitudes. For lengths $L$ and $L+1$, $h_{L+1}(a)>h_L(a)$ because the additional term increases the weighted average, while $h_{L+1}(a/s)<h_L(a)$ because its first term decreases that average and the remaining terms give exactly the short-chain average. Hence $a_{L}<a_{L+1}<a_L/s$. The geometric chains satisfy the required global ordering (decreasing within each level, and the largest next-level term below the smallest previous-level term), so the relaxed optimum is attainable. $\square$

The optimal amplitudes follow from at most two distinct scalar marginal functions and bisection on the common multiplier, followed by evaluation of the finite geometric sums. If $m$ divides $d$, every amplitude is $Q/(m Z_{d/m})$. If $s=0$, $F=mQ/(m+Q)$; if $Q=0$, $F=0$. In the unrestricted writing-rank case $m=d$, the optimum is Jensen's $d Q/(d+Q)$. If $m<d$, $s<1$ and $Q>0$, this Jensen value cannot be attained because isotropic covariance violates (1). The optimum is nondecreasing in $Q$.

## 5. Infinite and finite horizons

**Theorem 2.** Under caps $Q\le\bar Q$, $q\le\bar q$, the infinite-horizon optimum is

$$C_\infty^*=F(n,m,s,\min(\bar Q,\bar q/(1-s))).$$

*Proof.* The trace bound and Theorem 1 yield necessity. To attain (2) at the effective storage, close each optimal chain into a cycle of edge gain $\alpha$. Inject an independent input of variance $a_j(1-s^{L_j})$ at its first coordinate. The covariance of this cycle is diagonal with entries $a_j s^k$, since its first entry satisfies $a_j=s^{L_j}a_j+a_j(1-s^{L_j})$. The transition is $\alpha$ times an orthogonal matrix, so $q=(1-s)Q$. This explicitly attains both the score and the writing-variance bound. $\square$

**Theorem 3.** If only storage is bounded, the exact finite-horizon optimum is

$$C_H^*=F(\min(n,mH),m,s,\bar Q).$$

*Proof.* Since $S_H\preceq S$, inverse monotonicity gives $C_H\le\mathrm{tr}[(I+S_H)^{-1}S_H]$. We have $\mathrm{rank}(S_H)\le mH$ and $\mathrm{tr}(S_H)\le\bar Q$. Moreover $S_H\preceq A S_H A^\top+GG^\top$ by subtracting the final impulse covariance from that sum. The min-max argument in Theorem 1 therefore applies to $S_H$. Restrict to $d=\min(n,mH)$ coordinates of its spectrum including zeros. This proves the stated upper bound. Conversely, use the optimal geometric chains of length at most $\lceil d/m\rceil\le H$ as open shifts with injection variance $a_j$ at each head and zero transition out of each tail. Then $A^H=0$, $S=S_H$, and the bound is attained. $\square$

**Corollary.** Under both caps and $n\ge mH$, the exact finite-horizon optimum is $F(mH,m,s,\min(\bar Q,\bar q Z_H))$. In fact, summing trace bounds for each retained impulse gives $\mathrm{tr}(S_H)\le q Z_H$; the equal-amplitude chains of length $H$ attain equality with $Q=m a Z_H$, $q=m a$. When $n<mH$ and both caps bind the general finite-horizon attainment problem is not solved here. The cyclic and open-chain constructions must not be conflated.

## 6. Distinguishing abstract feasibility from reciprocal physics

Take $n=2,m=1$ and restrict $A$ to a real symmetric positive propagator with eigenvalues $a,c\in[\ell,\alpha]$, $0<\ell\le\alpha<1$. In its eigenbasis, $S_{11}=g_1^2/(1-a^2)$, $S_{22}=g_2^2/(1-c^2)$ and $S_{12}=g_1g_2/(1-ac)$. Therefore

$$\det S=S_{11}S_{22}((a-c)/(1-ac))^2
\le (Q^2/4)((\alpha-\ell)/(1-\alpha\ell))^2,$$

with equality at the extreme relaxation factors and equal diagonal entries. $C_\infty=(Q+2\det S)/(1+Q+\det S)$ increases with $\det S$ at fixed trace. At $\ell\downarrow0$ this upper bound on determinant is $Q^2s/4$, strictly below the general optimum $Q^2s/(1+s)^2$ for $0<s<1,Q>0$. This spectral obstruction is consistent with classical symmetric Gramian decay bounds [4]; its role is a control showing that a general mathematical optimum need not be realizable by reciprocal harmonic relaxation.

The idealized open shift is not an autonomous continuous-time ODE propagator of finite duration; reset and routing hardware may be required. A signed cyclic shift can be a proper rotation times uniform contraction, but implementing this rotation in a physical device may carry unmodeled cost or require broken reciprocity. In a quadratic-energy model $U=k_BT\|x\|^2/2$, $k_BTQ/2$ is mean excess stored energy, and one independent additive kick changes mean potential energy by $k_BTq/2$. Neither measures complete operating energy or dissipation, and the noise covariance condition does not imply detailed balance. No claim about universal thermodynamics, quantum systems, nonlinear memory, efficiency of hardware, or task-unrestricted memory follows.

## 7. Verification

The [reference program](verification.js) reproduces all checks with no dependencies and stores [raw JSON](resultats.json). A 150-step impulse sum and separate matrix inversion evaluate capacity for random feasible transitions and achieving cycles/shifts. The contraction is ensured by Frobenius normalization in random tests (not uniform coverage of all matrices). V8 executed 52,340 ordered grid partitions, of which 34,156 were feasible; 8,640 random capacity comparisons; 2,160 construction checks; and 52,728 reciprocal comparisons. Tolerance $10^{-8}$, zero violations. [Additional checks](verification-complements.js), [raw result](resultats-complements.json), verify 24,000 evaluations of the rank-one characteristic identity (strict cases) and 1,728 constructions for the joint finite-cap regime, without violations. These calculations are numerical tests of the formulas, not experimental observations.

For $n=8,s=0.5,Q=8$, the maximal infinite-horizon score for $m=1,2,4,8$ is respectively $2.70492753$, $3.51066499$, $3.88571429$, $4$. The unconstrained Jensen bound is $4$, and in the mathematical model each optimum requires writing variance $q=4$. No assertion that installing more independent writing channels is physically cost-free is made.

## 8. Qualification and limitations

The readout, networks that attain our bounds, spectral inequalities and optimization ingredients have clear antecedents [1–7]. White et al. use an isotropic innovation-noise model and exhibit the shift and orthogonal reservoirs, rather than jointly optimizing a fixed stationary noise covariance, trace and bounded writing rank. Ganguli et al. derive strong results for a different Fisher information objective and prescribed transient amplification. Penzl's symmetric spectral bound is a control, not a new finding. Earlier work on inverse topology design [6] is especially relevant; only its abstract, introduction and publisher excerpts were accessible. Frady et al. [7] optimize sequence coding with orthogonal dynamics and several forgetting mechanisms; only the abstract and targeted indexed excerpts were available. Detailed prior-art comparison, including the full versions of [6,7] and existing constrained Gramian synthesis results, is required before a priority claim. An independent contradiction-focused investigation checked the majorization, ordering, finite-horizon argument and reciprocal obstruction but found no exact equivalent of (2) in the examined literature. It did not establish global novelty.

The possible contribution is a specialized exact synthesis when the assumptions reflect a relevant memory task; it is not the invention of a delay line or a new physical law. To assess practical utility, compare real implementations at equal readout precision, write-channel costs, full storage energy, latency, preparation and maintenance budgets, including a conventional direct buffer. None was measured here.

## References

1. O. L. White, D. D. Lee, H. Sompolinsky. Short-Term Memory in Orthogonal Neural Networks. *Physical Review Letters* 92, 148102 (2004). [doi:10.1103/PhysRevLett.92.148102](https://doi.org/10.1103/PhysRevLett.92.148102). [Full text](https://arxiv.org/pdf/cond-mat/0402452).
2. A. Rodan, P. Tino. Simple Deterministically Constructed Cycle Reservoirs with Regular Jumps. [Author-hosted text](https://petertino.github.io/web/PAPERS/esn_jumps.pdf).
3. S. Ganguli, D. Huh, H. Sompolinsky. Memory traces in dynamical systems. *PNAS* 105, 18970 (2008). [doi:10.1073/pnas.0804451105](https://doi.org/10.1073/pnas.0804451105).
4. T. Penzl. Eigenvalue decay bounds for solutions of Lyapunov equations: the symmetric case (2000). [doi:10.1016/S0167-6911(00)00010-4](https://doi.org/10.1016/S0167-6911(00)00010-4).
5. B. Beckermann, A. Townsend. On the Singular Values of Matrices with Displacement Structure. *SIAM Journal on Matrix Analysis and Applications* 38 (2017). [doi:10.1137/16M1096426](https://doi.org/10.1137/16M1096426).
6. Q.-L. Ma, W.-B. Chen, J. Wei, Z. Yu. Direct model of memory properties and the linear reservoir topologies in echo state networks. *Applied Soft Computing* 22, 622–628 (2014). [doi:10.1016/j.asoc.2014.04.038](https://doi.org/10.1016/j.asoc.2014.04.038).
7. E. P. Frady, D. Kleyko, F. T. Sommer. A Theory of Sequence Indexing and Working Memory in Recurrent Neural Networks. *Neural Computation* 30, 1449–1513 (2018). [doi:10.1162/neco_a_01084](https://doi.org/10.1162/neco_a_01084).

**Internal scientific decision:** mathematically established under the stated model; originality of the combined optimum remains a specialized candidate, physical applicability unvalidated. Do not submit externally without explicit authorization and a completed priority review.
