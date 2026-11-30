
# The Coordination Gap

### Why Atomic Settlement Alone Is Not Enough for Capital-Efficient Markets on Canton

Independent research | November 2026

[Interactive Research Explorer](https://kblaq1178.github.io/canton-coordination-gap/) · [Published Research Article on X](https://x.com/TaikenGraphics/status/2127369513351913978) · [Daml Verification](verification/DAML_VERIFICATION.md)

## Research Overview

The Coordination Gap investigates the relationship between atomic settlement, liquidity efficiency and multilateral coordination in the context of Canton Network.

The research examines a fundamental distinction in programmable financial infrastructure: the ability to execute a transaction atomically does not automatically guarantee that the selected settlement arrangement makes efficient use of available liquidity.

Through reproducible computational experiments, an interactive research explorer and a locally tested Daml implementation, this study investigates how available liquidity, obligation topology and participant eligibility influence settlement outcomes.

## Research at a Glance

| Metric | Result |
|---|---:|
| Generated obligation networks | 200 |
| Synthetic scenario-settings | 1,600 |
| Settlement mechanisms compared | 3 |
| Starting liquidity conditions | 4 |
| Network designs | 2 |
| Computational cross-checks | 4,800 |
| Daml assertion groups passed | 7 |
| Local Canton sandbox experiment | Successful |

## Interactive Research Explorer

[Launch the Research Explorer](https://kblaq1178.github.io/canton-coordination-gap/)

For offline use, open `docs/index.html` from a local checkout.

The explorer allows readers to independently investigate the relationship between liquidity and settlement coordination.

Features include:

- Interactive three-institution settlement scenarios.
- Adjustable starting liquidity and obligation values.
- Participant eligibility controls.
- Comparison of gross, bilateral and multilateral settlement.
- Visualization of obligation networks.
- Settlement batch inspection.
- Access to all 200 generated networks.
- Exploration of published experimental averages.
- Scenario export in JSON format.

The explorer operates locally within the browser and does not require an account, wallet, API key or backend service.

Its computational engine reproduces all 4,800 settlement values from the Python reference dataset.

## Experimental Methodology

The computational model represents six hypothetical financial institutions connected by twelve directed cash obligations.

| Parameter | Configuration |
|---|---|
| Institutions per network | 6 |
| Obligations per network | 12 |
| Obligation values | 5–20 arbitrary cash units |
| Graphs per network design | 100 |
| Starting cash per institution | 0, 5, 15 and 30 units |
| Eligibility conditions | All available; one unavailable |
| Deterministic seeds | 0–99 |
| Total scenario-settings | 1,600 |

### Network Designs

- **Cycle-enriched networks:** Two balanced three-party payment cycles and six additional random obligations.
- **Random networks:** Twelve randomly generated obligations without deliberately introduced payment cycles.

Parallel obligations are permitted.

### Settlement Mechanisms

**Gross settlement**

An optimal sequence of individually funded obligations, allowing incoming cash to fund subsequent payments.

**Bilateral netting**

An optimal sequence of settlement batches restricted to individual counterparty pairs.

**Multilateral netting**

The maximum feasible value of eligible obligations that can be discharged collectively, assuming complete information, enforceable netting and sufficient authorization.

The final computational model uses exact subset reachability for gross and bilateral settlement and exhaustive subset feasibility checks for the multilateral upper bound.

## Principal Findings

### 1. Coordination becomes more valuable under liquidity constraints

![Settlement efficiency across liquidity conditions](figures/01_liquidity.png)

At five starting cash units per institution, the cycle-enriched networks produced the following average settlement outcomes:

| Mechanism | Original obligation value discharged |
|---|---:|
| Optimal gross settlement | 12.72% |
| Optimal bilateral netting | 32.99% |
| Multilateral upper bound | 63.45% |

At 30 starting cash units, all three mechanisms achieved the same average coverage of 97.42%.

These results suggest that the additional value of settlement coordination depends on available liquidity.

### 2. Obligation topology influences coordination efficiency

![Influence of obligation topology](figures/02_topology.png)

At five starting cash units per institution:

| Mechanism | Cycle-enriched | Random |
|---|---:|---:|
| Gross settlement | 12.72% | 10.02% |
| Bilateral netting | 32.99% | 27.61% |
| Multilateral upper bound | 63.45% | 39.90% |

At zero starting cash, multilateral coverage reached 50.83% in cycle-enriched networks compared with 2.66% in random networks.

The findings demonstrate the importance of obligation structure within the assumptions of the model.

### 3. Participant eligibility affects settlement opportunities

![Impact of participant unavailability](figures/03_availability.png)

In cycle-enriched networks with five starting cash units, excluding one institution reduced eligible obligation value to 68.56% of original value.

Multilateral coverage of original obligations declined from 63.45% to 39.74%.

Coverage of the remaining eligible obligations declined to 55.11%.

These results distinguish the loss of eligible obligations from changes in settlement opportunities within the surviving network.

All reported percentages are descriptive, equally weighted network-level averages from synthetic experiments, not estimates of actual financial market performance.

## Daml Settlement Experiment

The computational research is complemented by a minimal Daml smart contract experiment examining the relationship between settlement feasibility, contractual authorization and atomic execution.

The implementation models circular financial obligations between three institutions using shared contractual state.

### Verification Results

| Assertion Group | Result |
|---|---|
| Gross settlement funding constraints | Passed |
| Missing authorization rejection | Passed |
| Atomic discharge of balanced obligations | Passed |
| State preservation following failure | Passed |
| Settlement replay rejection | Passed |
| Insufficiently funded imbalance rejection | Passed |
| Cash conservation | Passed |

The experiment was compiled using Daml SDK 3.5.11 and successfully executed in both the Daml IDE-ledger test environment and a running local Canton sandbox on November 30, 2026.

The IDE-ledger test reported 15 transactions and three active contracts at completion.

The local Canton execution returned:

```text
Coordination gap assertions passed: gross funding,
missing authorization, atomic discharge, rollback,
replay, imbalance, cash conservation.

Experiment:experiment SUCCESS
```

The verification record contains console excerpts supplied by the author.

[View the Daml implementation](daml-experiment/)

[View the verification record](verification/DAML_VERIFICATION.md)

The implementation is a shared-state proof of concept, not a production settlement protocol or demonstration of distributed transaction privacy.

## Repository Structure

```text
canton-coordination-gap/
├── ARTICLE.md
├── README.md
├── INITIAL_METHOD.md
├── study.py
├── sensitivity.py
├── exact.py
├── paired_analysis.py
├── figures.py
├── exact_results.csv
├── exact_summary.csv
├── figures/
├── docs/
│   ├── index.html
│   ├── engine.js
│   ├── data.json
│   └── build.py
├── daml-experiment/
│   ├── daml.yaml
│   ├── verify.ps1
│   └── daml/
│       ├── Settlement.daml
│       └── Experiment.daml
└── verification/
```

## Reproducing the Computational Research

### Requirements

- Python 3.10 or later.
- Node.js for explorer verification.
- Matplotlib and NumPy for regenerating figures.

Clone the repository:

```bash
git clone https://github.com/kblaq1178/canton-coordination-gap.git
cd canton-coordination-gap
```

Execute the computational experiments:

```bash
python study.py
python sensitivity.py
python exact.py
python paired_analysis.py
```

The initial scripts reproduce the historical heuristic baseline experiments. The exact optimization script generates the authoritative datasets used in the research article:

- `exact_results.csv`
- `exact_summary.csv`

The initial methodology is preserved in `INITIAL_METHOD.md` for transparency.

### Regenerate Research Figures

```bash
python -m pip install matplotlib numpy
python figures.py
```

### Verify the Interactive Explorer

```bash
python docs/build.py
node verification/verify-explorer.cjs
```

The verification script compares the JavaScript computational engine against all 4,800 reference settlement values and checks reconstructed settlement paths.

## Reproducing the Daml Experiment

### Requirements

- Java Development Kit 21.
- Daml Package Manager (DPM).
- Daml SDK 3.5.11.

Navigate to the experiment directory:

```bash
cd daml-experiment
```

Install the required SDK if unavailable:

```bash
dpm install 3.5.11
```

Compile and test:

```bash
dpm build
dpm test
```

On Windows, a short working directory may be necessary to avoid package-database extraction errors caused by long file paths.

### Canton Sandbox Verification

Start a local Canton sandbox:

```bash
dpm sandbox --dar .daml/dist/coordination-gap-0.1.0.dar
```

In a separate terminal, execute the experiment:

```bash
dpm script --dar .daml/dist/coordination-gap-0.1.0.dar --ledger-host localhost --ledger-port 6865 --script-name Experiment:experiment
```

Adjust the ledger port if the sandbox reports a different one.

## Research Verification

The computational research includes:

- Deterministic scenario generation.
- Hand-calculated reference cases.
- Recursive solver cross-checks.
- Settlement feasibility checks.
- Cash conservation checks.
- Settlement mechanism dominance checks.
- Sensitivity analysis.
- Paired graph-level comparisons.
- Byte-for-byte reproduction of exact result datasets.
- Cross-language verification of the Python and JavaScript implementations.

The Daml experiment provides additional contractual execution evidence through local IDE-ledger and Canton sandbox testing.

These verification procedures establish consistency within the implemented experimental models. They do not constitute independent peer review or production system certification.

## Interpretation and Limitations

The computational model uses synthetic, static cash obligations under explicitly defined assumptions.

It does not measure:

- Actual institutional liquidity savings.
- Live Canton transaction throughput.
- Settlement latency.
- Production-scale performance.
- Distributed transaction privacy.
- Legal enforceability or settlement finality.
- Dynamic market activity.
- Operational resilience.

The multilateral settlement result represents a full-information upper bound, assuming legally enforceable netting and sufficient authorization.

The Daml implementation uses shared contractual state and does not implement CIP-0056 or CIP-0112 settlement interfaces, real token transfers or privacy-preserving discovery.

The 1,600 computational scenarios were not executed individually on the Canton ledger.

The research should therefore be interpreted as an exploratory investigation into settlement coordination rather than an empirical assessment of Canton Network's production performance.

Independent human validation and peer review are not claimed.

This research is not financial advice, a protocol audit or an official Canton Foundation publication.

## References and Technical Foundations

- [DTCC Tokenization Service](https://www.dtcc.com/products-and-services/digital-assets/tokenization)
- [IMF — Scaling Tokenization: New Efficiencies, New Vulnerabilities](https://www.elibrary.imf.org/display/book/9798229055673/CH003.xml?tab_body=fulltext)
- [Monetary Authority of Singapore — Project Ubin](https://www.mas.gov.sg/schemes-and-initiatives/Project-Ubin)
- [Privacy Preserving Decentralized Netting](https://experts.illinois.edu/en/publications/short-paper-privacy-preserving-decentralized-netting/)
- [Canton Ledger Privacy Model](https://docs.canton.network/appdev/deep-dives/privacy-model)
- [Canton Protocol — Ledger Integrity and Authorization](https://www.canton.network/protocol)
- [CIP-0056](https://github.com/canton-foundation/cips/blob/main/cip-0056/cip-0056.md)
- [CIP-0112](https://github.com/canton-foundation/cips/blob/main/cip-0112/cip-0112.md)
- [Canton Foundation — 2026–2028 Strategic Roadmap](https://github.com/canton-foundation/canton-dev-fund/blob/main/2026-2028-strategic-roadmap.md)

The [repository copy of the research article](ARTICLE.md) contains the complete references, discussion and research disclosure.

## Research Scope

This study uses synthetic financial obligation networks and controlled settlement scenarios. The reported findings are conditional on the experimental assumptions and do not represent empirical measurements of institutional liquidity savings or production Canton Network performance.

The Daml experiment was successfully executed on a local Canton sandbox and serves as a limited contractual proof of concept.

All source code, datasets and verification materials are available for independent inspection and reproduction.
