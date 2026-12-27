# Static protection, reassignment at query deadlines, and decision-theoretic dominance in heterogeneous binary retention

Research direction: Gilbert BEMWIZ. Internal theoretical preprint candidate, 27 December 2026. Not submitted, not peer reviewed. The international priority of the exact channel result remains unestablished.

## Abstract

Consider a fixed vector of binary symbols retained in independent symmetric two-state memory cells. A fixed number of cells have lower flip rates than the remaining cells. We ask whether time-dependent reassignment of the protected cells can improve a computational decision at a prescribed reading time. We establish a finite-time result independent of the input prior, the target function and the finite action space: every exogenous reassignment schedule is Blackwell dominated by a revealed randomized static placement. Consequently, for each fixed scalar expected utility there exists a deterministic static placement that performs at least as well as the schedule, even granting ideal costless reassignment. The proof is an explicit stochastic degradation identity along exchanges on the hypersimplex of protection durations. For an additive objective over known query deadlines, with each decoder restricted to the contemporaneous reading and no feedback, an optimum exists with static placements between consecutive deadlines; a two-bit instance shows that changing placement at a deadline can strictly improve performance over a single static placement. Simultaneous worst-case requirements and access to prior readouts are different contracts. The findings are mathematical properties of a conditional retention model, not empirical claims about energy or devices.

**Keywords:** heterogeneous memory; symmetric binary channels; statistical decision theory; reassignment; Blackwell order; resource allocation; retention.

## 1. Motivation and relationship to existing knowledge

Memory systems can contain regions with different retention reliability. Deciding which information receives the stronger region is a familiar engineering problem in unequal error protection. The specific question here is whether allocating limited strong memory across time can improve what can be inferred from a final read, without new information, encoding, refresh or feedback. A distinction between one terminal decision and several temporally separated decisions is operationally important: if reassignment cannot help a terminal utility in an idealized model, expensive relocations should not be justified by that utility alone. Conversely, unconditional rules against changing placement are invalid with successive queries or multiple individual requirements.

Comparison of statistical experiments is classical. Blackwell [1,2] characterizes informativeness by action risks and stochastic degradation; we use that machinery rather than claim it as new. Pairwise rounding on fixed-sum allocation polytopes is also classical [3]; the channel identity below supplies the premise specific to independent symmetric retention. The usual Fourier description of noise on binary strings, static reliability allocation and quadratic knapsack formulations for restricted parities are classical comparators, documented in the accompanying investigations. We do not claim a faster general combinatorial solver or a new unequal-error correction code. Our contribution to be qualified is the exact reduction of the continuous-time allocation problem, for all finite terminal decisions, to static placement and the precise failure/extension across deadlines. A direct equivalent published theorem has not been verified in the targeted search at the time of this internal draft. Absence of such a match is not proof of priority. The earlier physical memory result P1, a noisy linear reservoir specialization of White, Lee and Sompolinsky, is not reopened.

## 2. Retention and decision model

Fix $n$ native binary symbols, represented by signs $X=(X_1,\ldots,X_n)\in\{-1,+1\}^n$, with an arbitrary joint prior $\pi$. Exactly $k\in\{0,\ldots,n\}$ positions receive the strong cell class at each time. Its flip rate is $\lambda_s$ and the weak rate $\lambda_w$, both in reciprocal time units, with $0\le\lambda_s\le\lambda_w<\infty$. If physical cells are moved, the model assumes an ideal permutation or reassignment that preserves each current, possibly corrupted bit and its identity, produces no new evidence, and adds no errors or energy cost. We may use a time-dependent assignment $S(t)\subseteq[n]$, $|S(t)|=k$, independent of the stored data and all realized errors. The initial placement is freely chosen. No readout during retention may feed into later decisions or storage. No error correction, redundancy, recoding, write/refresh or side information is admitted by this contract.

The total strong residence for position $i$ is $h_i=\int_0^T \mathbf{1}_{i\in S(t)}dt$. A homogeneous symmetric two-state Markov jump process has autocorrelation $e^{-2\lambda t}$ over a duration $t$. With piecewise or measurable deterministic assignment, time-dependent flip rate integration gives
$$
\rho_i(h_i)=\exp[-2\lambda_wT+2(\lambda_w-\lambda_s)h_i].
$$
Conditional on $X=x$, the final read $Y$ is a product of binary symmetric channels:
$$
K_h(y\mid x)=2^{-n}\prod_{i=1}^n(1+\rho_i(h_i)x_i y_i).
$$
The stated noise independence is conditional on the known schedule. A deterministic reassignment only changes the residence vector, not the order of its intervals. The domain
$$
\mathcal H_{k,T}=\{h\in[0,T]^n:\sum_i h_i=kT\}
$$
is the convex hull of the vectors with exactly $k$ coordinates equal to $T$ and the rest zero. Indeed, any nonvertex has at least two fractional coordinates, along whose exchange direction it can be represented as a convex combination of endpoints with fewer fractional coordinates. Conversely each convex combination of such vertices is achievable by a piecewise constant assignment over appropriately scaled times. A vertex represents one static placement. When $T=0$, $k=0$, $k=n$, or rates coincide, the corresponding assertions are immediate.

Let $\mathcal D$ be any finite decision set and $u(d,x)$ any finite real utility. The maximal terminal expected utility is
$$
V_{\pi,u}(h)=\sum_{y\in\{-1,+1\}^n}\max_{d\in\mathcal D}\sum_x\pi(x)K_h(y\mid x)u(d,x).
$$
This includes exact recovery of any finite-valued function with 0–1 payoff, asymmetric mistakes, decisions based on correlated inputs, and weighted sums of separate task utilities when the decision set is a product. It excludes a guarantee required separately for each task or realization unless converted to a justified scalar objective.

## 3. An exchange domination identity

**Lemma 1.** Fix the other durations and vary $h_i,h_j$ in opposite directions while keeping their sum fixed. For any interior point, its product BSC experiment is a stochastic degradation of a mixture of the two extreme experiments with the mixture index revealed. The mixture and degradation do not depend on the input state or utility.

*Proof.* Write $z=2(\lambda_w-\lambda_s)\delta$ for the dimensionless displacement from the interior point in the exchange, so $\rho_i(z)=r_i e^z$ and $\rho_j(z)=r_j e^{-z}$, where $r_i,r_j$ denote the correlations at the interior point. Let endpoints be $-a$ and $d$, $a,d>0$. Use the first endpoint with probability
$$
\theta=\frac{\sinh d}{\sinh a+\sinh d},
$$
otherwise the second. The two averaged marginal correlation multipliers coincide:
$$
c=\theta e^{-a}+(1-\theta)e^d
 =\theta e^a+(1-\theta)e^{-d}
 =\frac{\sinh(a+d)}{\sinh a+\sinh d}\ge 1.
$$
At either endpoint the product of the two correlations is $r_i r_j$. Fix any input signs. The joint distribution of the two output signs has therefore, after forgetting the mixture index, marginal coefficients $cr_i,cr_j$ and joint coefficient $r_i r_j$ when expressed in error signs $x_iY_i,x_jY_j$. Independently of all inputs and readouts, flip *both* output signs with probability $(1-1/c)/2$. This multiplies each marginal coefficient by $1/c$ while preserving their product moment. A distribution on a sign pair is specified by these three moments; the resulting coefficients are exactly $r_i,r_j,r_ir_j$, those of the independent interior pair. All other output coordinates are unaffected and have the same conditional distributions at both endpoints. Hence the entire degraded conditional channel is $K_h$, not merely a channel with the same average error. The operation requires no information about $X$. If an endpoint is the interior point, or rates are equal, use the identity degradation. ∎

This mixture is not in general the usual affine convex interpolation of $h_i$: the hyperbolic weight is dictated by the exponential correlations. It is the explicit two-coordinate degradation that enables the decision-theoretic reduction.

**Theorem 1 (static domination).** For any feasible deterministic exogenous schedule, there is a randomized static placement, independent of $X$ and chosen before retention, such that the experiment comprising its placement label and its final read Blackwell dominates the final read of the schedule. In particular,
$$
\max_{h\in\mathcal H_{k,T}} V_{\pi,u}(h)=
\max_{S\subseteq[n],\ |S|=k}V_{\pi,u}(T\mathbf{1}_S)
$$
for every prior and utility as above.

*Proof.* If $h$ is not a vertex, pick two fractional coordinates, and apply Lemma 1 using the maximal feasible exchange interval. Each endpoint has at least one fewer fractional coordinate. Recursively choose endpoints using the lemma until a vertex is reached. Every path has at most $n-1$ exchange steps (at least two fractional entries remain until they disappear because the sum is an integer multiple of $T$). The constructed random distribution of vertices depends only on the durations, rate difference and choice of exchange, never on $X,\pi$ or $u$. Reveal the path/placement label to the reader; conditional on the leaf label sample the final channel of that static placement. Successively apply the stochastic degradations along the sampled path in reverse order. At every internal node the transformed child channels have the corresponding endpoint distributions; mixing then yields the parent channel by Lemma 1. This constructs the original channel as a stochastic transformation of the labeled static experiment. Revealing the vertex alone is sufficient: if several paths lead to the same vertex, the path can be sampled conditionally from its known, input-independent law. Therefore every decision achievable by the moving placement is achievable in expected utility by the labeled mixture. For fixed utility the mixture's optimal value is the weighted average of the optimal vertex values, which cannot exceed their maximum. The reverse inequality holds because static placements are feasible. ∎

Note that no *single* static placement is claimed to dominate the moving experiment for all utilities at once. The mixture distribution is independent of the task, but the optimizing deterministic placement may depend on the task. The theorem removes an infinite-dimensional schedule search; computing the best static placement can still require examining $\binom{n}{k}$ options.

## 4. Exchange convexity and several known deadlines

A direct argument supplies the convexity needed for an additive multi-deadline objective. For fixed $i,j$, condition on all output signs except these two. An unnormalized action payoff from the inner sum in $V$ has form, with real constants depending on the action and other coordinates,
$$
A_l+D_l y_i y_j+B_l e^z y_i+C_l e^{-z}y_j.
$$
For fixed parity $\eta=y_i y_j\in\{-1,+1\}$, the two possible sign pairs yield values $a_l\pm v_l(z)$ with $a_l=A_l+\eta D_l$ and $v_l(z)=B_l e^z+\eta C_l e^{-z}$. Then
$$
\max_l(a_l+v_l)+\max_m(a_m-v_m)
=\max_{l,m}[a_l+a_m+|v_l-v_m|].
$$
This follows by interchanging $l,m$. Every term inside the maximum is convex in $z$: $|p e^z+q e^{-z}|$ has second derivative equal to itself wherever nonzero, and any zero where the sign changes gives a nonnegative jump of the first derivative. The function identically zero is also convex. Summing over parity and the other outputs proves convexity along each exchange. This confirms static optimality independently of the degradation proof.

Now let $0=t_0<t_1<\cdots<t_L$, and let each decision at $t_j$ have its own prior (consistent with the fixed input ensemble, or treated as a specified task weighting) and utility evaluated on $X$ using **only the contemporaneous reading $Y(t_j)$**, not stored earlier readouts. The schedule remains prescribed before observing data or faults; the objective is a sum of individual expected utilities with nonnegative weights. For interval $q$, set $h_i^{(q)}=\int_{t_{q-1}}^{t_q}\mathbf1_{i\in S(t)}dt$. Each vector lies in $\mathcal H_{k,t_q-t_{q-1}}$. At deadline $t_j$, the correlations use the cumulative residence $\sum_{q\le j}h_i^{(q)}$. Changing two durations in one interval by opposite amounts leaves earlier terms unchanged and makes every later expected utility exchange-convex by the same four-sign argument. The sum is exchange-convex as well. Rounding every interval to one of its vertices without decreasing the objective is therefore possible. This establishes:

**Theorem 2 (deadline reduction).** Under the additive, contemporaneous-only, no-feedback contract, there exists an optimal preprogrammed assignment that is constant between deadlines. Such an optimum may change assignment at deadlines.

It does not follow that the rounded schedule minimizes transition costs, latency or energy. With a switching penalty, rounding can change the penalty and requires a new analysis. Nor does the theorem establish Blackwell equivalence for the entire joint readout sequence: temporal correlations between readings and decisions with memory are explicitly excluded.

## 5. Separations, counterexamples and conditions

### 5.1 Two deadlines: strict advantage of reassignment

Let $n=2,k=1$, equal time intervals $\Delta$, independent uniform bits, first task recover $X_1$ at time $\Delta$, second task recover $X_2$ at $2\Delta$. Write $s=e^{-2\lambda_s\Delta}$, $r=e^{-2\lambda_w\Delta}$, $0<r<s\le1$. A bit with correlation $q$ has optimal success probability $(1+q)/2$. Protecting bit 1 throughout gives mean accuracy $(2+s+r^2)/4$; protecting bit 2 throughout gives $(2+r+s^2)/4$; protect bit 1 in the first interval and bit 2 in the second gives $(2+s+rs)/4$. The improvement in correlation sums over the two static cases is respectively $r(s-r)>0$ and $(1-s)(s-r)>0$ for $s<1$. With $s=0.8,r=0.2$, the optimal deadline-switched value is $0.74$, versus $0.71$ for either static placement. The fourth extreme schedule is no better, and Theorem 2 rules out a fractional interval advantage. This is a probability calculation, not a measurement. For $s=1$, one comparison is a tie; no unconditional strict improvement asserted.

### 5.2 Simultaneous reliability mandates: failure of deterministic static improvement

At a single deadline let the two tasks require separate guarantees for recovering each bit. Static placement gives correlations $(s,r)$ or $(r,s)$ for rates over the full horizon. Equal split yields both correlations $\sqrt{sr}>r$. A deterministic time split therefore strictly improves the minimum of the two per-task correlations compared with all deterministic static placements. A revealed randomized static placement may improve an *average-over-randomization* minimum, but does not ensure that both tasks get the stronger guarantee in each execution. This is not a violation of Theorem 1: the scalar utility fixed before optimization is not the minimum of different task risks taken after computing those risks. The order of averaging and taking a minimum changes the contract.

### 5.3 Topology and costs

For uniformly distributed independent $X$ and a uniformly requested parity on an edge of a simple graph, native readout correctness is governed by products of the two retained correlations on that edge. With fixed $k$, the placement objective reduces to a weighted sum of vertex degrees and number of protected internal edges (see axe-organisation). This is a quadratic knapsack specialization, not a new complexity result. On $K_{2,3}$ with two strong positions it predicts a transition from both high-degree vertices to one vertex in each side when $e^{2T(\lambda_w-\lambda_s)}=2$. The terminal theorem means that, although the best placement changes with the target horizon, intermediate shuffling cannot outperform the best placement chosen for that horizon.

A nonnegative relocation cost cannot create a benefit for terminal reassignment if initial placement is freely chosen, static placements have the same baseline cost, and utility penalizes only relocations in a compatible unit. Fixed initial allocation, unequal baseline costs, wear, power caps, correlated faults, changes in task/requirements during retention, feedback, write/refresh and coding are outside this statement. Heterogeneous error mechanisms other than independent symmetric flips may not have the identity of Lemma 1.

## 6. Reproduction and numerical scope

The accompanying organization and independent counter-expertise directories hold the fuller tests. The coordinator additionally performed direct marginalization of $K_h$ rather than evaluating the exchange formula: all 256 Boolean functions on three bits, 4 rate pairs, $k=1,2$, integer duration vectors summing to $kT$, $T=6$, 57,344 decisions compared with all static vertices; zero counterexamples (largest numerical excess $1.11\times10^{-16}$). Another 2,800 comparisons used seeded arbitrary correlated priors; 6,300 used 300 seeded decision problems with 2–6 actions and arbitrary real utility matrices and priors, $T=5$. Zero counterexamples; maximum numerical excess $2.22\times10^{-16}$. Exact code and raw JSON are stored alongside this manuscript. These finite calculations support implementation and exercise nonuniform/correlated cases; the continuous result follows from the proof, not the grid. They do not estimate real flip rates.

A laboratory falsification would require calibrated independent symmetric flip processes, matched cells, fixed native assignments without refresh, controlled time under each class, and complete measurement of read/write/permutation costs and induced correlations. Check independently measured rates and two-coordinate noise before comparing final decision quality on held-out trials. If no common rate model accounts for the measured correlation products or transitions add errors, the model is not applicable, rather than automatically falsified as mathematics. To discriminate the ideal prediction, compare all feasible static placements and moving schedules at fixed task/time, with adequate uncertainty on observed decision accuracy; compare the two-deadline case separately. No device experiment, joule measurement or claim of actual resource saving is made here.

## 7. Discussion and conclusion

Before this work, the Blackwell criterion and rounding methodology already characterized when one experiment permits the other's decisions and when convex exchange objectives can attain an integral optimum. Our precise result makes those tools explicit for time allocation of heterogeneous independent binary retention: the identity in Lemma 1 yields a task-independent stochastic reduction to labeled static experiments. For an assigned terminal utility, dynamic relocation need not be part of the design search under the stated contract. For known separate deadlines only the deadline intervals need be considered, not arbitrary intra-interval changes. The two-deadline and per-task guarantee examples show why a more general assertion would be wrong. If the exact channel result is not already in the literature, it offers a specialized design principle with an informational explanation, not a universal physical law. Without it one would need to establish the reduction for the particular task, or leave temporal placement in the optimization domain. No demonstrated improvement over every modern memory architecture, no physical validation and no certified publication priority are claimed.

### References (classical machinery and comparator)
1. D. Blackwell, *Comparison of Experiments*, Proceedings of the Second Berkeley Symposium on Mathematical Statistics and Probability, 1951, pp. 93–102. [Primary text](https://digicoll.lib.berkeley.edu/record/112749/files/math_s2_article-08.pdf), especially Theorems 4 and 6.
2. D. Blackwell, *Equivalent Comparisons of Experiments*, Annals of Mathematical Statistics 24(2), 265–272, 1953. [DOI](https://doi.org/10.1214/aoms/1177729032). Official metadata checked; full text retrieval through Project Euclid did not expose the article in the search interface; the full 1951 predecessor was available.
3. A. A. Ageev and M. I. Sviridenko, *Pipage Rounding: A New Method of Constructing Algorithms with Proven Performance Guarantee*, Journal of Combinatorial Optimization 8, 307–328, 2004. [Primary text](https://www.cs.toronto.edu/tss/files/papers/Ageev-Sviridenko2004_Article_PipageRoundingANewMethodOfCons.pdf), pp. 322–323 for the endpoint and convexity step. This does not establish the BSC identity.
4. J. Rauh et al., *Coarse-Graining and the Blackwell Order*, Entropy 19(10), 527, 2017. [Primary text](https://doi.org/10.3390/e19100527), Theorem 1 read by independent reviewer; the channel post-processing order is classical.
5. E. Mossel, *Gaussian bounds for noise correlation of functions*, Geometric and Functional Analysis, 2010. [DOI](https://doi.org/10.1007/s00039-010-0047-x). The independent reviewer examined §1.2 and Theorem 1.1; posterior prediction is classical, but its sampling and extremal-function problem is different.
6. See the [organization investigation](../axe-organisation/RAPPORT.md) and [independent counter-expertise](../contre-expertise/CONTRE-EXPERTISE.md) for the qualified prior-art search, exact QKP relationship and experimental artifacts. The manuscript remains internal pending independent editorial review and a more exhaustive priority check.
