# Private research archive

The public tool in this repository comes from daily MT5 backtest work.
The EA source code, strategy research, backtest evidence and handover
records are kept in private repositories and are not published.

Private EA archive: 110 files, 54 MQL5 source files (3.6 MB of source, largest single EA 295 KB, several thousand lines each).

Largest source files (name and size only, contents private):

- 手自-体 v2.mq5 - 295 KB
- BTC专用EA.mq5 - 269 KB
- 手自动一体_v9.54.mq5 - 255 KB
- 手工EA.mq5 - 196 KB
- 手自-体 v12_20261129_缓冲与转向落袋.mq5 - 161 KB
- 交易助手7777des.mq5 - 140 KB
- 交易助手.mq5 - 139 KB
- 顶级半自动助手V5.4.mq5 - 116 KB
- PSA_v5.1.mq5 - 111 KB
- PSA_v5.3.mq5 - 110 KB

No source code or strategy details are disclosed.

## Scale of the private work (verified 2026-12-17)

- 259 MQL5 source files currently on the development machine
  (7.7 MB of source, largest single EA 341 KB, 17 files over 100 KB),
  after repeated cleanups; the private GitHub EA archive holds 54 of them.
- The main EA line alone went through versions 1.03 to 1.89 and beyond,
  with thousands of revisions over years of daily development and
  backtesting. Each major EA is several thousand lines.
- Backtests are run in in/out segments with per-deal evidence
  (win/loss counts, extremes, lot-size buckets, range/trend split),
  which is what the public log analyzer was built to verify.
- This is years of day-and-night research, not a weekend project:
  file timestamps, version history and dated records in the private
  archive span the whole development period.
- The work has been reviewed over the years by several AI systems
  (GPT, Grok, Gemini, Claude) during development; the private archive
  keeps that history. The strategy itself remains private.
- AI-assisted development history: ChatGPT was used from the early
  stage of MQL5 EA development, with concrete compile/debug records
  from February 2025 (indicator parameters, trade library, order and
  position handling). Grok and Muse joined later. The public log
  analyzer is a direct by-product of that backtest workflow.
- Tool sequence over the years (dates to be verified from records):
  ChatGPT, Doubao, Grok, Gemini, DeepSeek, an MT5-platform AI,
  Claude from 4.5, and Muse. One trading system, one EA main line,
  carried from tool to tool through daily revision, debugging and
  backtesting - including hard lessons on long-code context limits,
  version management, independent review and real backtest evidence.
- Core lesson from years of AI collaboration: an AI can understand and
  rate a trading system without being able to implement it completely
  and stably. The hard part is turning long-formed chart judgment into
  exact program states without the AI simplifying definitions on its
  own. Hence the workflow here: fixed rule baseline, modular
  implementation, compile checks, segmented backtests, per-deal
  evidence, regression checks.
