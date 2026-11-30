# The Coordination Gap — exploratory settlement model

Version: 30 November 2026. Research prototype, not a Canton implementation, audit or production benchmark. The model and initial draft were developed with AI assistance and require author verification before publication. Check the Community Research Grants terms before submitting.

## Reproduce
Python 3.10+; no third-party dependencies. Run `python study.py` and `python sensitivity.py` in this folder. Each regenerates its own results and summary CSV. Both scripts use deterministic seeds 0–99, and execute four hand-checked test cases plus conservation, feasibility and dominance assertions for each scenario.

## Design
Six hypothetical institutions, twelve directed whole cash obligations, integer amounts 5–20 (arbitrary units), four equal starting cash levels per institution (0, 5, 15, 30), two authorization conditions (all available; one uniformly selected institution unavailable). In the latter condition, every obligation touching the unavailable party is removed from eligibility; the original denominator remains unchanged. No credit, external cash, securities, fees, collateral, clocks or defaults. The primary design plants two balanced three-party cycles (random participants and cycle amounts) and adds six random obligations. The sensitivity design uses twelve random obligations, without planted cycles. Parallel edges are allowed. Each design has 100 independent generated graphs and eight paired settings per graph: 800 scenario-runs per design, 1,600 total, not 1,600 independent graphs.

Three policies: (1) repeat first feasible single obligation in fixed shuffled order until none is feasible, allowing cash reuse; (2) repeat highest-value feasible whole-obligation batch within a single unordered counterparty pair, allowing cash reuse, tie-break by smallest mask; (3) enumerate every eligible subset and select maximum gross obligation value with nonnegative final cash balances, tie-break by smallest mask. The third policy assumes an ideal legally valid and authorized multilateral netting arrangement and is an upper bound for these modeled policies, not a deployable algorithm or private discovery protocol. Results are mean per-graph percentages of original gross value, equally weighted across graphs; not aggregate value-weighted rates. Eligibility rates are also reported. No statistical inference about real markets is supported.

## Principal results
At starting cash 5 per participant with all available, primary design: gross 8.22%, bilateral 28.87%, multilateral 63.45%. With one unavailable: 5.54%, 20.30%, 39.74% respectively; eligible value 68.56%. Random-only design, all available: 8.63%, 25.07%, 39.90%. At zero cash, multilateral settlement discharges 50.83% in the deliberately cycle-enriched design, but only 2.66% in the random-only design. The topology of obligations matters. These are synthetic results, not estimates of Canton adoption or performance.

## References and context
- Canton Foundation development roadmap: https://github.com/canton-foundation/canton-dev-fund/blob/main/2026-2028-strategic-roadmap.md
- DTCC tokenization service: https://www.dtcc.com/products-and-services/digital-assets/tokenization/hub
- DTCC product roadmap: https://www.dtcc.com/products-and-services/digital-assets/tokenization?trk=public_profile__posts-text
- IMF, Scaling Tokenization: New Efficiencies, New Vulnerabilities: https://www.elibrary.imf.org/display/book/9798229055673/CH003.xml?tab_body=fulltext
- Canton privacy model: https://docs.digitalasset.com/overview/3.5/explanations/ledger-model/ledger-privacy.html
- Canton multi-synchronizer execution: https://github.com/digital-asset/canton/blob/main/docs-open/src/sphinx/overview/explanations/canton/multi-synchronizer.rst
- MAS Project Ubin: https://www.mas.gov.sg/schemes-and-initiatives/Project-Ubin
- Agarwal et al., 2023, Privacy Preserving Decentralized Netting: https://experts.illinois.edu/en/publications/short-paper-privacy-preserving-decentralized-netting/
- Prior Canton-specific discussion: https://maciejlewandowski.dev/blog/canton-settlement-timing/
- Community Research Grants: https://canton.foundation/introducing-the-canton-community-research-grants/

## Scope and limitations
The gross and bilateral policies are heuristics, not optimal scheduling. The model deliberately favors the full-information optimum as a mathematical bound; it does not quantify the cost of disclosure, discovery, consent collection, transaction size or computing cost. No Canton ledger, Daml code or institutional transaction records are used. Netting does not automatically follow from protocol atomicity and requires enforceable obligations, consent, eligible assets, governance and an implementation. An unavailable institution may have preauthorized obligations in practice, so the shock policy is only one conservative design choice. The work does not establish a novel netting protocol; the contribution is a small, reproducible Canton-context educational analysis and explicit sensitivity check.
