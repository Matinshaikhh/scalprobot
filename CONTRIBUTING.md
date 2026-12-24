# Contributing to Scalping Robot Pro

Thanks for taking an interest in this MetaTrader 5 research project.

## Getting started

Read [installation](docs/INSTALLATION.md), [architecture](docs/PROJECT_ARCHITECTURE.md) and [developer documentation](docs/DEVELOPER.md). Use an isolated MetaTrader 5 demo or test environment. Keep live automated trading disabled during development.

## Reporting and proposing changes

Search existing issues before opening a new one. Include the commit SHA, MT5 build, instrument, timeframe, account mode, reproduction steps, expected and actual behavior, and sanitized logs. Do not include credentials, account identifiers or private trading data.

For substantial changes, discuss the design first. Keep pull requests focused, describe the rationale, and include regression tests where practical.

## Verification

Compile affected Expert Advisors and scripts in MetaEditor. Record compiler results and run the relevant harnesses under MQL5/Scripts/ScalpRobotPro or MQL5/Experts/ScalpRobotPro. For the production integration check, see the README and installation guide. Do not report a pass unless the harness actually ran.

The existing PowerShell scripts under _build contain machine-specific paths; inspect and adapt them before use. Some scripts replace files in the terminal installation. Use a disposable test terminal, never a live deployment.

Risk, sizing and execution changes require particular care: test broker constraints, netting/hedging behavior and failure paths. Backtests are not proof of profitability.

## Contributions and licensing

Only propose material you have the right to contribute. Original project software is licensed under the [MIT License](LICENSE). See [THIRD_PARTY.md](THIRD_PARTY.md) for third-party exclusions. Do not contribute material you cannot lawfully license.
