# The Coordination Gap
## Why atomic settlement alone is not enough for capital-efficient markets on Canton

*An exploratory research note | November 2026*

On October 28, [DTCC launched its Tokenization Service](https://www.dtcc.com/press-releases/2026/dtcc-tokenization-service-goes-live) on two networks: Canton and its private Besu network. The launch was significant, but two items further down the [roadmap](https://www.dtcc.com/products-and-services/digital-assets/tokenization) deserve just as much attention: digital cash and on-chain netting.

Why would a financial market that can settle transactions atomically still need netting?

Consider an institution that has enough assets to meet its obligations in aggregate, but not enough available cash to pay each counterparty independently. Moving those obligations onto a programmable ledger does not remove that funding constraint. The way payments are coordinated matters as much as the way they are executed.

This is what I call **the coordination gap**: the difference between being able to execute a chosen settlement atomically and being able to find and authorize a settlement arrangement that makes efficient use of available liquidity.

To explore that distinction, this study compares three settlement mechanisms across 1,600 synthetic scenario-settings. The results suggest that the value of coordination depends heavily on the amount of available cash, the structure of obligations and which institutions can participate.

## 01 — Three institutions, $30 million in obligations, no available cash

Imagine three institutions: A owes B $10 million, B owes C $10 million, and C owes A $10 million. Assume the claims are due, denominated in the same settlement asset, legally eligible for netting, and that each institution has zero available cash.

Under independent gross settlement, none can initiate its payment. Under a legally effective, authorized multilateral arrangement, all three claims can be discharged against one another: the net cash position of each institution is zero.

Not a single dollar of new cash has been introduced. What changes is the way the obligations are discharged. This is an illustration of netting, not a claim that the three gross token transfers could execute without funding.

This trade-off is familiar in financial infrastructure. The [IMF's October 2026 Global Financial Stability Report](https://www.elibrary.imf.org/abstract/book/9798229055673/CH003.xml) discusses how faster settlement can reduce opportunities for netting. [Project Ubin](https://www.mas.gov.sg/schemes-and-initiatives/Project-Ubin) explored decentralized liquidity-saving mechanisms as early as 2017, and academic work has examined [privacy-preserving netting](https://experts.illinois.edu/en/publications/short-paper-privacy-preserving-decentralized-netting/). A [Canton-specific October 2026 engineering note](https://maciejlewandowski.dev/blog/canton-settlement-timing/) also discusses the funding implications of choosing gross versus net settlement.

The contribution here is narrower: a controlled, reproducible comparison of how far different coordination mechanisms can go under identical constraints, and what those results might mean for applications on Canton.

## 02 — How the experiment works

The model represents six hypothetical financial institutions connected by twelve directed cash obligations. Each obligation has an integer value between 5 and 20 arbitrary cash units. Obligations are indivisible; no credit, new cash, fees, collateral, securities, deadlines or defaults are modeled.

Two network designs are generated with 100 deterministic seeds each:

- **Cycle-enriched:** two balanced three-party payment cycles and six additional random obligations.
- **Random:** twelve randomly generated obligations, with no deliberately planted cycles.

Each network is evaluated at four equal starting cash balances per institution (0, 5, 15 and 30 units) and under two eligibility conditions: all institutions available, or one institution unavailable and all obligations touching it excluded. This yields 200 graphs and 1,600 scenario-settings, not 1,600 independent graphs.

Every mechanism has complete knowledge of the same eligible obligations and balances. The experiment therefore isolates differences in permissible settlement batches; it does not compare private discovery algorithms. Three mechanisms are compared:

- **Gross settlement:** an optimal sequence of individually funded whole payments, allowing incoming cash to fund later payments.
- **Bilateral netting:** an optimal sequence of batches confined to a single counterparty pair, also allowing cash reuse.
- **Multilateral netting:** the maximum feasible value of any subset of eligible obligations, assuming enforceable netting and sufficient authorization to discharge the selected obligations together.

For a subset S of obligations, each institution's resulting balance must satisfy:

`starting cash + incoming obligations in S − outgoing obligations in S ≥ 0`

The objective is to maximize the total original obligation value discharged, not the cash transferred. Gross and bilateral policies are solved by exact reachability over subsets; every intermediate batch must leave nonnegative balances. Multilateral netting enumerates all subsets and checks final feasibility. Because the universe of obligations is fixed, the resulting cash balances depend only on the discharged subset, not the order used to reach it.

The main metric is the mean per-network percentage of original obligation value discharged. The model also reports eligible-value coverage. These are equally weighted network-level averages, not aggregate value-weighted market estimates.

The initial greedy baselines were replaced with exact scheduling to avoid giving multilateral optimization an unfair comparison. Recursive cross-checks on smaller cases and the original exhaustive multilateral implementation agree with the revised solver.

## 03 — When does coordination actually help?

![Settlement efficiency versus liquidity](figures/01_liquidity.png)

*Figure 1. Exact settlement outcomes across starting liquidity levels. Source: synthetic experiment; not live Canton data.*

At five starting cash units per institution, the cycle-enriched networks discharged 12.72% of original obligations using optimal gross settlement, 32.99% with optimal bilateral netting and 63.45% with the multilateral upper bound.

That is a difference of 50.73 percentage points between gross and multilateral settlement. At 30 units, however, all three methods discharged the same 97.42% on average. The implication is that an additional coordination layer has little modeled benefit at that funding level, even though its implementation may still introduce operational costs. At 15 units the advantage over gross settlement is already only 0.20 percentage points.

![Network topology comparison](figures/02_topology.png)

*Figure 2. Comparison of synthetic obligation structures at five cash units per institution.*

The deliberately planted cycles matter. In the random-only model at five units, the corresponding rates were 10.02%, 27.61% and 39.90%. At zero cash, multilateral coverage was 50.83% in the cycle-enriched design but just 2.66% in the random design.

The average is not driven by a single exceptional network: at five units the multilateral bound strictly exceeds optimal gross settlement in 91 of 100 cycle-enriched graphs and 76 of 100 random graphs. The median paired differences are 57.23 and 30.53 percentage points, respectively. These are descriptive results, not statistical estimates of market performance.

The model therefore does not establish a universal savings rate. It illustrates that offsetting flows must actually exist for more powerful coordination to unlock them. A market composed primarily of one-way obligations may have very different needs from a densely interconnected dealer network.

## 04 — What changes when one institution cannot participate?

A mathematically feasible netting arrangement may still fail to become executable when a participant cannot supply required authorization or meet an allocation deadline.

To explore one conservative eligibility policy, the experiment excludes all obligations involving a randomly selected unavailable institution. It does not simulate a validator outage, a protocol failure or actual signing latency.

![Eligibility and settlement coverage](figures/03_availability.png)

*Figure 3. Mean coverage with one unavailable institution, cycle-enriched model at five cash units.*

Under that policy, eligible obligations fall to 68.56% of original value. Multilateral coverage of original obligations falls from 63.45% to 39.74%. Even after normalizing by the remaining eligible value, coverage falls to 55.11%.

The latter metric helps distinguish the loss of eligible volume from the loss of opportunity within the surviving network. These averages are not a multiplicative decomposition; each ratio is computed at the network level before averaging.

In practice, an institution might have granted valid standing authority, or a settlement arrangement might have contractual mechanisms for reallocation and recovery. The experiment does not account for those designs. It instead motivates testing them.

## 05 — What Canton solves, and what applications still need to solve

[Canton's privacy model](https://docs.digitalasset.com/overview/3.5/explanations/ledger-model/ledger-privacy.html) differs from a globally replicated public transaction history. Parties receive the transaction information to which they are entitled, including at the subtransaction level. [Daml defines authorization](https://docs.digitalasset.com/overview/3.5/explanations/ledger-model/ledger-integrity.html) through contract and choice roles. These properties support coordinated execution without requiring every party to see every transaction detail.

But a private ledger is not automatically a private liquidity optimizer. A coordinator that wants to identify useful offsets still needs appropriately authorized information about candidate obligations and constraints. The full-information solver used here deliberately ignores that information-access problem.

[CIP-0056](https://github.com/canton-foundation/cips/blob/main/cip-0056/cip-0056.md) defines token transfer and allocation interfaces. The approved [CIP-0112](https://github.com/canton-foundation/cips/blob/main/cip-0112/cip-0112.md) extends the standard with features including batch settlement and committed allocations. These standards give applications a vocabulary for requesting and allocating assets and coordinating execution; they are not, by themselves, a solution to discovering the optimal netting set.

A potential application architecture would separate four responsibilities:

1. **Discovery:** identify eligible obligations within explicitly authorized information boundaries. Compare restricted bilateral discovery with a trusted or cryptographically protected coordination approach.
2. **Optimization:** calculate a feasible batch, accounting for the settlement asset, liquidity, eligibility, expiry and the actual legal netting arrangement.
3. **Authorization and allocation:** collect valid approvals or verify existing authority, reconcile the batch against obligations, and secure required assets using compatible workflows.
4. **Execution and recovery:** execute valid settlement legs atomically where supported, handle stale allocations and missing authorizations, and reconcile or retry only under the agreed rules.

For the zero-cash example, the application would need to implement valid discharge of mutually offsetting obligations. Simply requesting three gross token allocations would still require funds that do not exist. This distinction is crucial: token movement and legal discharge of obligations are related but not interchangeable.

Existing efforts already explore these problems, including the [AtomicNet Canton prototype](https://github.com/OoJae/AtomicNet) and a recent [SettleFlow discussion on reusable settlement coordination](https://forum.canton.network/t/settleflow-as-a-reusable-coordination-layer-on-top-of-daml-finance-finlib/9310). Neither the existence of these projects nor the simulation establishes production readiness.

### From the model to an executable research experiment

The accompanying browser explorer allows readers to reproduce the three-party example, inspect all 200 generated obligation networks, change starting liquidity and eligibility, and review the exact settlement batches. Its independent JavaScript solver was cross-checked against all 1,600 Python scenario-settings (4,800 settlement values); reconstructed settlement paths were checked for cash conservation and feasibility. [Explorer files](docs/index.html) and [verification evidence](verification/explorer-results.txt) are included in the repository.

To investigate whether the simplified settlement mechanism could be expressed within Canton's contractual execution environment, I extended the computational study with a minimal [Daml proof of concept](daml-experiment/README.md). The experiment models three institutions with circular obligations under unanimous authorization. Using Daml SDK 3.5.11, it compiled successfully, passed the IDE-ledger test and returned `Experiment:experiment SUCCESS` on a running local Canton sandbox on November 30, 2026.

The experiment checks seven groups of properties:

- Gross settlement funding constraints: individually selected unfunded payments are rejected.
- Authorization: a balanced batch cannot execute without all three required parties.
- Atomic discharge: all three balanced obligations are discharged in one consuming choice, with zero cash balances preserved.
- Rollback: the active state remains unchanged after failed submissions.
- Replay: an archived contract cannot be exercised again, and discharged obligations cannot be selected again.
- Imbalance: an unequal cycle with insufficient cash is rejected.
- Cash conservation: funded sequential payments complete and return the initial cash to its origin.

The IDE-ledger test summary reports 15 transactions and three active contracts at completion. The local Canton run reported success for the same experiment script. The [verification record](verification/DAML_VERIFICATION.md) preserves the author-supplied console output and reproduction commands.

The results provide a limited but concrete demonstration of the distinction between mathematical feasibility and authorized contractual execution. The prototype uses shared contractual state, requires all three institutions to authorize every transition (even individual payments), and represents cash and obligations as integer fields. It does not implement token transfers, private discovery, a legally enforceable netting arrangement, or a multi-participant network test. The 1,600 scenario-settings remain synthetic Python/JavaScript experiments, not Canton ledger benchmarks.

## 06 — A research agenda for Canton builders

Building on the local shared-state Daml experiment, a useful next step is to evaluate a richer implementation with compatible settlement interfaces and deliberately restricted participant views.

The evaluation should track:

- Original and eligible obligation value discharged.
- External funding needed to reach a chosen coverage target.
- Time and message overhead required to discover a batch and obtain authorization.
- Information exposed to each participant and coordinator, including metadata.
- Expired allocations, failed batches, retry behavior and time to recovery.
- The cost of waiting for coordination versus settling immediately, including credit and liquidity risks.

The [Canton Foundation's 2026–2028 development roadmap](https://github.com/canton-foundation/canton-dev-fund/blob/main/2026-2028-strategic-roadmap.md) identifies settlement and liquidity workflows as areas of interest. An empirical test of those trade-offs would complement that direction without assuming a specific implementation is already optimal.

## 07 — The limits of this research

Atomicity answers whether a chosen transaction can execute as a whole. Coordination helps determine which transactions should be chosen in the first place.

This small model shows that the latter can materially affect discharged obligation value under constrained liquidity, particularly where obligations form offsetting cycles. It also shows that the incremental benefit can disappear when liquidity is abundant, and that participant eligibility changes the opportunities available to a coordinator.

The study uses synthetic, static cash obligations. It does not measure Canton throughput, actual institutional liquidity savings, settlement latency, privacy leakage, legal finality or operational availability. Exact enumeration is intentionally small-scale and is not a production algorithm. The optimal policies assume perfect information and perfect scheduling of a static set of obligations; in live markets obligations arrive over time, and waiting to form a batch may create additional risks. The comparison also assumes legal permission to net every selected eligible obligation, an assumption that may not hold across counterparties, instruments or jurisdictions. A real-world study would require realistic flows, enforceable netting arrangements, an implemented privacy model and timed settlement workflows.

The question for builders is therefore not simply how to settle faster. It is how to identify which obligations should settle together, who must authorize them, and what information needs to be disclosed to do so. Canton provides important execution and authorization primitives; the design and evaluation of the coordination layer remain application-level responsibilities.

---

**Reproducibility and disclosure.** The accompanying research package contains the Python scripts, raw results, summary tables, figure-generation code, the browser explorer and the locally tested Daml experiment and its verification record. Generative AI assisted with literature discovery, model development, code, analysis and drafting; the simulation has been rerun and its outputs reproduced. Independent human verification is not claimed. The work is intended as an exploratory educational analysis, not financial advice or a protocol audit. [Author disclosure: before publishing, replace this note with an accurate statement of relevant Canton holdings, ecosystem affiliations, sponsorships and commercial relationships, including any applicable HackCanton award. Do not claim no interests unless true.]

## References

1. DTCC (28 October 2026). [DTCC Tokenization Service Goes Live](https://www.dtcc.com/press-releases/2026/dtcc-tokenization-service-goes-live).
2. DTCC. [Tokenization Service — launch scope and roadmap](https://www.dtcc.com/products-and-services/digital-assets/tokenization).
3. IMF (October 2026). [Scaling Tokenization: New Efficiencies, New Vulnerabilities](https://www.elibrary.imf.org/abstract/book/9798229055673/CH003.xml).
4. Monetary Authority of Singapore. [Project Ubin, Phase 2](https://www.mas.gov.sg/schemes-and-initiatives/Project-Ubin).
5. Agarwal, A., De Caro, A., & Miller, A. (2023). [Short Paper: Privacy Preserving Decentralized Netting](https://experts.illinois.edu/en/publications/short-paper-privacy-preserving-decentralized-netting/).
6. Lewandowski, M. (14 October 2026). [Instant Settlement Is a Funding Decision](https://maciejlewandowski.dev/blog/canton-settlement-timing/).
7. Canton Network documentation. [Privacy model](https://docs.digitalasset.com/overview/3.5/explanations/ledger-model/ledger-privacy.html).
8. Digital Asset documentation. [Ledger integrity and authorization](https://docs.digitalasset.com/overview/3.5/explanations/ledger-model/ledger-integrity.html).
9. Canton Improvement Proposals. [CIP-0056](https://github.com/canton-foundation/cips/blob/main/cip-0056/cip-0056.md).
10. Canton Improvement Proposals. [CIP-0112](https://github.com/canton-foundation/cips/blob/main/cip-0112/cip-0112.md).
11. OoJae. [AtomicNet repository](https://github.com/OoJae/AtomicNet).
12. Canton Network Forum. [SettleFlow as a reusable coordination layer](https://forum.canton.network/t/settleflow-as-a-reusable-coordination-layer-on-top-of-daml-finance-finlib/9310).
13. Canton Foundation. [2026–2028 strategic roadmap](https://github.com/canton-foundation/canton-dev-fund/blob/main/2026-2028-strategic-roadmap.md).
