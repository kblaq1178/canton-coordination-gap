# The Coordination Gap

Exploratory educational research on settlement coordination in the context of Canton. Version: 30 November 2026. This is a synthetic cash-obligation model, with a separate, minimal local Canton ledger experiment; not a production benchmark. AI assisted the research, coding and writing; independent human validation is not claimed.

## Read the research

[ARTICLE.md](ARTICLE.md) contains the article, three figures, methodology, limitations and references. The author must complete the disclosure note and add any public repository link before publishing.

## Reproduce the results

Python 3.10+; the settlement models use only the standard library. From this folder:

```sh
python study.py
python sensitivity.py
python exact.py
python paired_analysis.py
```

The first two commands reproduce the historical heuristic baseline CSVs. `exact.py` produces `exact_results.csv` and `exact_summary.csv`, the **authoritative data for the article**. It also checks the exact multilateral results against the initial scripts. `paired_analysis.py` reproduces the descriptive graph-level comparisons. For figures, install `matplotlib` and `numpy` and run `python figures.py`.

## Design and methods

Six institutions, twelve directed indivisible obligations with amounts 5–20 arbitrary units, two designs (100 seeded graphs each), four equal starting balances (0, 5, 15, 30), two eligibility settings (all available or one unavailable). Every obligation touching the randomly selected unavailable institution is excluded in the second setting. This creates 1,600 scenario-settings on 200 generated graphs, not 1,600 independent graphs. Cycle-enriched graphs contain two balanced three-party cycles and six random obligations; random graphs contain twelve random obligations. Both use seeds 0–99. Parallel edges are allowed.

The final model uses exact reachability over obligation subsets for optimal sequences of individual gross payments and bilateral batches. The multilateral bound is the maximum gross obligation value of any eligible subset with nonnegative final balances. All mechanisms receive the same complete information and reuse incoming cash; no credit or external funding is introduced. The model assumes enforceable netting where allowed. The full-information upper bound does not implement private discovery or real authorization workflows.

Main metric: arithmetic mean of per-graph discharged original obligation value / original value, expressed as a percentage. Eligible coverage uses the remaining eligible value as denominator; zero-eligible scenarios are excluded from that ratio. The average ratios are not a multiplicative decomposition. This is descriptive synthetic analysis, not inference about financial markets.

## Principal results (exact scheduling)

| Design / cash / eligibility | Gross | Bilateral | Multilateral |
|---|---:|---:|---:|
| Cycle / 5 / all | 12.72% | 32.99% | 63.45% |
| Random / 5 / all | 10.02% | 27.61% | 39.90% |
| Cycle / 5 / one unavailable | 6.63% | 22.13% | 39.74% |
| Cycle / 30 / all | 97.42% | 97.42% | 97.42% |

At five units and one unavailable party, cycle-enriched eligibility is 68.56% of original value and multilateral eligible coverage is 55.11%. At zero cash with all available the multilateral bound is 50.83% for cycle-enriched graphs versus 2.66% for random graphs.

## Verification and scope

`exact.py` checks hand-calculated cases, 30 smaller recursive cross-checks, ordering/dominance bounds, heuristic comparisons, and every multilateral result against the earlier outputs. On 30 November 2026 the final exact CSV files reproduced byte-for-byte when rerun. These are internal checks, not external peer review. See the article for caveats on legal netting, privacy, timing, availability, scalability and realistic settlement constraints. `INITIAL_METHOD.md` records the historical methodology; its heuristic values are superseded for the final article.

## Interactive explorer

Open `docs/index.html` in a browser. No server, account, dependency install or live network connection is necessary for the interactive simulation. It includes a three-party example, all published averages, and individual seeded graphs. Use `python docs/build.py` to regenerate its embedded data and source. Use `node verification/verify-explorer.cjs` to compare all 4,800 exact values with the Python CSV and validate reconstructed paths. Browser interaction tests are in `verification/browser_check.py` (requires Playwright and Chromium; executable path is configurable in the script). The browser was tested by loading the exact HTML bytes because file navigation was blocked in the test environment.

## Daml experiment

`daml-experiment/` contains a minimal shared-state prototype and regression script. On 30 November 2026 the author reported a successful build with SDK 3.5.11, IDE-ledger test (15 transactions; 3 active contracts at completion), and local Canton sandbox execution (`Experiment:experiment SUCCESS`). See the [verification record](verification/DAML_VERIFICATION.md) for supplied console excerpts, limitations and commands. The local run is not independently re-executed by the packaging environment. The source files in this release are unchanged from the supplied project; the SDK pin has been updated. This is not real token settlement, a privacy protocol or a production benchmark.

## Public release

Create a public repository, upload this folder's contents, then enable GitHub Pages from `main` / `/docs`. See `RELEASE.md`. The public repository and deployment have not been created here. Verify grant terms, article citations, personal disclosures and public URLs before submitting.
