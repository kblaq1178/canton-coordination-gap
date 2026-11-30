# Daml and Canton sandbox verification — 30 November 2026

## Evidence provenance

This record transcribes the relevant console output supplied by the author from their Windows PowerShell session. It is not an independently captured log, a peer review, a screenshot or a signed attestation. The source files are preserved from the original research archive. The author changed the SDK pin from 3.4.11 to the installed 3.5.11 after download timeouts, and moved the project to a shorter Windows directory following a package-database extraction error. No source edits were reported. The actual local DAR has not been retrieved or hashed by the packaging environment.

## Build

Command: `dpm build`

```text
Running single package build of coordination-gap as no multi-package.yaml was found.
2026-11-30 10:17:31.19 [INFO]  [build]
Compiling coordination-gap to a DAR.
2026-11-30 10:17:38.44 [INFO]  [build]
Created .daml\dist\coordination-gap-0.1.0.dar
```

The compiler warned that the template package depends on `daml-script`; separating scripts from templates is recommended for production. The build nonetheless completed.

## IDE-ledger test

Command: `dpm test`

```text
Test Summary

daml/Experiment.daml:experiment: ok, 3 active contracts, 15 transactions.
Modules internal to this package:
- Internal templates
  1 defined
  1 (100.0%) created
- Internal template choices
  2 defined
  1 ( 50.0%) exercised
```

The choice coverage figure is not a pass percentage. Only one experiment script is reported; the seven named properties below are assertion groups rather than seven separately reported test cases.

## Local Canton sandbox

Sandbox startup command:

```powershell
dpm sandbox --dar .daml/dist/coordination-gap-0.1.0.dar
```

In a second terminal:

```powershell
dpm script --dar .daml/dist/coordination-gap-0.1.0.dar --ledger-host localhost --ledger-port 6865 --script-name Experiment:experiment
```

Author-supplied output (relevant excerpt):

```text
Nov 30, 2026 11:27:07 AM io.grpc.netty.shaded.io.grpc.netty.TcpMetrics loadEpollInfo
INFO: Epoll available during static init of TcpMetrics:false
[DA.Internal.Prelude:557]: "Coordination gap assertions passed: gross funding, missing authorization, atomic discharge, rollback, replay, imbalance, cash conservation."
Experiment:experiment SUCCESS
[INFO] [11/30/2026 11:28:38.186] [RunnerMain-pekko.actor.default-dispatcher-6] [CoordinatedShutdown(pekko://RunnerMain)] Running CoordinatedShutdown with reason [ActorSystemTerminateReason]
```

## Interpretation and limitations

The script checks insufficient funding, missing authorization, circular discharge, unchanged state after failed submissions, replay rejection, unequal-cycle rejection, and a funded sequence that returns cash to its origin. All institutions share the modeled state and must authorize every transition. This local sandbox result is not evidence of multi-participant privacy, token integration, production scalability, real-world liquidity savings or legal finality. The synthetic study's 1,600 scenarios were not executed on Canton.

## Source integrity (packaged copies)

The SHA-256 values below describe the files included in this release, not the files on the author's computer or the compiled DAR. Compare with `Get-FileHash` on the tested project if desired.

- `daml.yaml`: `1819d8ebad66281dec257c125f933a5f45914619b4d998aad2c1417d7bcb3180`
- `daml/Experiment.daml`: `655641c74e74d8c4665f0d7286c9aea5852966f021e29b66590f0dc3758f7c0b`
- `daml/Settlement.daml`: `ca4f123e8e6f943fc7cfdeb4efe892d8e50d8d940f371c3197ecd8c61525e6a6`
