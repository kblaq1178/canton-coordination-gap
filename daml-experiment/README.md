# Daml settlement experiment (locally tested)

A deliberately minimal shared-state experiment targeting Daml SDK 3.5.11. It is NOT a CIP-0056/CIP-0112 implementation, real token movement, legal netting agreement, privacy-preserving protocol, or live Canton benchmark. All three institutions are signatories and see all obligations and balances. All three must authorize even an individual payment; the design is intentionally more conservative than the Python model. No real funds or identities are used.

The consuming `Discharge` choice checks selected outstanding obligations and nonnegative final cash, archives the old state and creates the replacement. This represents application-level discharge under an assumed valid agreement, not three unfunded token transfers. The experiment tests gross failure, missing authorization, complete authorized offset, rollback, stale-contract replay, repeat discharge, unequal cycles, and funded gross settlement.

## Verification status

The author reported successful compilation and IDE-ledger testing using SDK 3.5.11, followed by a successful local Canton sandbox run on 30 November 2026. See the [verification record](../verification/DAML_VERIFICATION.md). The IDE-ledger run reported 15 transactions and three active contracts, with one of two choices exercised. The packaging environment did not independently rerun Daml or retrieve the local DAR. A passing sandbox test is not a distributed Canton privacy test.

## Windows / local verification

Install DPM from the official [Digital Asset instructions](https://docs.digitalasset.com/build/3.4/dpm/dpm.html). Use JDK 21, then from this directory in PowerShell:

```powershell
java -version
dpm install 3.5.11
dpm build
dpm test
```

On Windows, use a short working directory (e.g. `C:\Users\hp\cg`) if package-database extraction fails at long paths. Preserve logs using `Tee-Object`; check `$LASTEXITCODE` immediately after each command. If a command fails, stop and diagnose rather than claiming success.

For an additional single-participant Canton sandbox test, after a successful build, start a sandbox in one terminal:

```powershell
dpm sandbox --dar .daml/dist/coordination-gap-0.1.0.dar
```

In another terminal in this directory:

```powershell
dpm script --dar .daml/dist/coordination-gap-0.1.0.dar --script-name Experiment:experiment --ledger-host localhost --ledger-port 6865
```

Use the actual gRPC port reported by the sandbox if different. A local sandbox is not a test of multi-participant privacy or network resilience. Consult the [Daml Script API](https://docs.digitalasset.com/build/3.4/reference/daml-script/api/Daml-Script.html) and [sandbox guide](https://docs.digitalasset.com/build/3.4/component-howtos/application-development/dpm-sandbox.html).
