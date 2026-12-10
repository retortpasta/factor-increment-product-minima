# Proof of exhaustiveness

Write the factors as a nondecreasing list of integers at least 2. This is in bijection with unordered factorizations, including lists with repeated factors. Let the current ordinary and incremented products be `n` and `s`. Fix a published feasible upper bound `U` for the minimum. Every competing product is at most `U`, so enumerating *all* solutions up to and including it settles global minimality. Factor 1 is excluded: allowing it would define a different problem.

## Fixed length

A solution of length `r` has product at least `2^r` and multiplier at most `(3/2)^r`. Try all lengths satisfying both necessary bounds. If `k` factors remain and the next equals `a`, all subsequent factors are at least `a`. Their total product including `a` is at least `a^k`, and their total ratio is at most `((a+1)/a)^k`. Hence require

    n a^k ≤ U,               s (a+1)^k ≥ K n a^k.

As `a` increases, the first left-hand side increases and the ratio `(a+1)/a` decreases, so the first failure ends the loop. With at least two factors left, choosing `a` must leave the ratio strictly below target: `s(a+1) < K n a`. Every remaining factor has ratio greater than one. Branch over every surviving `a`, keeping it as the inclusive lower bound on the following one.

With one factor left its only possible value is `s/(Kn-s)`, obtained by solving `s(a+1)=Kna`. Accept it only for a positive denominator, exact division, the ordering condition and final product bound. Induction on the remaining length proves that the recursion reaches all and only feasible lists. Solutions of different lengths cannot coincide.

## Variable length

The second search starts with budget `U` and target ratio `p/q=K/1`, always keeping `p>q`. At each node let `b` be the integer product budget and `m` the least permitted factor. Test the single-factor completion `q/(p-q)` directly. For any longer completion starting with `a`, it is necessary that `a≥m` and `a²≤b`. The total number of remaining factors is at most the greatest integer `h` with `a^h≤b`, computed by integer division. No sequence beginning with `a` can reach a ratio exceeding `((a+1)/a)^h`. This upper bound is nonincreasing as `a` increases because both the base and the integer exponent are nonincreasing and the base is greater than one. If it is below `p/q`, stop the loop. Otherwise, visit the residual problem with budget `floor(b/a)`, minimum `a`, and target `pa/[q(a+1)]` if that target exceeds one. Floor division is exact for this integer budget condition. Every extension has a unique first factor, and the budget decreases at each visit, proving exhaustiveness and termination.

## Outputs

| K | Fixed-length nodes | Variable-length nodes | Solutions with product strictly below bound | Solutions at bound |
|---:|---:|---:|---:|---:|
|2012|1,057,594|957,058|0|1|
|2013|17,022|13,220|0|2|
|2014|60,685|51,000|0|1|
|2015|20,984|16,526|0|1|
|2016|454|188|0|1|
|2017|64,738|54,594|0|1|

A node is an entry to the respective recursive routine. Full witness lists are in `data.json`. Each verifier checks that the ordinary product equals the indicated bound and that the incremented product is exactly `K` times larger. The separate unrestricted small-cap test searches all multisets, with no ratio-based pruning.

## A finite starting bound for other integer multipliers

For any integer `K ≥ 2`, a feasible input is the multiset `[2,3]` followed by all integers from 2 through `K-1` (empty for `K=2`). The first two entries contribute a ratio of 2 and the remaining ratios telescope to `K/2`. Hence `6 (K-1)!` is always a valid initial product cap. Either search can thus be used as a terminating exact algorithm for any such multiplier, although this generic cap can be impractically large. This elementary feasibility observation is not a novelty claim.
